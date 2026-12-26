---
frame_view: true
---

# L11 - Smith Charts II

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Smith Charts II</h1>

<div class="title-rule"></div>

Today we move along the line by turning around the chart.

Module 1: Foundations · Lesson 11

<div class="title-hero"><img src="../../viz/img/L11-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 4">
  <li>I can identify the various quantities represented on the Smith Chart.</li>
  <li>I can use the Smith Chart to solve transmission line problems.</li>
</ol>

:::{depth}
Lesson 10 placed a load on the Smith chart and read its reflection coefficient
and VSWR. A load alone is only the start of a transmission line problem. The
questions that matter are what impedance the source sees at the far end of the
line, where the voltage peaks, and what admittance a shunt element must cancel.
Today we show that each of those answers comes from one move on the chart: a
rotation around the load's VSWR circle. We derive why the move is a rotation,
derive the input impedance formula of Lesson 7 from it, and read admittances
and voltage extremes off the same picture. We also find where a short circuit
and an open circuit sit when we read the chart as admittance, because that is
where a shorted stub and an open stub start.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 6: Γ at a distance $d$ from the load**

$$\Gamma(d) = \Gamma_L e^{-j2\beta d}, \qquad \beta = \frac{2\pi}{\lambda}$$

**Lesson 10: the chart is the Γ plane**

$$z = \frac{1 + \Gamma}{1 - \Gamma}$$
:::

We put the load at $z = 0$ on the line and measure distance $d = -z$ back
toward the source. Lesson 6 showed that the ratio of the reflected wave to the
incident wave at that point is the load's reflection coefficient multiplied by
$e^{-j2\beta d}$: the incident wave travels $d$ to reach the load and the
reflected wave travels $d$ back. Lesson 10 showed that every point of the
$\Gamma$ plane carries one normalized impedance. We now put the two results
together.
::::

::::{frame} Moving Toward the Source Turns Γ Clockwise
:class: big-figure

:::{present}
<img src="../../viz/img/L11-turn.svg"
     alt="Smith chart with the load's reflection coefficient in the upper half, on a circle of constant magnitude centered on the chart. An arc labeled 2 beta d runs clockwise along the circle from the load to the point Gamma of d in the lower half"
     style="max-width: 470px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We write $\Gamma_L$ in polar form, so the factor $e^{-j2\beta d}$ joins the angle.
$$\Gamma(d) = \class{q2}{\vert\Gamma_L\vert} e^{j\left(\theta_\Gamma - \class{q1}{2\beta d}\right)}$$
:::
:::{step} The magnitude $\class{q2}{\vert\Gamma_L\vert}$ does not change, so the point stays on the load's VSWR circle.
:::
:::{step} The angle falls by $\class{q1}{2\beta d}$, and a falling angle is a clockwise turn.
:::
:::{step} A full turn is $2\beta d = 2\pi$, so the impedance repeats every half wavelength.
:class: result
$$d = \frac{2\pi}{2\beta} = \frac{\lambda}{2}$$
:::
:::{takeaway}
Moving toward the source, or **generator**, is clockwise. Moving toward the load is counterclockwise.
:::

Writing $\Gamma_L$ in polar form shows what the factor $e^{-j2\beta d}$ does. It
leaves the magnitude alone, so the point stays on the circle of constant
$\vert\Gamma\vert$ that Lesson 10 called the VSWR circle; on a lossless line the
VSWR is the same everywhere. It subtracts $2\beta d$ from the angle, and a
falling angle is a clockwise turn. The figure draws the turn for the load of
Lesson 10, $z_L = 1.5 + j1.2$. A full turn needs $2\beta d = 2\pi$, which is
$d = \lambda/2$, so the impedance on any lossless line repeats every half
wavelength. Moving toward the source, or **generator**, is clockwise; moving
toward the load is counterclockwise.
::::

::::{frame} The Rotation Gives the Input Impedance of Lesson 7
:class: chain

