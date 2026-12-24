#!/usr/bin/env python3
"""Copy the practice solutions that are due into the site.

    release_solutions.py --src ../ece343-faculty/Practice/solutions
    release_solutions.py --src DIR --today 2027-02-01    # as of another day
    release_solutions.py --src DIR --all                 # preview every one

The solutions for lesson N go live on the day lesson N + 2 meets (Neil,
2026-12-23). The dates are in scripts/lesson_dates.json; a lesson with no
date releases nothing. "Today" is the date in Colorado, since the job runs on
a UTC clock. The copies land in book/extras/practice/, which git ignores for
SOLUTIONS files, so a solution reaches the site only through this script.

With no --src folder (a build without access to the private repo) the script
releases nothing and exits 0, and the pages say when each solution posts.
"""
import argparse
import datetime as dt
import shutil
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "book" / "_ext"))
from practice_release import PRACTICE, lesson_dates, release_lesson, solutions_name  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--src", type=Path, help="folder holding the SOLUTIONS PDFs")
    ap.add_argument("--today", help="YYYY-MM-DD; defaults to today in Colorado")
    ap.add_argument("--all", action="store_true", help="release every solution")
    args = ap.parse_args()

    if args.src is None or not args.src.is_dir():
        print("release_solutions: no source folder, nothing released")
        return 0

    today = (dt.date.fromisoformat(args.today) if args.today
             else dt.datetime.now(ZoneInfo("America/Denver")).date())
    dates = lesson_dates()
    last = max(dates)
    PRACTICE.mkdir(parents=True, exist_ok=True)

    out, held = [], []
    for n in sorted(dates):
        pdf = args.src / solutions_name(n)
        if not pdf.exists():
            continue
        when = dates.get(release_lesson(n, last))
        if args.all or (when and today >= dt.date.fromisoformat(when)):
            shutil.copy2(pdf, PRACTICE / pdf.name)
            out.append(n)
        else:
            held.append(n)

    fmt = lambda ns: ", ".join(f"L{n}" for n in ns) or "none"
    print(f"release_solutions: as of {today}")
    print(f"  released: {fmt(out)}")
    print(f"  held:     {fmt(held)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
