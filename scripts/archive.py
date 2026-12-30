#!/usr/bin/env python3
"""Keep a working copy of the whole site as it looks now, in archive/<date>/.

    python3 scripts/archive.py "What changed about the site today, and why"

Running it again on the same day replaces that day's copy. Earlier days are never touched.
"""
import json, shutil, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive"
SKIP = {"archive", "scripts", "node_modules", "CLAUDE.md", "README.md", "LEARNED.md", "NEEDS_OWNER.md"}


def main(note):
    day = datetime.now(ZoneInfo("America/New_York")).date().isoformat()
    target = ARCHIVE / day
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for item in ROOT.iterdir():
        if item.name in SKIP or item.name.startswith("."):
            continue
        if item.is_dir() and item.name != "editions":
            shutil.copytree(item, target / item.name)
        elif item.is_file():
            shutil.copy2(item, target / item.name)
    # Only the newest edition, so that copies stay small as the days add up.
    newest = max(json.loads((ROOT / "editions/index.json").read_text()))
    (target / "editions").mkdir()
    shutil.copy2(ROOT / f"editions/{newest}.json", target / "editions")
    (target / "editions/index.json").write_text(json.dumps([newest]) + "\n")

    listing = ARCHIVE / "index.json"
    days = json.loads(listing.read_text()) if listing.exists() else []
    headline = json.loads((ROOT / f"editions/{newest}.json").read_text())["headline"]
    days = [d for d in days if d["date"] != day] + [{"date": day, "headline": headline, "changed": note}]
    listing.write_text(json.dumps(sorted(days, key=lambda d: d["date"]), indent=1, ensure_ascii=False) + "\n")
    print(f"Archived {day}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit(__doc__)
    main(sys.argv[1].strip())
