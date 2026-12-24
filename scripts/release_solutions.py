#!/usr/bin/env python3
"""Copy the practice solutions that have been released into the site.

    release_solutions.py --src ../ece343-faculty/Practice/solutions
    release_solutions.py --src DIR --lesson 8      # as if Lesson 8 had met
    release_solutions.py --src DIR --all           # preview every one

The solutions for lesson N are released once lesson N + 2 has met (Neil,
2026-12-23). The course does not run to a fixed calendar, so the release
follows scripts/current_lesson.txt, the number of the last lesson that has
met. The copies land in book/extras/practice/, which git ignores for
SOLUTIONS files, so a solution reaches the site only through this script.

With no --src folder (a build without access to the private repo) the script
releases nothing and exits 0, and the pages say when each solution posts.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "book" / "_ext"))
from practice_release import (  # noqa: E402
    LAST_LESSON, PRACTICE, current_lesson, release_lesson, solutions_name)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--src", type=Path, help="folder holding the SOLUTIONS PDFs")
    ap.add_argument("--lesson", type=int, help="the last lesson that has met; "
                    "defaults to scripts/current_lesson.txt")
    ap.add_argument("--all", action="store_true", help="release every solution")
    args = ap.parse_args()

    if args.src is None or not args.src.is_dir():
        print("release_solutions: no source folder, nothing released")
        return 0

    met = current_lesson() if args.lesson is None else args.lesson
    PRACTICE.mkdir(parents=True, exist_ok=True)

    out, held = [], []
    for n in range(1, LAST_LESSON + 1):
        pdf = args.src / solutions_name(n)
        if not pdf.exists():
            continue
        if args.all or release_lesson(n) <= met:
            shutil.copy2(pdf, PRACTICE / pdf.name)
            out.append(n)
        else:
            held.append(n)

    fmt = lambda ns: ", ".join(f"L{n}" for n in ns) or "none"
    print(f"release_solutions: last lesson met = {met}")
    print(f"  released: {fmt(out)}")
    print(f"  held:     {fmt(held)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