:::{step} We substitute $\Gamma(d)$ into the mapping of Lesson 10.
$$z(d) = \frac{1 + \Gamma_L e^{-j2\beta d}}{1 - \Gamma_L e^{-j2\beta d}}$$
:::
:::{step} We write $\Gamma_L = \frac{z_L - 1}{z_L + 1}$ and multiply the numerator and denominator by $\left(z_L + 1\right)e^{j\beta d}$.
$$= \frac{\left(z_L + 1\right)e^{j\beta d} + \left(z_L - 1\right)e^{-j\beta d}}{\left(z_L + 1\right)e^{j\beta d} - \left(z_L - 1\right)e^{-j\beta d}}$$
:::
:::{step} We group the terms with $z_L$ and the terms without it.
$$= \frac{z_L\left(e^{j\beta d} + e^{-j\beta d}\right) + \left(e^{j\beta d} - e^{-j\beta d}\right)}{\left(e^{j\beta d} + e^{-j\beta d}\right) + z_L\left(e^{j\beta d} - e^{-j\beta d}\right)}$$
:::
:::{step} Euler's identity turns each sum into $2\cos\beta d$ and each difference into $j2\sin\beta d$. Dividing by $2\cos\beta d$ gives Lesson 7's result, normalized.
:class: result
$$= \frac{2z_L\cos\beta d + j2\sin\beta d}{2\cos\beta d + j2z_L\sin\beta d} = \frac{z_L + j\tan\beta d}{1 + jz_L\tan\beta d}$$
:::

The rotation gives the input impedance formula of Lesson 7 without the voltage
and current waves. We substitute $\Gamma(d)$ into the mapping from Lesson 10 and
write $\Gamma_L$ in terms of $z_L$. Multiplying the numerator and denominator by
$\left(z_L + 1\right)e^{j\beta d}$ clears both fractions. We then group the
terms with $z_L$ and the terms without it and use
$e^{j\beta d} + e^{-j\beta d} = 2\cos\beta d$ and
$e^{j\beta d} - e^{-j\beta d} = j2\sin\beta d$. Dividing the top and bottom by
$2\cos\beta d$ gives the normalized form of Lesson 7's result. The algebra and
the rotation are the same calculation; the chart does it with a compass.
::::

::::{frame} The Rim Scale Counts the Turn in Wavelengths
:class: big-figure

:::{present}
<img src="../../viz/img/L11-wtg.svg"
     alt="Smith chart with a scale around the rim that reads 0 at the left edge, 0.125 wavelength at the top, 0.25 at the right edge, and 0.375 at the bottom, counting clockwise. A ray from the center through the load, at the angle theta Gamma above the real axis, meets the rim at 0.192 wavelength"
     style="max-width: 470px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The outer rim scale, **wavelengths toward generator** (WTG), starts at $0$ at the short and counts clockwise to $0.5\lambda$ in one turn.
:::
:::{step} One wavelength of travel is $720^\circ$ of phase, so a point at the angle $\class{q2}{\theta_\Gamma}$ has the reading
$$\class{q1}{\text{WTG}} = \frac{180^\circ - \class{q2}{\theta_\Gamma}}{720^\circ}\ \lambda$$
:::
:::{step} We draw a ray from the center through the load, at $\class{q2}{41.7^\circ}$, and read the scale where the ray meets the rim.
$$\frac{180^\circ - \class{q2}{41.7^\circ}}{720^\circ}\ \lambda = \class{q1}{0.192\lambda}$$
:::
:::{step} To move a distance $d$ toward the source, we add $d$ to the reading and draw a second ray there.
:::
:::{takeaway}
The input impedance is where the second ray crosses the VSWR circle.
:::

The printed chart carries two scales around its rim so that nobody has to
convert angles by hand. The outer one, **wavelengths toward generator**, starts
at zero at the short circuit on the left edge and counts clockwise to
$0.5\lambda$ in one full turn. Because $720^\circ$ of $\Gamma$ phase is one
wavelength of travel, a point at angle $\theta_\Gamma$ reads
$(180^\circ - \theta_\Gamma)/720^\circ$ wavelengths on that scale. The load of
Lesson 10 has $\theta_\Gamma = 41.7^\circ$, so its ray meets the rim at
$0.192\lambda$. To move a distance $d$ toward the source, we draw a ray from
the center through the load, read its WTG value, add $d$, and draw a second ray
at the new value. The input impedance is where that ray crosses the VSWR
circle. The inner scale, wavelengths toward load, counts counterclockwise from
the same zero, and we use it to move from a point on the line back toward the
load.
::::

::::{frame} Worked Example: Input Impedance
:class: big-figure

:::{present}
<img src="../../viz/img/L11-zin.svg"
     alt="Smith chart with the load z L = 1.5 + j1.2 on its dashed VSWR circle. A ray through the load reads 0.192 wavelength on the rim. An arc of 0.1 wavelength runs clockwise along the circle to the input point z in, in the lower half, where a second ray reads 0.292 wavelength"
     style="max-width: 470px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The load $Z_L = 75 + j60\ \Omega$ of Lesson 10, on a $50\ \Omega$ line, plots at $z_L$, and its ray reads $0.192\lambda$.
