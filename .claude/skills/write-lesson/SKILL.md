---
name: write-lesson
description: Write anything a cadet reads on an ECE 343 lesson or lab page to the course's voice, "why", and illustration rules from the first draft, with no review pass afterwards. Use it whenever a thread writes or rewrites a page under book/module*/, or adds so much as one frame, worked example, or paragraph to one.
argument-hint: <lesson number, e.g. 25>
---

# Write a lesson to the rules the first time

Neil, 2026-11-04: "Why do I have to do 3 separate sweeps after a lesson is
run? Why not just build those rules into the creation of lessons?" And on
2026-12-18, of the three-lens review that replaced the sweeps: "running 3
reviews is really inefficient. We should just write like that from the
beginning." So there is no review pass. The rules the voice, why, and
illustration sweeps enforce are applied while you write, and you read your own
draft against them once before the PR (section 4). No reviewer subagents, and
no stop for Neil's pick.

This covers every addition, not only whole lessons. One new frame, a worked
example, an example problem, or a paragraph added to an old page is written the
same way: read `VOICE.md` first, write to it, and run section 3 and 4 on what
you wrote. On 2026-12-15, 32 example problems went in with only "match the
page's voice" and `check_voice.py`; that is the mistake this paragraph is
here to stop. If the work is handed to a subagent, the subagent reads
`VOICE.md` and this skill before it writes.

The sweep skills stay for pages written before this one existed.

The lesson is `$ARGUMENTS`. Read `CLAUDE.md` and `project/ROADMAP.md` first,
as for any work. This skill came from ECE 444, which this course follows
("Follow ECE 444" in CLAUDE.md), so its budgets, gotchas and checks are 444's.
This course's own rules, in its `CLAUDE.md` and `project/ROADMAP.md`,
override 444's where they differ. The one that matters most here: **every
derivation is shown in full** (Neil, 2026-10-19), step by step, as one chain
from the general form to the specific one, where 444 keeps derivations short.
L3 (figures and a derivation) and L6 (calculation and a widget) are the worked
examples.

## 1. Before you write a word

- Read `VOICE.md` in full, every time. It grows, and the newest rules (25,
  first person; 26, every sentence earns its place) are the ones most often
  missed.
