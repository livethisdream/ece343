# ECE 343 — working notes for Claude

Course site for **ECE 343, Intro to Electromagnetics** (USAFA, Spring 2027),
taught by Maj Ellis (course director) and Dr. Neil Rogers. Jupyter Book under
`book/`, published to GitHub Pages at `livethisdream.github.io/ece343/` on
every push to `main`. 4 modules, 41 lessons, as the course ran in Spring 2025
(Neil, 2026-10-17).

**Follow ECE 444.** `livethisdream/ece444` is the model for this site's
format, conventions, and rules. Its `CLAUDE.md`, `project/ROADMAP.md`,
`COURSE_SPEC.md`, `VOICE.md`, and `REVIEW.md` apply here unless a rule is
about 444's own subject (antennas, the ADALM-PHASER, radar). The shell
(`book/_templates/`, `book/_static/`, `book/_ext/`) and `scripts/verify/` are
444's, with only what a cadet sees changed. Fix the shell in 444 first, then
copy it here.

`project/ROADMAP.md` holds this course's plan and its settled decisions. Read
it before any work.

## What is here

| Path | What |
| :-- | :-- |
| `book/moduleNN/LNN-<slug>/index.md` | the lesson page (a frame page) |
| `book/moduleNN/index.md` | module landing page, generated |
| `book/extras/legacy/*.pdf` | the Spring 2025 Beamer slides and fill-in handouts, served at `/legacy/` |
| `book/extras/handouts/*.pdf` | equation sheet and Smith charts |
| `book/extras/practice/*_blank.pdf` | practice sets, blank copies only; the sources and solutions are in `ece343-faculty/Practice/`, whose `build_practice.sh` publishes the blank here |
| `book/extras/labs/*.pdf` | lab packets, blank copies only; the sources and keys are in `ece343-faculty/Labs/`, whose `build_lab.sh` publishes the blank here |
| `scripts/scaffold_lessons.py` | the manifest: lessons, objectives, readings, legacy decks |

## The manifest

`scripts/scaffold_lessons.py` is the one source for lesson numbers, titles,
objectives, readings, and which Spring 2025 deck a lesson links. It writes the
lesson pages it does not find, regenerates the module pages and
`book/_toc.yml`, and checks that every objective is taught and every linked PDF
exists. **Don't hand-edit `_toc.yml` or a module page**; edit the manifest and
re-run. The schedule and objective tables in `book/syllabus.md` and the deck
tables in `book/materials.md` were generated from it once and are now hand
maintained, so change them together with the manifest.

## Converting a lesson