$$z_L = 1.5 + j1.2, \qquad \Gamma_L = 0.469\angle 41.7^\circ$$
:::
:::{step} The line is $\class{q1}{0.1\lambda}$ long, so we add that to the reading and draw the second ray.
$$0.192\lambda + \class{q1}{0.1\lambda} = 0.292\lambda$$
:::
:::{step} The turn is $2\beta d = 72^\circ$ clockwise along the VSWR circle.
$$\Gamma = 0.469\angle -30.3^\circ$$
:::
:::{step} We read the grid where the second ray crosses the circle, and multiply by $Z_0$.
:class: result
$$\class{q2}{z_{in} = 1.90 - j1.15}, \qquad Z_{in} = 95.2 - j57.6\ \Omega$$
:::
:::{takeaway}
$0.1\lambda$ of line turned an inductive load into a capacitive input. Lesson 7's formula gives the same value.
:::

The load $Z_L = 75 + j60\ \Omega$ from Lesson 10 sits at the end of $0.1\lambda$
of $50\ \Omega$ line. On the chart, $z_L = 1.5 + j1.2$ has
$\Gamma_L = 0.469\angle 41.7^\circ$, which reads $0.192\lambda$ on the WTG
scale. Moving $0.1\lambda$ toward the generator puts the ray at $0.292\lambda$,
a turn of $2\beta d = 72^\circ$ clockwise, to
$\Gamma = 0.469\angle -30.3^\circ$. The grid at that point reads
$z_{in} = 1.90 - j1.15$, so $Z_{in} = 95.2 - j57.6\ \Omega$. The formula we
derived from the rotation, with $\tan\beta d = \tan 36^\circ = 0.727$, gives
the same value. A short piece of line turned an inductive load into a
capacitive input.
::::

::::{frame} A Quarter Wavelength Inverts the Impedance
:class: compare

:::{step} A quarter wavelength is half a turn, so $\Gamma_L$ goes to $-\Gamma_L$ and the mapping flips. This is the quarter-wave line of Lesson 7.
<img src="../../viz/img/L11-quarter.svg"
     alt="Smith chart with an arc of half a turn, clockwise along the VSWR circle from the load z L to the point opposite it through the center, labeled 1 over z L">

$$z\left(\tfrac{\lambda}{4}\right) = \frac{1 - \Gamma_L}{1 + \Gamma_L} = \class{q2}{\frac{1}{z_L}}$$
:::
:::{step} Half a wavelength is a full turn, so $\Gamma$ returns to $\Gamma_L$. This is the half-wave line of Lesson 7.
<img src="../../viz/img/L11-half.svg"
     alt="Smith chart with an arc of one full turn, clockwise along the VSWR circle from the load z L all the way around and back to it">

$$z\left(\tfrac{\lambda}{2}\right) = \frac{1 + \Gamma_L}{1 - \Gamma_L} = z_L$$
:::

A quarter wavelength is half a turn, so it carries $\Gamma_L$ to the point
diametrically opposite, $-\Gamma_L$. Substituting $-\Gamma_L$ into the mapping
flips the fraction, so the normalized input impedance is the reciprocal of the
normalized load. Undoing the normalization gives
$Z_{in} = Z_0^2/Z_L$, the quarter-wave line of Lesson 7. The left
figure shows it: half a turn from
$z_L = 1.5 + j1.2$ lands on $1/z_L = 0.407 - j0.325$. Half a wavelength is a
full turn, as the right figure shows, so $\Gamma$ returns to $\Gamma_L$ and the
input impedance equals the load impedance. That is the half-wave line of
Lesson 7.
::::

::::{frame} Admittance Is the Point Opposite
:class: big-figure

:::{present}
<img src="../../viz/img/L11-admittance.svg"
     alt="Smith chart with the load impedance z L at Gamma L in the upper half and the load admittance y L at minus Gamma L, the point opposite through the center, in the lower half. A dotted line through the center joins them, and both lie on the dashed VSWR circle"
     style="max-width: 470px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Shunt elements add as admittances, so we need the **normalized admittance** $y$, with conductance $g$ and susceptance $b$.