- Read the earlier lessons this one builds on and note their notation with
  `grep -n`. A link to an earlier lesson uses that lesson's notation and names
  it. A result that needs a later chapter is quoted, and the page says which
  lesson derives it (L6's coax $L'$ and $C'$).
- Plan the figures and widgets with the outline, not after it. Candidates,
  strongest first (the illustration sweep's list): a mechanism the reader has
  to imagine; a trade with an optimum; a number chain; a rule of thumb against
  its data; a comparison stated in prose; the lesson's central idea, if it
  has no picture. Check `book/extras/viz/` and `viz/img/` for something to
  reuse first. A widget frame is a present beat; count it in the budget
  (`scripts/verify/budgets.py`).
- Figures use plain Unicode labels (ℓ, λ, Δz, R′), not matplotlib's `$...$`
  math, and practice sets write primes as `^{\prime}` (CLAUDE.md, "Two
  things that bit the pilot").

## 2. While you write

Every sentence, as you write it:

- **Earns its place.** Ask what a cadet does or understands differently
  because of it. If nothing, leave it out; if something, say that thing.
  Build anecdotes, history, asides and repeated caveats are the usual
  offenders (VOICE 26).
- **Is in voice.** Complete sentences, active voice with the agent named,
  plain verbs, no kickers, no figurative or money framing, "we" for the
  lesson's own reasoning, first person for Neil and never "the instructor",
  bold on terms not claims, Title Case frame titles that are plain, short (about
  five words: "Gradient Means Change"), and may state the frame's point
  (VOICE 13), American spelling (VOICE.md, all of
  it).
- **States a law by what happens.** "Moving charge creates a magnetic field
  that curls around it", then the amount: "H added up around any closed path
  equals the current through it." Never "circulation" (Neil, 2026-12-30;
  VOICE 29).
- **Says where a result comes from.** Derived on the page, in full, or quoted
  with the lesson that derives it. Define every term the course has not; grep
  the earlier lessons before calling one undefined.
- **Has its numbers recomputed.** Compute every number in Python as you
  write it, not afterwards. Past sweeps found 0.01λ that should have been
  0.15λ, and 20 dB that should have been 23.
- **Agrees with the rest of the lesson.** One value per quantity, everywhere
  it appears.

Every frame:

- A present block is two to four short bullets, a figure, a table, an
  equation chain, or a callout: 40 words at most, and it states the point,
  never a teaser for it. The connective prose goes outside the present
  blocks, where read mode shows it. The one exception is an `Example
  Problem` frame (Neil, 2026-12-15; named "Board Problem" until 2026-12-23,
  when Neil said "Board problem = example problem"): its present block is
  the problem statement alone, for working in class, and the full solution
  is the reading text below it.
- **A derivation, a method, or a worked example is a step frame** (Neil,
  2026-12-22; VOICE 27 and 28). Write it as `:::{step} <one sentence saying
  what we did>` blocks, each holding the equation that step gives, with the
  result in the last one (`:class: result`, which keeps it at full
  strength and adds no color). The steps build one per advance
  in present mode. Put the figure the steps point at in a `:::{present}`
  block before them, so it sits beside the steps and stays put; draw one if
  the lesson has none. End the frame with a `:::{takeaway}` where one
  sentence carries the result. L2 and L3 are the worked examples.
  `check_density.py` budgets a step frame per card (24 words a step, 5 steps
  a frame, 30 words a takeaway), not against the 40-word limit.
- The title frame holds the title, one sentence on what today is for, and the
  locator `Module N: Name · Lesson N`, in that order, with a purpose-made hero
  figure on the right (`title-art`; `scripts/graphics/hero_figures.py`). No
  course number, no instructor names. `CLAUDE.md` has the markup.
- No frame is a title, a sentence, and an equation alone. Pair the text with
  a figure, a widget, or a table (VOICE 28).
- A figure beside a step column gets the narrow track: draw it on a canvas
  about 6 in wide with 13 to 17 pt type, so its labels read from the back of
  the room. `l03_figures.py`'s `lumped_cell()` is the pattern, including one
  variant per frame that marks what that frame is about.
- Pick the layout for each build (`VOICE.md`, "The layout follows what the
  frame is doing"): steps beside a figure, `chain` for algebra with no
  figure, `compare` for two or three cases in panels, `figure-first` for a
  wide figure with captions under it, `big-figure` for a chart the instructor
  traces on, `math-under` to lift the equations out of wordy step cards and
  set them under the figure. No more than two frames in a row share
  a layout, and a figure the steps never point at does not get half a slide.
- Color and every other form of emphasis mean something (Neil, 2026-12-23;
  VOICE 28). Each color, fill, bold, or box draws a distinction the cadet
  can name from the slide alone; if you cannot say what it marks, leave it
  out.
- Figure color on a step frame: navy or blue for the main quantity, purple
  (teal for a second)
  for the one thing the frame points at, the rest faded. No red highlights
  (Neil, 2026-12-23); red only where it is the convention, as for a positive
  charge (VOICE 28).
- A non-trivial equation gets its own display line, and a derivation runs
  general to specific as one chain aligned on the equals signs.
- The frame title is a directive argument, fences nest (`::::` frame, `:::`
  inside), and the frame fits one screen in present mode.
- No math in the raw-HTML objectives list, `\vert` not `|` in table math,
  `\ ` not `\,` or `\;`, no thin spaces (CLAUDE.md gotchas).

Figures and widgets as you go: generators in `scripts/graphics/` through
`apply_font_stack()`, widgets from `book/extras/viz/load-standing-wave.html` (L6's) as
the template and inside `check_widget.py`'s budgets; the illustration
sweep's "Phase 2" section has the details and the screenshot list.

## 3. Check the draft yourself

```sh
python3 scripts/verify/check_voice.py L<NN>        # 0 FAIL; read every WARN
python3 scripts/verify/check_density.py L<NN>      # beats and words
jupyter-book build book/ --all                     # 0 warnings
python3 scripts/verify/check_frames.py L<NN>       # every frame fits
TEXINPUTS=/workspace/latex-tools/tex/latex//: scripts/verify/mech_check.sh <NN> <slug>
python3 scripts/verify/check_page.py moduleNN/L<NN>-<slug>/index.html
```

`check_voice.py` runs in CI on every page, so a FAIL there blocks the PR
anyway. A WARN (passive, money words, third person) on a sentence you wrote
is yours to rewrite before the PR: no new WARN goes in. Compare the WARN
count against `main` and say both numbers in the PR body.

## 4. Read your own draft once against the rules

The script catches the mechanical rules. The rest are yours, and nobody
reads the draft for them after you. Before the PR, read every sentence you
wrote, once, with these open:

- `VOICE.md`, all 26 rules and its "Self-check before reporting" list. The
  ones no script sees: a slide states the point (23), a quantity is not a
  cause (24), first person (25), every sentence earns its place (26), no
  kickers (11), no figurative framing (20), bold on terms not claims (14).
- The "Look for" list in `.claude/skills/why-sweep/SKILL.md` phase 1: every
  result derived on the page or credited to the lesson that derives it,
  every term defined, every number recomputed.
- The ranking list in `.claude/skills/illustration-sweep/SKILL.md` phase 1:
  a mechanism, trade, or comparison the cadet has to imagine gets a figure,
  inside the beat budget.

Fix what you find, rerun section 3, and look at the present-mode screenshot
of every frame you wrote or changed at 390 and 1280. Do not start reviewer
subagents and do not stop for a pick; anything you could not settle
yourself goes in the PR body as a question.

## 5. Finish

The PR body lists the open questions from section 4, the voice WARN count
before and after, and anything outside the lesson's files under "For the
Integrator". A lesson thread does not edit the course's ROADMAP; report status in the PR body.

After the lesson is taught, what the cadets actually tripped over is the one
thing no draft review can catch: when Neil reports it, fix the page in a
short follow-up PR.
