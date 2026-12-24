"""Practice solutions are held back until two lessons later.

Neil, 2026-12-23: "Hold the files back, release when lesson N+2 meets."
Neil, 2026-12-24, on tying that to calendar dates: "trying to align them with
a calendar is more work than it's worth. We flex as needed and get through
what we get through." So the release follows the course, not the calendar:
scripts/current_lesson.txt holds the number of the last lesson that has met,
and lesson N's solutions are out once that number reaches N + 2.

The worked solutions are not in this public repo. They live in the private
ece343-faculty repo (Practice/solutions/), and scripts/release_solutions.py
copies the released ones into book/extras/practice/ before the site builds.

A lesson page links both PDFs. While a solutions PDF is absent, this extension
swaps its link for a line that says when it posts, so the page never carries a
dead link. The rule itself is in release_lesson(), which the script imports.
"""
import re
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
PRACTICE = BOOK / "extras" / "practice"
CURRENT = BOOK.parent / "scripts" / "current_lesson.txt"
LAST_LESSON = 41      # the course has 41 lessons (scripts/scaffold_lessons.py)

LINK = re.compile(
    r'<a class="doc-link doc-key" href="[^"]*/ECE343_L(\d+)_Practice_SOLUTIONS\.pdf"'
    r'[^>]*>.*?</a>'
)


def current_lesson():
    """The number of the last lesson that has met; 0 before the course starts."""
    return int(CURRENT.read_text().split()[0])


def release_lesson(n, last=LAST_LESSON):
    """The lesson whose meeting releases lesson n's solutions: n + 2, and the
    last lesson of the course for the sets that have no lesson two later."""
    return min(n + 2, last)


def solutions_name(n):
    return f"ECE343_L{n:02d}_Practice_SOLUTIONS.pdf"


def _hold(app, docname, source):
    def swap(m):
        n = int(m.group(1))
        if (PRACTICE / solutions_name(n)).exists():
            return m.group(0)
        return (
            '<span class="doc-pending">Solutions post when Lesson '
            f"{release_lesson(n)} meets</span>"
        )

    source[0] = LINK.sub(swap, source[0])


def setup(app):
    app.connect("source-read", _hold)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