$$y = \frac{Y}{Y_0} = \frac{1}{z} = g + jb$$
:::
:::{step} We write $1/z$ in terms of $\Gamma$. It is the mapping of Lesson 10 with $\class{q2}{-\Gamma}$ in place of $\class{q1}{\Gamma}$.
$$y = \frac{1 - \class{q1}{\Gamma}}{1 + \class{q1}{\Gamma}} = \frac{1 + \left(\class{q2}{-\Gamma}\right)}{1 - \left(\class{q2}{-\Gamma}\right)}$$
:::
:::{step} We reflect the load through the center and read the same grid there, now as $g$ and $b$.
:class: result
$$\class{q1}{z_L = 1.5 + j1.2} \quad\Longrightarrow\quad \class{q2}{y_L = 0.407 - j0.325}$$
:::
:::{takeaway}
On the grid read as admittance, the upper half holds capacitive susceptance and the lower half inductive.
:::

Shunt elements add as admittances, so Lessons 12 and 13 need $y$ as often as
$z$. The **normalized admittance** $y = Y/Y_0 = 1/z$ has conductance $g$ and
susceptance $b$. Writing $1/z$ in terms of $\Gamma$ gives the same mapping as
before with $-\Gamma$ in place of $\Gamma$. So we find $y$ by reflecting the
point through the center and reading the same grid, now labeled as $g$ and
$b$; that is the quarter-wave half turn of the previous frame. On the grid used
for admittance, the upper half holds capacitive susceptance and the lower half
inductive. Some charts print a second, mirrored grid for admittance, as the
<a href="../../handouts/SmithChart_ZY_color.pdf" target="_blank" rel="noopener">impedance and admittance chart</a>
in the handouts does; this course uses one grid and the reflection.
::::

::::{frame} Where a Shorted Stub and an Open Stub Start
:class: compare

:::{step} Read as impedance, the short is $z = 0$ at the left edge, and the open is $z = \infty$ at the right edge.
<img src="../../viz/img/L11-ends-z.svg"
     alt="Smith chart read as impedance. The short, z = 0, is at the left end of the real axis and the open, z infinite, is at the right end. An arrow leaves each one clockwise along the rim">
:::
:::{step} Read as admittance, the two trade places: the open is $y = 0$ at the left edge, and the short is $y = \infty$ at the right edge.
<img src="../../viz/img/L11-ends-y.svg"
     alt="Smith chart read as admittance. The open, y = 0, is at the left end of the real axis and the short, y infinite, is at the right end. An arrow leaves each one clockwise along the rim">
:::
:::{takeaway}
A stub stays on the rim. A shorted stub starts at the short, an open stub starts at the open, and a longer stub turns clockwise.
:::

Lesson 10 put the short circuit, $z = 0$, at the left edge of the chart, where
$\Gamma = -1$, and the open circuit, $z \to \infty$, at the right edge, where
$\Gamma = +1$. When we read the chart as admittance, every point moves to
$-\Gamma$, so the two trade places. A short circuit has $y = \infty$ and sits
at the right edge, where the WTG scale reads $0.25\lambda$. An open circuit has
$y = 0$ and sits at the left edge, where the WTG scale reads $0$.

These two points are where a stub starts on the chart. A **stub** is a length
of line that ends in a short or an open, as in Lesson 9. Its load has
$\vert\Gamma\vert = 1$, and the magnitude does not change along a lossless
line, so a stub never leaves the rim. A shorted stub starts at the short and an
open stub starts at the open, and a stub of length $\ell_s$ turns clockwise
from its starting point by $\ell_s$ on the WTG scale. Which edge that starting
point is depends on how we read the chart:

| Stub | Read as impedance | Read as admittance |
| :-- | :-- | :-- |
| Shorted | starts at the left edge, $z = 0$ | starts at the right edge, $y = \infty$, WTG $0.25\lambda$ |
| Open | starts at the right edge, $z = \infty$ | starts at the left edge, $y = 0$, WTG $0$ |

A stub connects across the line, so we read it as admittance. The chart agrees
with Lesson 9. A shorted stub has $y = -j\cot\beta\ell_s$, which is a large
negative susceptance when the stub is short: the point leaves the right edge
clockwise, into the lower half, where the susceptance is negative. An open
stub has $y = j\tan\beta\ell_s$, a small positive susceptance when the stub is
short: the point leaves the left edge clockwise, into the upper half. Lesson
9's shorted stub of $0.166\lambda$ starts at $0.25\lambda$ and ends at
$0.25\lambda + 0.166\lambda = 0.416\lambda$ on the WTG scale, where the rim
reads $b = -0.585$, the susceptance that design needed. Lesson 13 designs
stubs this way.
::::

