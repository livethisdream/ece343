---
frame_view: true
---

# L1 - Course Introduction

::::{frame}
:class: title-frame

<h1 class="frame-title">Course Introduction</h1>

<div class="title-rule"></div>

Today we look at where electromagnetics shows up, and at how this course runs.

Module 1: Foundations · Lesson 1
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '1'">
  <li>I can articulate what I will learn and how I will be assessed in this course.</li>
  <li>I can articulate practical applications of electromagnetics.</li>
</ol>

:::{depth}
Every circuit course so far has treated a wire as an ideal connection and a
component as a lumped element that obeys Kirchhoff's laws. That model works
because the circuits were small compared to the wavelength of their signals.
**Electromagnetics** is the theory underneath it: the electric and magnetic
fields that charges and currents create, and the waves those fields form when
they change in time. This lesson shows where that theory matters in the
systems you will work with, and lays out how the course builds it, from the
transmission line to the plane wave.
:::
::::

::::{frame} What Electromagnetics Is
:::{present}
- **Electromagnetics** is the study of electric and magnetic fields, the charges and currents that create them, and the waves they form.
- Circuit theory is its low-frequency limit, for circuits much smaller than a wavelength.
:::

Circuit theory describes a network with voltages and currents at a handful of
nodes. Electromagnetics describes the fields everywhere in space: the electric
field between two conductors, the magnetic field around a current, and the way
each one changes when the other does. When a circuit is small compared to the
wavelength of its signals, the fields settle everywhere in the circuit at
essentially the same instant, and the voltages and currents at the nodes are
all we need. When it is not, the fields take time to travel, and we need the
full theory. This course builds that theory and shows exactly where the circuit
model fails.
::::

::::{frame} Where It Shows Up
:::{present}
- **Systems**: radar, GPS, satellite and tactical data links, cellular and Wi-Fi networks, electronic warfare.
- **Hardware**: coaxial cable, circuit-board traces, twisted pair, connectors, antennas.
- **Measurement**: network analyzers, nondestructive inspection of aircraft structures.
:::

Almost every system an Air Force engineer touches moves information with
electromagnetic waves. A radar transmits a wave and measures what reflects; GPS
receivers time waves from satellites; data links, satellite communications, and
cellular and Wi-Fi networks all send waves through the air. Inside each of those
systems, the signals move through hardware that electromagnetics governs: the
coaxial cable from a radio to its antenna, the microstrip traces on a circuit
board, the twisted pairs in a network cable. Electromagnetic testing also finds
cracks and corrosion in aircraft structures without taking them apart. In each
case, the questions are the same ones this course answers: how a signal travels,
how much of it reflects, and how much arrives.
::::

::::{frame} The Electromagnetic Spectrum
:::{present}
<img src="../../viz/img/L01-spectrum.svg"
     alt="The electromagnetic spectrum from 10 Hz to 10 PHz with wavelength above: the 60 Hz power grid at 5000 km, AM radio at 300 m, FM radio at 3 m, GPS at 19 cm, X-band radar at 3 cm, and visible light at 600 nm"
     style="max-width: 680px; width: 100%; display: block; margin: 0 auto;">
:::

$$\lambda = \frac{c}{f}, \qquad c = 3 \times 10^8\ \text{m/s}$$

Every one of these systems uses the same physics at a different frequency. The
wavelength in free space is the speed of light divided by the frequency, so the
spectrum runs from the 5000 km wavelength of the 60 Hz power grid to the 600 nm
wavelength of visible light. The wavelength sets the scale on which
electromagnetic effects appear. A GPS signal at 1.575 GHz has a 19 cm
wavelength, the size of a handheld receiver; an X-band radar at 10 GHz has a
3 cm wavelength, which is why its antenna elements are a few centimeters
across. Lesson 3 uses the same ratio to decide when a wire stops behaving like a
wire.
::::

::::{frame} Demo: A Phone in a Can
:::{present}
<img src="../../viz/img/L01-demo-can.svg"
     alt="A phone standing inside an open metal can, a lid above it, and a cell signal arriving from the left."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

