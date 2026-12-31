"""Present-mode budgets: the one place to change them.

check_density.py reads these, and mech_check.sh gates on check_density, so a
change here moves every gate at once. The numbers are a measured pace, not a
law: change them when the classroom says so, and record why in the history
below and in COURSE_SPEC.md section M7.

History
-------
2026-09-03  WORDS 40, BEATS 30 (Neil: the frames were too dense to talk to).
2026-10-08  BEATS 30 -> 20 (Neil: "I can only get through 20 or so slides in a
            single period"). WORDS unchanged. Lab lessons count only the frames
            presented before bench time; their step-by-step procedure frames
            are `:class: read-only`, since teams follow them in read mode.
2026-10-13  Lessons are topics, not periods (Neil): from Module 3 on a lab is a
            child page of its lesson, LNN-lab-<slug>. The budgets apply per
            page. A lab page matches its lesson's key by prefix (L18-lab-...
            is "L18"), as the L04 lab always did, so it is measured against
            its lesson's budget; it is a procedure page and is not run through
            mech_check.sh. No exception needed rekeying: L16 kept its number.
2026-10-13  The L22 and L23 labs became one, L22-L23-lab-tapering-squint
            (Neil). By prefix it is measured against L22's budget; neither
            lab had an exception, so none was merged.
2026-10-17  L18 allowed 21 (Neil): the phase-sweep widget frame was added on
            top of a lesson already cut to 20.
"""

# Words a present frame may show (the LO frame is exempt).
WORDS = 40

# Beats a lesson may have: shown frames in present mode, title and LO included,
# read-only frames excluded. One 53-minute period.
BEATS = 20

# Lessons allowed a different beat budget, with the reason. A lesson cut under
# an earlier budget is listed here until it is recut; delete its entry when it
# is. Keys match the lesson directory name by prefix (e.g. "L18").
BEAT_EXCEPTIONS = {
    # ECE 343 has none yet. (The ECE 444 exceptions this file was copied with
    # were keyed to 444 lesson numbers and did not apply here.)
}


# A lab page is a pre-brief, not a lecture (Neil, 2026-12-30: "I don't want
# the slides to take more than 10 or 15 minutes to present"). Eight beats:
# the title, the objectives, at most five content slides, and What's Next.
# Everything else on the page is `read-only`.
LAB_BEATS = 8


def beat_budget(lesson):
    """The beat budget for a page directory name such as 'L18-beam-steering' or 'L18-lab-beam-steering'."""
    for prefix, (n, _why) in BEAT_EXCEPTIONS.items():
        if lesson.startswith(prefix + "-") or lesson == prefix:
            return n
    if "-lab-" in lesson:
        return LAB_BEATS
    return BEATS


# ---- step frames (Neil, 2026-12-22) ----------------------------------------
# "I'm less concerned about 'how many words' than I am 'no slide should be a
# wall of text'. Text and images/widgets working together to tell a story is
# the way." A frame may explain each step of a derivation in a `:::{step}`
# card that builds with the slide, so its words arrive one sentence at a time
# and are budgeted per card, not against WORDS:
STEP_WORDS = 24      # one step's sentence (inline math counts 1, display math 0)
STEPS = 5            # step cards in one frame
TAKEAWAY_WORDS = 30  # the takeaway bar