::::{frame} The Voltage Maximum and Minimum Are on the Real Axis
:class: big-figure

:::{present}
<img src="../../viz/img/L11-extremes.svg"
     alt="Smith chart with the load z L on its dashed VSWR circle, at 0.192 wavelength on the rim scale. An arc runs clockwise from the load to the voltage maximum, where the circle crosses the right half of the real axis at r = 2.77, and continues half a turn to the voltage minimum on the left half of the real axis, at r = 0.362"
     style="max-width: 470px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 6 gave $\vert V\vert = \vert V_0^+\vert \vert 1 + \Gamma(d)\vert$, which is largest where $\Gamma(d)$ is real and positive: the right crossing.
$$\Gamma(d) = +\vert\Gamma\vert, \qquad z = \class{q1}{\text{VSWR}}$$
:::
:::{step} It is smallest where $\Gamma(d)$ is real and negative: the left crossing, a quarter wavelength away.
$$\Gamma(d) = -\vert\Gamma\vert, \qquad z = \frac{1 - \vert\Gamma\vert}{1 + \vert\Gamma\vert} = \class{q2}{\frac{1}{\text{VSWR}}}$$
:::
:::{step} The right crossing reads $0.25\lambda$ on the WTG scale, so the load at $0.192\lambda$ reaches the maximum first.
$$d_{\max} = 0.25\lambda - 0.192\lambda = \class{q1}{0.058\lambda}$$
:::
:::{step} The first minimum is $0.25\lambda$ farther, at $d_{\min} = \class{q2}{0.308\lambda}$, where $z = 0.362$, or $18.1\ \Omega$.
:::
:::{takeaway}
A load in the upper half of the chart reaches a maximum first. A load in the lower half reaches a minimum first.
:::

Lesson 6 wrote the voltage magnitude as
$\vert V\vert = \vert V_0^+\vert \vert 1 + \Gamma(d)\vert$. It is largest when
$\Gamma(d)$ points along the positive real axis, so the two terms add, and
smallest when $\Gamma(d)$ points the other way. On the chart, those are the
two crossings of the VSWR circle with the real axis, a quarter wavelength
apart. Lesson 10 showed that the right crossing, $\Gamma = \vert\Gamma\vert$,
reads $r = \text{VSWR}$. At the left crossing $\Gamma = -\vert\Gamma\vert$, and
the mapping gives $z = (1 - \vert\Gamma\vert)/(1 + \vert\Gamma\vert)$, the
reciprocal, so the minimum reads $r = 1/\text{VSWR}$. For the load of Lesson
10 the two crossings read $r = 2.77$ and $r = 0.362$.

To find the distances, we use the WTG scale, where the right axis reads
$0.25\lambda$ and the left axis reads $0$, which is also $0.5\lambda$. We turn
clockwise from the load and take whichever crossing we reach first. A load in
the upper half of the chart, such as ours, reaches the maximum first:
$d_{\max} = 0.25\lambda - 0.192\lambda = 0.058\lambda$, the clockwise turn of
$41.7^\circ$. The first minimum is $0.25\lambda$ farther, where the impedance
is $0.362$, or $18.1\ \Omega$. A load in the lower half reads more than
$0.25\lambda$ on the WTG scale, so it reaches the minimum first, at
$d_{\min} = 0.5\lambda$ minus its reading, and its first maximum is
$0.25\lambda$ beyond that. Whenever a sum of scale readings passes
$0.5\lambda$, we subtract $0.5\lambda$, because the scale starts over there.
::::

::::{frame} Rotating on the Explorer
:class: viz-frame

:::{present}
<iframe src="../../viz/smith-chart.html?R=75&X=60&d=0.1&adm=1"
        width="100%" height="458"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Smith chart explorer: move a load along the line and read the input impedance and admittance"
        data-autosize>
</iframe>
:::

The explorer opens on today's example, with the load moved $0.1\lambda$ toward
the generator. The arc along the VSWR circle is the rotation, and the readout
gives $z_{in} = 1.90 - j1.15$. The point opposite the input point is the input
admittance $y_{in}$, so it moves as we drag $d$. Drag $d$ to $0.25\lambda$: the
input point reaches $-\Gamma_L$ and $z_{in}$ reads $0.407 - j0.325$, the load
admittance $y_L$, while the admittance point has moved onto the load and
$y_{in}$ reads $1.50 + j1.20$. Drag $d$ to $0.5\lambda$ and the input returns
to the load. Change the load and confirm that a matched load,
$R_L = 50\ \Omega$ and $X_L = 0$, never moves.
::::