- A phone rings inside an open metal can.
- **Predict**: does it still ring with the lid pressed on?
:::

With the lid on, the phone stops ringing. The signal that reaches the can is
an electromagnetic wave, and its electric field drives currents in the metal.
Those currents create a second field that cancels the first one inside the
can, so almost nothing reaches the phone. A gap lets the wave in only when it
is a sizable fraction of a wavelength across, and a cell signal near 2 GHz has
a 15 cm wavelength, so the seam under a pressed-on lid is far too small.
Lesson 24 shows why the field inside a conductor is zero, and Lesson 38 shows
that a conductor reflects the whole wave.
::::

::::{frame} Demo: Three Polarizers
:::{present}
<img src="../../viz/img/L01-demo-polarizers.svg"
     alt="Light passes through two polarizing sheets with axes at 0 and 90 degrees; a third sheet turned 45 degrees sits between them, and a question mark marks the light that comes out."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

- Two polarizers turned 90° apart pass no light.
- **Predict**: what do we see when a third goes between them, turned 45°?
:::

The screen gets brighter. Adding a third sheet that absorbs light lets light
through. A polarizer passes the part of the wave's electric field that lies
along its axis. The first sheet leaves a field along 0°, which has no part
along 90°, so the crossed pair is dark. The middle sheet passes the part of
that field along 45°, and a field along 45° does have a part along 90°. With
ideal sheets, one eighth of the light that enters comes out. The direction of
a wave's electric field is its polarization, which Lesson 37 defines.
::::

::::{frame} Maxwell's Equations
:::{present}
| Law | Point form |
| :-- | :-- |
| Gauss's law | $\nabla \cdot \mathbf{D} = \rho_v$ |
| Gauss's law for magnetism | $\nabla \cdot \mathbf{B} = 0$ |
| Faraday's law | $\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$ |
| Ampere's law | $\nabla \times \mathbf{H} = \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t}$ |
:::

Four equations describe every electromagnetic effect in this course. **Gauss's
law** says electric charge is the source of electric flux. **Gauss's law for
magnetism** says magnetic flux has no source: magnetic field lines always close.
**Faraday's law** says a changing magnetic field creates an electric field that
curls around it, which is how a transformer and a generator work. **Ampere's law**
says a current, or a changing electric field, creates a magnetic field that curls
around it. The
last two together are what let a wave exist: each changing field creates the
other. Lesson 2 defines the four fields in these equations, Modules 2 and 3 build
each law from experiment, and Module 4 puts them together.
::::

::::{frame} Demo: A Magnet in a Pipe
:::{present}
<img src="../../viz/img/L01-demo-pipe.svg"
     alt="The same magnet held above a copper pipe and above a plastic pipe, with an arrow showing each one about to drop."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

- We drop the same magnet through a copper pipe and a plastic pipe. A magnet does not stick to copper.
- **Predict**: which one lands first, and by how much?
:::

The magnet in the plastic pipe lands almost at once. The one in the copper
pipe takes seconds. As the magnet falls, the magnetic flux through each ring
of the pipe wall changes, and Faraday's law says a changing flux creates an
electric field around it. Copper conducts, so that field drives a current
around the wall, and the current's own magnetic field pushes back on the
magnet. Plastic does not conduct, so no current flows and nothing slows the
fall. Lesson 33 states Faraday's law and Lenz's law, which gives the direction
of the push.
::::

::::{frame} Kirchhoff's Voltage Law From Faraday's Law
:::{present}
$$\begin{aligned} \oint_C \mathbf{E} \cdot d\boldsymbol{\ell} &= -\frac{d}{dt}\int_S \mathbf{B} \cdot d\mathbf{s} \\ \sum_{\text{loop}} v_k &= -\frac{d\Phi}{dt} \\ \sum_{\text{loop}} v_k &= 0 \quad \text{when } \frac{d\Phi}{dt} \approx 0 \end{aligned}$$
:::