**Write it with the `write-lesson` skill** (Neil, 2026-11-04, from ECE 444:
"why not just build those rules into the creation of lessons?"). Anything a
cadet reads on a lesson or lab page, from a whole lesson down to one added
frame, applies the voice, why, and illustration rules while it is written.
**There is no review pass afterwards** (Neil, 2026-12-18: "running 3 reviews
is really inefficient. We should just write like that from the beginning"):
read `VOICE.md` before writing, read your own draft against it once before the
PR, and do not run the three-lens review or stop for a pick. The three sweep
skills are for pages written before the skill existed.
`scripts/verify/check_voice.py` holds the mechanical rules and runs in CI on
every page, so a FAIL blocks the PR; a new WARN on a sentence you wrote is
yours to rewrite.

**Step frames** (Neil, 2026-12-22, after a deck he admired: slides "need to
have explanations or descriptions of each step that build with the slide",
and "no slide should be a wall of text. Text and images/widgets working
together to tell a story is the way"). A derivation, a method, or a worked
example is written as `:::{step} <sentence>` blocks beside a figure, with a
`:::{takeaway}` bar where one sentence carries the result; present mode shows
one step per advance. A frame's `:class:` picks one of six layouts for the
build (beside a figure, `chain`, `compare`, `figure-first`, `big-figure`
for a chart the instructor traces on, and `math-under`, which sets each
step's equation under the figure and leaves the steps as words), and no more than
two frames in a row share one (Neil, 2026-12-24: "does every slide have to
have that exact same format?"). Frame titles may state the point in plain English.
**L2 through L36 and L41 are in this format**, all with mixed layouts (L2 and L3 were
the pilot, L4 the sample for mixed layouts); the rest move a few lessons at a
time, in lesson order (Neil, 2026-12-24). An example-problem frame is the
statement alone with open space, because the instructor works it by hand with
the pen. `VOICE.md` rules 13, 27, and 28 and the `write-lesson` skill hold
the rules. The step and takeaway pieces of the shell (`book/_ext/frames.py`,
`book/_static/frames.css`, `book/_static/frames.js`) were built here first, at
Neil's direction ("343 first, as it's closest to the boat"), and still have
to be copied to 444.

**Lab pages present in 10 to 15 minutes** (Neil, 2026-12-30: "I don't want
the slides to take more than 10 or 15 minutes to present"). A lab page
(`LNN-lab-<slug>`: L15, L16, L26, L32, L41) presents at most eight beats: the
title, the objectives, at most five content slides of three or four steps,
and What's Next. `scripts/verify/budgets.py` holds the limit (`LAB_BEATS`) and
`check_density.py` fails a lab page over it. Everything else stays on the page
as `read-only` reading: equipment, safety, procedure, teams, the report, the
packet or notebook links, and any concept past the five. At most one
`Pre-Lab:` prediction is presented, as a statement with no answer.

**The pen** (Neil, 2026-12-24: "a way to annotate the slides by hand ...
another layer"). `book/_static/ink.js` lays a transparent canvas over each
frame in present mode: `W` or tools → pen turns it on, `1`–`4` pick a color,
`E` erases, `Z` undoes, `C` clears the slide, and `B` swaps the slide for a
blank board with its own ink. `X` exports the lesson as slides with the ink
on top, through the browser's print dialog ("Save as PDF"): the page is the
size of the window, one frame a sheet, every step shown. Ink is kept for the browser tab only
(sessionStorage), is hidden in read mode and print, and is never uploaded.
It was built here first and still has to be copied to 444.

**The title page** (Neil, 2026-12-24) is what cadets see as they walk in. It
reads top to bottom: the title, one sentence on what today is for, then the
locator `Module 1: Foundations · Lesson 2`, module first. It carries no course
number and no instructor names. A lesson moved to the step format also gets a
**hero figure** on the right half: add `title-art` to the title frame's class
and a `<div class="title-hero"><img src="../../viz/img/LNN-hero.svg" alt=""></div>`
as its last line. Heroes are purpose-made, one function a lesson in
`scripts/graphics/hero_figures.py`: no labels, axes, or caption, mid-tone
strokes on a transparent ground so they read on the light and the dark page,
and plain paths (the first Lesson 2 hero was an 11 MB stream plot). **L2
through L36 and L41 have heroes**; the others get theirs with the step-frame rollout.

Lessons move to the 444 format one at a time. **L3 and L6 are the worked
examples** (pilot, 2026-10-18): L3 for a lesson built on figures and a
derivation, L6 for one built on calculation and a widget. A converted lesson is
one bundle:

| What | Path |
| :-- | :-- |
| the frame lesson | `book/moduleNN/LNN-<slug>/index.md` (replaces the generated page) |
| its figures | `book/extras/viz/img/LNN-*.svg`, from `scripts/graphics/lNN_*.py` |
| its title-page hero | `book/extras/viz/img/LNN-hero.svg`, from `scripts/graphics/hero_figures.py` |
| a widget, where one earns its place | `book/extras/viz/<name>.html` |
| its practice set (private repo) | `ece343-faculty/Practice/ECE343_Practice_LNN.tex` |
| the blank PDF (committed here) | `book/extras/practice/ECE343_LNN_Practice_blank.pdf` |
| the solutions PDF (committed in the private repo) | `ece343-faculty/Practice/solutions/ECE343_LNN_Practice_SOLUTIONS.pdf` |

Then set the lesson's decks to `[]` in the manifest and update its row in the
Spring 2025 slide tables on `book/materials.md`.

**Every derivation is shown in full** (Neil, 2026-10-19). This is where 343
departs from 444, whose spec keeps derivations short. A result the course
uses is derived on the page, step by step, as one chain from the general form
to the specific one (444's `VOICE.md` rule 19): L3 goes from Kirchhoff's laws
on a lossy section, through the difference quotient and the limit, to the
telegrapher's equations; L6 derives $\Gamma$ and the standing-wave magnitude.
Present mode shows the chain; the depth text names each step. Prerequisite
mathematics is the exception: a result from calculus is stated and
illustrated, not derived (Neil, 2026-12-23, of L2: "The Euler formula and
the Taylor series link is a distraction"). A side result that follows in
two lines of algebra is stated on the page and derived in the practice set
(Neil, same day, of the cosine and sine forms of Euler's identity). The only results
quoted without derivation are ones that need a later chapter, and the page
says which lesson derives them (L6's coax $L'$ and $C'$).

There are **no reveal.js decks** in this course: present mode on the frame page
is the slide view. Read 444's `COURSE_SPEC.md` sections 2, 4, 5, and 8, and
`VOICE.md`, before writing; the deck section does not apply.

Before the PR, all of these pass for the lesson:

```sh
scripts/verify/check_density.py LNN       # 20 beats, 40 words a present frame, 24 a step
jupyter-book build book/ --all            # 0 warnings
scripts/verify/check_frames.py LNN        # every frame fits one screen
scripts/verify/check_page.py moduleNN/LNN-<slug>/index.html
scripts/verify/check_widget.py book/extras/viz/<name>.html   # if any
TEXINPUTS=<latex-tools>/tex/latex//: bash ../ece343-faculty/Practice/build_practice.sh NN
```

Two things that bit the pilot:

- **Figures use plain Unicode labels** (ℓ, λ, Δz, R′), not matplotlib's
  `$...$` math. With `svg.fonttype: none` the math glyphs come out as the wrong
  characters in a browser. `l03_figures.py` has a `lab()` helper for a symbol
  with a subscript.
- **Write primes as `^{\prime}` in practice sets**, never `'`. A bare `R'` in
  math inside a `\question` overflows TeX's input stack with the house macros.

## Practice solutions are held back

**The solutions for lesson N post once lesson N+2 has met** (Neil,
2026-12-23: "Hold the files back, release when lesson N+2 meets"). Until then
the file is not on the site at all. The release follows the course, not a
calendar (Neil, 2026-12-24: "We flex as needed and get through what we get
through").

- The sources and the built SOLUTIONS PDFs are in the private repo,
  `ece343-faculty/Practice/`. `.gitignore` here blocks
  `book/extras/practice/*_SOLUTIONS.pdf`; never commit one.
- `scripts/current_lesson.txt` holds the number of the last lesson that has
  met. Neil sets it from the Actions tab: "GitHub Pages" → "Run workflow" →
  the lesson number. The workflow commits the number and redeploys. Editing
  the file and pushing does the same.
- `scripts/release_solutions.py` copies in the released solutions on every
  deploy, reading the private repo with the `FACULTY_DEPLOY_KEY` secret. The
  last sets, which have no lesson two later, post when Lesson 41 has met.
- A lesson page links both PDFs as before. `book/_ext/practice_release.py`
  swaps a solutions link whose file is absent for "Solutions post when Lesson
  N+2 meets", so a local build without the private repo has no dead links.
  To preview with every solution:
  `scripts/release_solutions.py --src ../ece343-faculty/Practice/solutions --all`.
- **No hanging indents, anywhere** (Neil, 2026-12-29: "never ever ever use
  hanging indents. I hate them"). In a practice set a question or part is a
  block paragraph: the label starts at the left margin and wrapped lines
  return to it (`latex/ECE343_Practice_main.tex`, `\flushitems`). The
  instruction lines under the objective carry no bold.
- After editing a set, rebuild it and commit in **both** repos: the blank here,
  the source and the SOLUTIONS PDF there.

## Build and verify

```sh
pip install -r requirements.txt     # Python 3.10-3.12; 3.13 lacks imghdr
jupyter-book build book/ --all      # ALWAYS --all
scripts/verify/check_shell.py
scripts/verify/check_frames.py
scripts/verify/check_bar.py
```

## Public repo

This repo is **public**. The Beamer slide sources, assessments, keys, grades,
and anything answer-bearing live in the private `livethisdream/ece343-faculty`,
never here. That includes the practice-set sources and their worked
solutions, which this course holds back where 444 publishes them.
Only built PDFs a cadet should see are committed. `.gitignore` blocks the usual
names, but check every PDF before adding it.

American spelling everywhere. No thin spaces. Never MATLAB for anything a cadet
runs.
