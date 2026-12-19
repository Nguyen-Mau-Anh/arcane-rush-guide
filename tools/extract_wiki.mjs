// Statically extract pure-literal data arrays/objects from the wiki bundle (no code execution).
import * as acorn from 'acorn';
import * as walk from 'acorn-walk';
import fs from 'fs';
const [,, src, outDir] = process.argv;
const code = fs.readFileSync(src, 'utf8');
const ast = acorn.parse(code, { ecmaVersion: 'latest', sourceType: 'module' });
class NotLiteral extends Error {}
function lit(n) {
  switch (n.type) {
    case 'Literal': return n.value;
    case 'ArrayExpression': return n.elements.map(e => (e === null ? null : lit(e)));
    case 'ObjectExpression': {
      const o = {};
      for (const p of n.properties) {
        if (p.type !== 'Property' || (p.computed && p.key.type !== 'Literal')) throw new NotLiteral();
        const k = p.key.type === 'Identifier' ? p.key.name : String(p.key.value);
        o[k] = lit(p.value);
      }
      return o;
    }
    case 'UnaryExpression':
      if (n.operator === '!') return !lit(n.argument);
      if (n.operator === '-') return -lit(n.argument);
      if (n.operator === 'void') return null;
      throw new NotLiteral();
    case 'TemplateLiteral':
      if (n.expressions.length === 0) return n.quasis.map(q => q.value.cooked).join('');
      throw new NotLiteral();
    default:
      throw new NotLiteral();
  }
}
const found = [];
walk.full(ast, node => {
  if (node.type !== 'VariableDeclarator' || !node.init) return;
  if (!['ArrayExpression', 'ObjectExpression'].includes(node.init.type)) return;
  try {
    const v = lit(node.init);
    const size = node.init.end - node.init.start;
    if (size < 300) return;
    found.push({ name: node.id.name, start: node.init.start, size, v });
  } catch (e) {
    if (!(e instanceof NotLiteral)) throw e;
  }
});
// Minified variable names change on every wiki deploy. The build scripts look blocks up by a stable tag
// (the names they had when this pipeline was written), so tag each block by the SHAPE of its data instead.
const first = v => (Array.isArray(v) ? v.find(x => x && typeof x === 'object') : v) || {};
const has = (o, ...ks) => ks.every(k => k in o);
const SIGNATURES = [
  ['He', v => Array.isArray(v) && v.length > 300 && has(first(v), 'cardKeyWords', 'levelData')],
  ['QK', v => Array.isArray(v) && has(first(v), 'sub_data', 'image_name', 'race')],
  ['JK', v => Array.isArray(v) && has(first(v), 'abilityType', 'abilityName', 'abilityDescription')],
  ['T4', v => Array.isArray(v) && v.length > 500 && has(first(v), 'id', 'name', 'image') && !('rarity' in first(v))],
  ['tC', v => Array.isArray(v) && has(first(v), 'id', 'name', 'rarity') && String(first(v).id).startsWith('Dealer_Spell')],
  ['Or', v => Array.isArray(v) && has(first(v), 'description_detail', 'using')],
  ['Ok', v => Array.isArray(v) && has(first(v), 'yt_id')],
  ['D4', v => Array.isArray(v) && has(first(v), 'seasonName', 'spellIds')],
  ['K4', v => Array.isArray(v) && has(first(v), 'shopkeeperRelics')],
  ['ao', v => !Array.isArray(v) && 'SK_1' in v && has(v.SK_1 || {}, 'cards')],
  ['BS', v => Array.isArray(v) && has(first(v), 'packName', 'cardIds')],
  ['Ml', v => Array.isArray(v) && has(first(v), 'dealerName', 'routeName')],
  ['cC', v => Array.isArray(v) && /faq/i.test(first(v).title || '') && has(first(v), 'content')],
  ['Yk', v => Array.isArray(v) && /clan war/i.test(first(v).title || '') && has(first(v), 'content')],
  ['Bk', v => Array.isArray(v) && /game run/i.test(first(v).title || '') && has(first(v), 'content')],
  ['U4', v => Array.isArray(v) && /conduct/i.test(first(v).title || '') && has(first(v), 'intro')],
  ['ak', v => Array.isArray(v) && Array.isArray(first(v).text) && has(first(v).text[0] || {}, 'special_text', 'replaced_text')],
  ['xk', v => Array.isArray(v) && has(first(v), 'imagePath', 'linkDetail')],
  ['J1', v => Array.isArray(v) && has(first(v), 'id', 'title', 'link') && first(v).link === '/'],
  ['$k', v => Array.isArray(v) && has(first(v), 'link', 'image', 'alt')],
];
const tagged = new Set();
for (const f of found) {
  const hit = SIGNATURES.find(([tag, test]) => !tagged.has(tag) && test(f.v));
  if (hit) {
    tagged.add(hit[0]);
    if (f.name !== hit[0]) console.log(`  tagged block ${f.name} as ${hit[0]}`);
    f.name = hit[0];
  }
}
const missingTags = SIGNATURES.map(([t]) => t).filter(t => !tagged.has(t));
if (missingTags.length) console.warn(`WARNING: no block matched shape for: ${missingTags.join(', ')} — the wiki data format changed; update SIGNATURES.`);

const summary = [];
for (const f of found) {
  const fname = `${String(f.start).padStart(8, '0')}_${f.name}.json`;
  fs.writeFileSync(`${outDir}/${fname}`, JSON.stringify(f.v, null, 1));
  const v = f.v;
  const first = Array.isArray(v) ? v.find(x => x && typeof x === 'object') : v;
  const keys = first && typeof first === 'object' ? Object.keys(first).slice(0, 14).join(',') : typeof first;
  const len = Array.isArray(v) ? v.length : Object.keys(v).length;
  summary.push(`${fname}\t${Array.isArray(v) ? 'arr' : 'obj'}\t${len}\t${f.size}\t${keys}`);
}
fs.writeFileSync(`${outDir}/_SUMMARY.tsv`, summary.join('\n') + '\n');
console.log(`extracted ${found.length} literal blocks`);