Circuit laws are special cases of Maxwell's equations. Faraday's law in integral
form says the line integral of the electric field around a closed path equals the
negative rate of change of the magnetic flux $\Phi$ through the path. Around a
circuit loop, the line integral of $\mathbf{E}$ across each element is the
voltage across that element, so the left side is the sum of the voltages around
the loop. When the loop is small and the magnetic flux through it changes
slowly, the right side is negligible, and the result is Kirchhoff's voltage law.
At high frequency, or in a large loop, the flux term no longer vanishes, and
neither does the sum of the voltages.
::::

::::{frame} Kirchhoff's Current Law From Charge Conservation
:::{present}
$$\begin{aligned} \oint_S \mathbf{J} \cdot d\mathbf{s} &= -\frac{dQ_\text{enc}}{dt} \\ \sum_{\text{node}} i_k &= -\frac{dQ_\text{enc}}{dt} \\ \sum_{\text{node}} i_k &= 0 \quad \text{when } \frac{dQ_\text{enc}}{dt} \approx 0 \end{aligned}$$
:::

Charge is conserved, so the net current flowing out through any closed surface
equals the rate at which the charge inside it decreases. Wrapping the surface
around a circuit node, the surface integral of the current density is the sum of
the currents leaving the node. When no charge builds up at the node, the right
side is zero, and the result is Kirchhoff's current law. On a transmission line,
charge does build up along the conductors as the wave passes, and Lesson 3 shows
how the line's capacitance accounts for it.
::::

::::{frame} Demo: An Echo on a Cable
:::{present}
<img src="../../viz/img/L01-demo-cable.svg"
     alt="A pulse generator and an oscilloscope joined at one end of a long cable with an open far end; a pulse travels down the cable and a question mark marks what comes back."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

- A generator sends one short pulse into a long cable with nothing connected at the far end.
- **Predict**: what does the oscilloscope at the near end show?
:::

The oscilloscope shows the pulse twice: once as it leaves, and again a
fraction of a microsecond later, after it has traveled to the open end and
back. In RG-58 cable a signal travels at $2 \times 10^8$ m/s, so a 30 m cable
returns the echo 300 ns after the pulse. Circuit theory treats a wire as one
node with one voltage, and it has no way to produce that delay or that second
pulse. When we short the far end, the echo comes back upside down. Lesson 6
finds how much of a wave reflects from the end of a line, and Lesson 14 follows
a pulse through every bounce.
::::

::::{frame} How the Course Is Organized
:::{present}
| Module | Topic | Lessons |
| :-- | :-- | :-- |
| 1 | Fields, transmission lines, the Smith chart | 1–16 |
| 2 | Vector calculus and electrostatics | 17–26 |
| 3 | Current and magnetostatics | 27–32 |
| 4 | Maxwell's equations and plane waves | 33–41 |
:::

The course starts where circuit theory first fails: the transmission line, the
place a cadet is most likely to meet electromagnetics on a bench. Module 1
treats it with voltages and currents, and it ends with a lab on a network
analyzer. Modules 2 and 3 then build the field theory underneath, starting with
the vector calculus it needs: the electric field of charges at rest, and the
magnetic field of steady currents. Module 4 lets the fields change in time,
completes Maxwell's equations, and finds the uniform plane wave, the wave that
carries a radar pulse or a GPS signal through the air. Each module has a lab.
::::

::::{frame} How You Are Graded
:::{present}
| Component | Weight |
| :-- | :-- |
| Four graded reviews, 10% each, revisions allowed | 40% |
| Final exam | 30% |
| Practice problems | 10% |
| Labs | 10% |
| Unannounced quizzes | 10% |
| IP points: EI and extra credit | up to 6% more |
:::

Four graded reviews, one per module, assess every learning objective. Each
objective is scored on a binary scale: a 1 means you have mastered the
objective, and a 0 comes with feedback. If you made a real attempt on time, you
may revise your work until you earn the 1. The final exam is graded on a
specification scale of 0, 0.5, or 1 per problem. Both are individual work. Engagement is the practice problem
sets and the labs, 10% each, with every set and every lab weighted equally.
Short, unannounced quizzes in class, weighted equally, make up the rest.
Instructor Prerogative (IP) points add up to 6% on top: you earn them by coming
to extra instruction and through any extra credit we offer. The [syllabus](../../syllabus.md)
has the details, the policies, and the full schedule.
::::

