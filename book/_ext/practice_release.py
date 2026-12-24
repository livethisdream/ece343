"""Practice solutions are held back until two lessons later.

Neil, 2026-12-23: "Hold the files back, release when lesson N+2 meets."

The worked solutions are not in this public repo. They live in the private
ece343-faculty repo (Practice/solutions/), and scripts/release_solutions.py
copies each one into book/extras/practice/ once its release date has passed.
The deploy workflow runs that script every day before it builds the site.

A lesson page links both PDFs. While a solutions PDF is absent, this extension
swaps its link for a line that says when it posts, so the page never carries a
dead link. The rule itself is in release_lesson(), which the script imports.
"""
import json
import re
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
PRACTICE = BOOK / "extras" / "practice"
DATES = BOOK.parent / "scripts" / "lesson_dates.json"

LINK = re.compile(
    r'<a class="doc-link doc-key" href="[^"]*/ECE343_L(\d+)_Practice_SOLUTIONS\.pdf"'
    r'[^>]*>.*?</a>'
)


def lesson_dates():
    """{lesson number: "YYYY-MM-DD" or None}, from scripts/lesson_dates.json."""
    raw = json.loads(DATES.read_text())
    return {int(k[1:]): v for k, v in raw.items() if re.fullmatch(r"L\d+", k)}


def release_lesson(n, last):
    """The lesson whose meeting releases lesson n's solutions: n + 2, and the
    last lesson of the course for the sets that have no lesson two later."""
    return min(n + 2, last)


def solutions_name(n):
    return f"ECE343_L{n:02d}_Practice_SOLUTIONS.pdf"


def _hold(app, docname, source):
    last = max(lesson_dates())

    def swap(m):
        n = int(m.group(1))
        if (PRACTICE / solutions_name(n)).exists():
            return m.group(0)
        return (
            '<span class="doc-pending">Solutions post when Lesson '
            f"{release_lesson(n, last)} meets</span>"
        )

    source[0] = LINK.sub(swap, source[0])


def setup(app):
    app.connect("source-read", _hold)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
