"""Rebuild every dataset in src/data/ from the cached sources in tools/.cache/.

Run order matters: units -> heroes -> relics_spells -> core (cross-references the others) -> transcriptions (fills text read off card art).
Usage: python3 -I tools/build_data.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = ["units.py", "heroes.py", "relics_spells.py", "core.py", "transcriptions.py"]

for step in STEPS:
    print(f"== {step}", flush=True)
    r = subprocess.run([sys.executable, "-I", str(ROOT / "tools" / "build" / step)], cwd=ROOT)
    if r.returncode:
        sys.exit(f"{step} failed with exit code {r.returncode}")
print("All datasets rebuilt.")