::::{frame} Example Problem: An Unknown Load
:::{present}
A measurement on a $50\ \Omega$ line finds $\text{VSWR} = 3$. The first voltage minimum is $0.1\lambda$ from the load.

- Find $Z_L$ on the paper chart.
:::

:::{admonition} Example problem — solution
:class: tip
The VSWR circle crosses the right half of the real axis at $r = \text{VSWR}$,
so we set the compass from the center to $r = 3$ and draw the circle. Its
radius is the magnitude of the reflection coefficient:

$$\vert\Gamma\vert = \frac{\text{VSWR} - 1}{\text{VSWR} + 1} = \frac{3 - 1}{3 + 1} = 0.5$$

A voltage minimum is the left crossing of the circle with the real axis, where

$$z = \frac{1}{\text{VSWR}} = 0.333$$

On the wavelengths toward generator (WTG) scale that point reads $0$, which is
also $0.5\lambda$.

<img src="../../viz/img/L11-unknown-load.svg"
     alt="Smith chart with the dashed VSWR circle through r = 3. An arc runs counterclockwise from the voltage minimum, on the left half of the real axis, through 0.1 wavelength to the load in the lower half, and a ray through the load reads 0.4 wavelength on the rim scale"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

The load is $0.1\lambda$ from the minimum, in the direction of the load, so we
turn counterclockwise. On the WTG scale the load reads

$$0.5\lambda - 0.1\lambda = 0.4\lambda$$

and the wavelengths toward load scale reads $0.1\lambda$ at the same ray. The
turn is

$$2\beta d = 2\left(360^\circ\right)\left(0.1\right) = 72^\circ$$

from $180^\circ$ to $-108^\circ$, so $\Gamma_L = 0.5\angle -108^\circ$.

Where the ray at $0.4\lambda$ crosses the VSWR circle, the grid reads
$z_L \approx 0.48 - j0.61$. The load is in the lower half of the chart, which
agrees with this lesson's rule that a load whose first extremum is a minimum is
capacitive. We multiply by $Z_0$ to undo the normalization:

$$Z_L = 50\left(0.48 - j0.61\right) = 24 - j30.5\ \Omega$$

We check the reading against the mapping from Lesson 10:

$$\begin{aligned} z_L &= \frac{1 + \Gamma_L}{1 - \Gamma_L} \\ &= \frac{1 + \left(-0.155 - j0.476\right)}{1 - \left(-0.155 - j0.476\right)} \\ &= \frac{0.845 - j0.476}{1.155 + j0.476} \\ &= 0.481 - j0.610 \end{aligned}$$

so $Z_L = 24.1 - j30.5\ \Omega$, which agrees with the chart.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| $\Gamma(d)$ | Reflection coefficient $d$ from the load | $\Gamma_L e^{-j2\beta d}$ |
| Toward generator | Clockwise on the VSWR circle | one turn per $\lambda/2$ |
| $z_{in}$ | Input impedance, normalized | $\frac{z_L + j\tan\beta d}{1 + jz_L\tan\beta d}$ |
| WTG scale | Outer rim, zero at the short | $\frac{180^\circ - \theta_\Gamma}{720^\circ}\lambda$ |
| Quarter wave | Half a turn | $z_{in} = 1/z_L$ |
| $y = g + jb$ | Normalized admittance | at $-\Gamma$ on the same grid |
| Short and open | Ends of the real axis | read as $z$: short left, open right; read as $y$: open left, short right |
| Stub | Stays on the rim, turns clockwise | starts at the short if shorted, at the open if open |
| $\vert V\vert$ extremes | Real-axis crossings | max at $r = \text{VSWR}$, min at $1/\text{VSWR}$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L11_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L11_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 12**: a length of line plus one series or shunt element moves any load to the center.
- **Lesson 13**: the element becomes a shorted or open stub.
:::

We can now move a load anywhere around its VSWR circle. That circle passes
through the $r = 1$ circle twice, and on the $r = 1$ circle only a reactance
separates the input from a match. Lesson 12 uses that fact to design matching
networks with one capacitor or inductor, in series or in shunt, and shows how
each element moves the point on the chart.

Before Lesson 12, finish the Smith chart walkthrough on the
[materials page](../../materials.md), and bring a printed blank Smith chart to
class.
::::