::::{frame} How You May Use Generative AI
:::{present}
| Work | USAFA level | What you may do |
| :-- | :-: | :-- |
| Studying | no limit | Ask AI to explain anything |
| Practice sets and labs | 3 | Do the work, then ask for feedback |
| GRs | 1 | AI explains concepts only |
| Quizzes, final exam | 0 | Use no AI |
:::

We are pro-AI. We highly encourage you to use generative AI to learn the
material outside your graded work, for example to explain a topic or concept
that is unclear. Check what it tells you against the lesson and the textbook,
because these tools often get field and transmission-line problems wrong. On
graded work, USAFA defines seven levels of use, from Level 0, no AI in any
manner, to Level 6, unrestricted. Each assignment states its level in its
instructions. Level 3 means you do the work yourself, then may ask AI for
feedback on it and make your own corrections. Level 1, on a GR, means AI may
explain a concept but sees none of the GR and none of your work on it. Name any AI tool you used, and
how you used it, in your Documentation statement. The
[syllabus](../../syllabus.md) lists all seven levels.
::::

::::{frame} How Each Lesson Works
:::{present}
- **Before class**: read the assigned sections of Ellingson.
- **In class**: this page, in present mode.
- **After class**: the page in read mode, then the practice set.
- **Two lessons later**: the practice set is due on Gradescope and its solutions post.
:::

Each lesson page is both the slides and the notes. In present mode it shows the
key points and equations we work through in class; in read mode, the default, it
adds the full explanation and every step of each derivation. The course text is
Ellingson, *Electromagnetics*, Vol. 1, which is free online, and each lesson ends
with the sections to read before the next one. Each lesson also has a practice
set. Upload your work to Gradescope before the class two lessons later meets:
the Lesson 5 set is due before Lesson 7. We post the solutions on the due
date, so a set turned in after that earns no credit. Bring questions to EI. The
[materials page](../../materials.md) collects the text, the equation sheet, the
Smith charts, and every handout in one place.
::::

::::{frame} Join the Course Discord
:::{present}
- **Join**: scan the code we show in class. The invite also comes by email.
- **Open** the server's menu and choose **Edit Server Profile**.
- **Set** your server nickname to your first and last name.
:::

The course has a Discord server for questions between classes. We show the
invite in class and send it by email; it is not posted on this site, and it
works for a limited time, so join this week. Discord shows your account's
username by default, which tells us nothing about who you are, so change your
nickname on this server to your first and last name before you post. The
nickname applies to this server only and leaves your username everywhere else
as it is. We remove accounts that are not on the course roster.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Electromagnetics | Fields, their sources, and the waves they form | circuit theory is the small-circuit limit |
| Wavelength | Free-space distance for one cycle | $\lambda = c/f$, $c = 3 \times 10^8$ m/s |
| Maxwell's equations | Gauss, Gauss for magnetism, Faraday, Ampere | four equations, all of electromagnetics |
| KVL | Faraday's law with negligible changing flux | $\sum v_k = 0$ |
| KCL | Charge conservation with no charge buildup | $\sum i_k = 0$ |
| Grading | GRs, final, engagement, quizzes | 40%, 30%, 20%, 10% |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L01_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L01_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 2**: the language of the course, fields and phasors, and the four field quantities in Maxwell's equations.
- **Lesson 3**: the first place circuit theory fails, the transmission line.
:::

Lesson 2 sets up the tools every later lesson uses. It defines scalar and vector
fields, describes a wave mathematically, and develops phasors, which turn every
sinusoidal signal into a single complex number. It then defines the electric and
magnetic fields and flux densities in Maxwell's equations, and the material
properties that connect them. With those in hand, Lesson 3 takes up the
transmission line.

Before Lesson 2, read Chapter 2 of Ellingson, *Electromagnetics*, Vol. 1.
::::
