import { lazy, Suspense } from 'react'
import { Route, Routes } from 'react-router-dom'
import { Layout } from './components/Layout'
import Home from './pages/Home'

const Units = lazy(() => import('./pages/Units'))
const Heroes = lazy(() => import('./pages/Heroes'))
const Relics = lazy(() => import('./pages/Relics'))
const Spells = lazy(() => import('./pages/Spells'))
const Items = lazy(() => import('./pages/Spells').then(m => ({ default: m.Items })))
const DealerIndex = lazy(() => import('./pages/Dealers').then(m => ({ default: m.DealerIndex })))
const DealerPage = lazy(() => import('./pages/Dealers').then(m => ({ default: m.DealerPage })))
const GuideIndex = lazy(() => import('./pages/Guides').then(m => ({ default: m.GuideIndex })))
const GuidePage = lazy(() => import('./pages/Guides').then(m => ({ default: m.GuidePage })))
const Keywords = lazy(() => import('./pages/Misc').then(m => ({ default: m.Keywords })))
const Rules = lazy(() => import('./pages/Misc').then(m => ({ default: m.Rules })))
const Seasons = lazy(() => import('./pages/Misc').then(m => ({ default: m.Seasons })))
const Packs = lazy(() => import('./pages/Misc').then(m => ({ default: m.Packs })))
const Videos = lazy(() => import('./pages/Misc').then(m => ({ default: m.Videos })))
const Search = lazy(() => import('./pages/Misc').then(m => ({ default: m.Search })))
const NotFound = lazy(() => import('./pages/Misc').then(m => ({ default: m.NotFound })))
const Changes = lazy(() => import('./pages/Misc').then(m => ({ default: m.Changes })))
const CombosPage = lazy(() => import('./pages/Combos').then(m => ({ default: m.CombosPage })))
const MatchupsPage = lazy(() => import('./pages/Combos').then(m => ({ default: m.MatchupsPage })))
const MyBuilds = lazy(() => import('./pages/MyBuilds'))
const About = lazy(() => import('./pages/About'))

export default function App() {
  return (
    <Layout>
      <Suspense fallback={<p className="loading">Loading…</p>}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/guides" element={<GuideIndex />} />
          <Route path="/guides/:slug" element={<GuidePage />} />
          <Route path="/dealers" element={<DealerIndex />} />
          <Route path="/dealers/:route" element={<DealerPage />} />
          <Route path="/dealers/:route/:tab" element={<DealerPage />} />
          <Route path="/units" element={<Units />} />
          <Route path="/heroes" element={<Heroes />} />
          <Route path="/relics" element={<Relics />} />
          <Route path="/spells" element={<Spells />} />
          <Route path="/items" element={<Items />} />
          <Route path="/keywords" element={<Keywords />} />
          <Route path="/rules" element={<Rules />} />
          <Route path="/seasons" element={<Seasons />} />
          <Route path="/packs" element={<Packs />} />
          <Route path="/videos" element={<Videos />} />
          <Route path="/search" element={<Search />} />
          <Route path="/combos" element={<CombosPage />} />
          <Route path="/my-builds" element={<MyBuilds />} />
          <Route path="/matchups" element={<MatchupsPage />} />
          <Route path="/changes" element={<Changes />} />
          <Route path="/about" element={<About />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </Suspense>
    </Layout>
  )
}
