---
frame_view: true
---

# L10 - Smith Charts I

::::{frame}
:class: title-frame

<div class="course-mark">ECE 343 · Spring 2027</div>

<h1 class="frame-title">Smith Charts I</h1>

<div class="title-rule"></div>

Today we map every passive impedance onto one chart of the reflection coefficient.

Lesson 10 · Module 1: Foundations · Maj Ellis · Dr. Neil Rogers
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 4">
  <li>I can identify the various quantities represented on the Smith Chart.</li>
</ol>

:::{depth}
Lessons 6 through 9 worked transmission line problems with algebra: the
reflection coefficient from the load, the input impedance from the length, and
the matching network from both. The algebra is complex arithmetic, and it hides
what is happening. The **Smith chart**, published by Phillip H. Smith in 1939,
plots the reflection coefficient and labels every point with the impedance that
produces it. On the chart, moving along a line becomes a rotation, and matching
becomes a path to the center. Network analyzers still display their
measurements on it, including the one in the Lesson 15 lab. Today we derive
what the chart plots and learn to read it.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 6: the reflection coefficient**

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0} = \vert\Gamma\vert e^{j\theta_\Gamma}, \qquad \vert\Gamma\vert \le 1$$

$$\text{VSWR} = \frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert}$$
:::

Lesson 6 derived the reflection coefficient from the boundary condition at the
load. It is a complex number with a magnitude that says how much of the wave
returns and a phase that says how the reflected wave is shifted. For any
passive load its magnitude is at most one, so every passive load has a
reflection coefficient somewhere inside the unit circle of the complex plane.
That circle is the Smith chart.
::::

::::{frame} Normalized Impedance
:::{present}
$$z = \frac{Z}{Z_0} = r + jx$$

$$\begin{aligned} \Gamma &= \frac{Z_L - Z_0}{Z_L + Z_0} = \frac{Z_L/Z_0 - 1}{Z_L/Z_0 + 1} = \frac{z_L - 1}{z_L + 1} \\ \Gamma\left(z_L + 1\right) &= z_L - 1 \\ z_L &= \frac{1 + \Gamma}{1 - \Gamma} \end{aligned}$$
:::

We first remove $Z_0$ from the problem. Dividing an impedance by $Z_0$ gives the
**normalized impedance** $z$, with normalized resistance $r$ and normalized
reactance $x$; a lowercase letter marks a normalized quantity. Dividing the
numerator and denominator of $\Gamma$ by $Z_0$ writes it in terms of $z_L$
alone, so one chart serves a 50 Ω line, a 75 Ω line, and any other. Solving the
same equation for $z_L$ gives the inverse: multiply both sides by $z_L + 1$,
collect the $z_L$ terms, and divide. Each value of $z$ gives exactly one
$\Gamma$, and each $\Gamma$ gives exactly one $z$.
::::

::::{frame} The Chart Is the Γ Plane
:::{present}
<img src="../../viz/img/L10-mapping.svg"
     alt="Left: the right half of the z plane, with vertical lines of constant resistance r = 0.5, 1, and 2, horizontal lines of constant reactance x = +1 and -1, and the point z = 1.5 + j1.2. Right: the same lines mapped into the unit circle of the reflection coefficient plane, where the resistance lines become circles and the reactance lines become arcs"
     style="max-width: 680px; width: 100%; display: block; margin: 0 auto;">
:::

The Smith chart is a plot of $\Gamma$ in the complex plane. Its horizontal axis
is the real part of $\Gamma$ and its vertical axis is the imaginary part, and
the outer circle is $\vert\Gamma\vert = 1$. A passive load has $r \ge 0$, which
is the right half of the $z$ plane, and the mapping
$\Gamma = (z - 1)/(z + 1)$ squeezes that entire infinite half plane into the
unit circle. What makes the chart useful is the grid drawn on top of it. Each
vertical line of constant resistance in the $z$ plane maps to a circle, and each
horizontal line of constant reactance maps to an arc. The next three frames
derive those circles.
::::

::::{frame} Resistance and Reactance in Terms of Γ
:::{present}
With $\Gamma = \Gamma_r + j\Gamma_i$:

$$\begin{aligned} z &= \frac{1 + \Gamma_r + j\Gamma_i}{1 - \Gamma_r - j\Gamma_i} = \frac{\left(1 + \Gamma_r + j\Gamma_i\right)\left(1 - \Gamma_r + j\Gamma_i\right)}{\left(1 - \Gamma_r\right)^2 + \Gamma_i^2} \\ r &= \frac{1 - \Gamma_r^2 - \Gamma_i^2}{\left(1 - \Gamma_r\right)^2 + \Gamma_i^2}, \qquad x = \frac{2\Gamma_i}{\left(1 - \Gamma_r\right)^2 + \Gamma_i^2} \end{aligned}$$
:::

To find the curves, we need $r$ and $x$ as functions of the two coordinates of
the chart. We write $\Gamma$ in rectangular form and substitute it into
$z = (1 + \Gamma)/(1 - \Gamma)$. To separate the real and imaginary parts, we
multiply the numerator and denominator by the complex conjugate of the
denominator, which makes the denominator real. Multiplying out the numerator,
the real terms are $1 - \Gamma_r^2 - \Gamma_i^2$, and the imaginary terms are
$j\Gamma_i\left(1 - \Gamma_r\right) + j\Gamma_i\left(1 + \Gamma_r\right) = j2\Gamma_i$.
Each part divided by the real denominator gives $r$ and $x$.
::::

::::{frame} Circles of Constant Resistance
:::{present}
$$\begin{aligned} r\left[\left(1 - \Gamma_r\right)^2 + \Gamma_i^2\right] &= 1 - \Gamma_r^2 - \Gamma_i^2 \\ \left(1 + r\right)\Gamma_r^2 - 2r\Gamma_r + \left(1 + r\right)\Gamma_i^2 &= 1 - r \\ \Gamma_r^2 - \frac{2r}{1 + r}\Gamma_r + \Gamma_i^2 &= \frac{1 - r}{1 + r} \\ \left(\Gamma_r - \frac{r}{1 + r}\right)^2 + \Gamma_i^2 &= \left(\frac{1}{1 + r}\right)^2 \end{aligned}$$
:::

We hold $r$ fixed and ask which points of the chart have that resistance. We
multiply the expression for $r$ by its denominator, expand
$\left(1 - \Gamma_r\right)^2 = 1 - 2\Gamma_r + \Gamma_r^2$, and collect the
terms in $\Gamma_r^2$, $\Gamma_r$, and $\Gamma_i^2$ on the left. Dividing by
$1 + r$ leaves an equation with no coefficient on the squared terms. Completing
the square in $\Gamma_r$ adds $r^2/(1 + r)^2$ to both sides, and the right side
becomes
$\left[(1 - r)(1 + r) + r^2\right]/(1 + r)^2 = 1/(1 + r)^2$. The result is the
equation of a circle with center $\left(r/(1 + r), 0\right)$ and radius
$1/(1 + r)$. Every one of these circles touches the point $\Gamma = 1$ on the
right edge. The $r = 0$ circle is the outer circle, and the $r = 1$ circle
passes through the center.
::::

::::{frame} Circles of Constant Reactance
:::{present}
$$\begin{aligned} x\left[\left(1 - \Gamma_r\right)^2 + \Gamma_i^2\right] &= 2\Gamma_i \\ \left(\Gamma_r - 1\right)^2 + \Gamma_i^2 - \frac{2}{x}\Gamma_i &= 0 \\ \left(\Gamma_r - 1\right)^2 + \left(\Gamma_i - \frac{1}{x}\right)^2 &= \left(\frac{1}{x}\right)^2 \end{aligned}$$
:::

The reactance follows the same steps. We multiply the expression for $x$ by its
denominator, divide by $x$, and move the $\Gamma_i$ term to the left, noting
that $\left(1 - \Gamma_r\right)^2 = \left(\Gamma_r - 1\right)^2$. Completing the
square in $\Gamma_i$ adds $1/x^2$ to both sides. The result is a circle with
center $\left(1, 1/x\right)$ and radius $1/\vert x\vert$. Only the part inside
the unit circle belongs to a passive load, so on the chart each one appears as
an arc that starts at $\Gamma = 1$. Positive $x$ puts the center above the real
axis and the arc in the upper half of the chart; negative $x$ puts it below.
The $x = 0$ case is the real axis itself.
::::

::::{frame} Landmarks on the Chart
:::{present}
<img src="../../viz/img/L10-landmarks.svg"
     alt="Smith chart with the short circuit at the left edge, the open circuit at the right edge, the matched load at the center, the load z = 1.5 + j1.2 in the upper half with its dashed circle of constant reflection coefficient magnitude, and the point where that circle crosses the right half of the real axis at r = 2.77"
     style="max-width: 380px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
- Center: matched. Left: short. Right: open.
- Upper half inductive, lower capacitive.
- Outer circle: pure reactance, $\vert\Gamma\vert = 1$.
:::

A few points locate everything else. The center is $\Gamma = 0$, which is
$z = 1$, a matched load. The left edge is $\Gamma = -1$, which the inverse
mapping turns into $z = 0$, a short circuit; the right edge is $\Gamma = +1$,
$z \to \infty$, an open circuit. The real axis between them holds every pure
resistance, from 0 on the left through 1 at the center to infinity on the
right, labeled with its $r$ value. The upper half has $x > 0$, so it holds
inductive loads, and the lower half holds capacitive ones. The outer circle is
$r = 0$, a pure reactance, which reflects everything, as Lesson 6 found.
::::

::::{frame} Worked Example: Plotting a Load
:::{present}
$Z_L = 75 + j60\ \Omega$ on a $50\ \Omega$ line:

$$\begin{aligned} z_L &= \frac{75 + j60}{50} = 1.5 + j1.2 \\ \Gamma &= \frac{0.5 + j1.2}{2.5 + j1.2} = 0.350 + j0.312 = 0.469\angle 41.7^\circ \end{aligned}$$
:::

:::{admonition} Worked example — locating a load on the chart
:class: tip
A load $Z_L = 75 + j60\ \Omega$ terminates a $50\ \Omega$ line. Normalizing gives
$z_L = 1.5 + j1.2$, so on the chart the load sits where the $r = 1.5$ circle,
between the labeled 1 and 2 circles, crosses the $x = 1.2$ arc, in the upper
half because the load is inductive. The reflection coefficient follows from the
mapping:

$$\Gamma = \frac{z_L - 1}{z_L + 1} = \frac{\left(0.5 + j1.2\right)\left(2.5 - j1.2\right)}{2.5^2 + 1.2^2} = \frac{2.69 + j2.40}{7.69} = 0.350 + j0.312$$

In polar form, $\vert\Gamma\vert = 0.469$ and $\theta_\Gamma = 41.7^\circ$. On the
chart, $\vert\Gamma\vert$ is the distance from the center to the point, as a
fraction of the outer radius, and $\theta_\Gamma$ is its angle measured
counterclockwise from the right half of the real axis. The printed chart carries
a degree scale on its rim for exactly this reading.
:::
::::

::::{frame} Reading the VSWR
:::{present}
On the circle $\vert\Gamma\vert$ = constant, the crossing of the right real axis has $\Gamma = \vert\Gamma\vert$:

$$z = \frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert} = \text{VSWR}$$

- $z_L = 1.5 + j1.2$: the circle crosses at $r = 2.77$.
:::

Every point on a circle centered on the chart has the same $\vert\Gamma\vert$,
so it has the same VSWR. That circle is the **constant-$\vert\Gamma\vert$
circle**, often called the VSWR circle, and the landmarks figure draws it
dashed. Where it crosses the right half of the real axis, $\Gamma$ is real and
positive, equal to $\vert\Gamma\vert$. Substituting that into the inverse
mapping gives exactly the formula for VSWR. So the VSWR can be read directly:
it is the resistance value where the load's circle crosses the right half of
the real axis. For our load the circle crosses at $r = 2.77$, so the VSWR is
2.77, which matches $(1 + 0.469)/(1 - 0.469)$. At the other crossing, on the
left half of the real axis, $\Gamma = -\vert\Gamma\vert$, and the same mapping
gives $z = (1 - \vert\Gamma\vert)/(1 + \vert\Gamma\vert) = 1/\text{VSWR}$. For
our load that crossing reads $r = 0.36$.
::::

::::{frame} Reading the Paper Chart
:::{present}
<img src="../../viz/img/L10-paper-chart.svg"
     alt="A Smith chart drawn with the scales of the printed chart. Resistance values are printed along the real axis and reactance values where each arc meets the rim. Three scales ring the chart: the angle of the reflection coefficient in degrees innermost, wavelengths toward load in the middle, and wavelengths toward generator outermost. A ray from the center through the load z = 1.5 + j1.2 reaches the angle scale at 41.7 degrees. A ruler under the chart converts distance from the center into the magnitude of the reflection coefficient and the VSWR"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::

The <a href="../../handouts/SmithChart_blank.pdf" target="_blank" rel="noopener">printed chart</a> carries the same grid
with more circles and several scales, and the figure shows where each one is.
The chart prints the value of each resistance circle where the circle crosses
the real axis, and the value of each reactance arc where the arc meets the
rim, positive in the upper half and negative in the lower half. To plot
$z_L = 1.5 + j1.2$, we find the 1.5 circle on the axis and follow it up to the
1.2 arc.

Three scales ring the chart. The innermost is the **angle of the reflection
coefficient** in degrees, from $0^\circ$ at the right edge to $\pm 180^\circ$ at
the left. We read $\theta_\Gamma$ by drawing a ray from the center through the
point and out to that scale; our load reads $41.7^\circ$. The two outer scales
count **wavelengths toward the generator** and **wavelengths toward the load**
from the left edge, and Lesson 11 uses them to move along the line.

The magnitude $\vert\Gamma\vert$ is the distance from the center to the point
divided by the radius of the rim. We can measure both with a ruler and divide,
or use the **radially scaled parameters**, the ruler under the chart: we set a
compass to the distance from the center to the point, move it to that ruler
with one leg on the mark labeled center, and read $\vert\Gamma\vert$ on the
reflection coefficient scale and the VSWR on the standing wave ratio scale. For
our load they read 0.47 and 2.77.
::::

::::{frame} The Smith Chart Explorer
:class: viz-frame

:::{present}
<iframe src="../../viz/smith-chart.html?R=75&X=60"
        width="100%" height="458"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Smith chart explorer: set a load resistance and reactance and read its reflection coefficient and VSWR"
        data-autosize>
</iframe>
:::

The explorer plots a load on a $50\ \Omega$ line. Set the resistance and
reactance with the sliders, leave $d$ at zero for now, and watch the load move
on the chart while the readouts give $z_L$, $\Gamma$, and the VSWR. Hold $R_L$
fixed and sweep $X_L$: the point slides along one constant-resistance circle.
Hold $X_L$ fixed and sweep $R_L$: it slides along a constant-reactance arc. Set
$X_L = 0$ and sweep $R_L$ from 0 to 250 Ω to trace the real axis from the short
toward the open, and confirm that $R_L = 50\ \Omega$ lands on the center. Lesson
11 uses the $d$ slider, the $y_{in}$ readout, and the Admittance switch.
::::

::::{frame} Board Problem: A Load on a 75 Ω Line
:::{present}
A load $Z_L = 45 - j90\ \Omega$ terminates a $75\ \Omega$ line. On the paper chart:

- Plot the load.
- Read $\vert\Gamma\vert$ and $\theta_\Gamma$.
- Read the VSWR.
- Read the resistance at the left real-axis crossing.
:::

:::{admonition} Board problem — solution
:class: tip
The line is $75\ \Omega$, so we normalize by 75, not 50:

$$z_L = \frac{45 - j90}{75} = 0.6 - j1.2$$

To plot the load, we find the $r = 0.6$ circle where it crosses the real axis
and follow it down, because the reactance is negative, to the $x = -1.2$ arc.
The load is in the lower half of the chart, where every capacitive load is.

A ray from the center through the load reaches the innermost rim scale, the
angle of the reflection coefficient, at about $-72^\circ$. For the magnitude,
we set a compass from the center to the load and move it to the ruler under
the chart. The reflection coefficient scale reads about 0.63, and the standing
wave ratio scale reads about 4.4.

We then draw the circle through the load, centered on the chart. It crosses
the right half of the real axis at $r \approx 4.4$, which is the VSWR again,
and the left half at $r \approx 0.23$, which is $1/\text{VSWR}$.

We check the readings against the mapping from this lesson:

$$\begin{aligned} \Gamma &= \frac{z_L - 1}{z_L + 1} \\ &= \frac{\left(-0.4 - j1.2\right)\left(1.6 + j1.2\right)}{1.6^2 + 1.2^2} \\ &= \frac{0.80 - j2.40}{4.00} \\ &= 0.200 - j0.600 \end{aligned}$$

Its magnitude and angle are

$$\begin{aligned} \vert\Gamma\vert &= \sqrt{0.200^2 + 0.600^2} = 0.632 \\ \theta_\Gamma &= \tan^{-1}\frac{-0.600}{0.200} = -71.6^\circ \end{aligned}$$

and the VSWR and the left crossing follow from the magnitude:

$$\begin{aligned} \text{VSWR} &= \frac{1 + 0.632}{1 - 0.632} = 4.44 \\ \frac{1}{\text{VSWR}} &= 0.225 \end{aligned}$$

The chart readings agree with the computed values to two figures, which is the
precision we can expect from a paper chart.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| $z = r + jx$ | Impedance normalized to $Z_0$ | $z = Z/Z_0$ |
| Mapping | $\Gamma$ from $z$, and back | $\Gamma = \frac{z - 1}{z + 1}$, $z = \frac{1 + \Gamma}{1 - \Gamma}$ |
| Smith chart | The $\Gamma$ plane with the $z$ grid drawn on it | passive loads inside $\vert\Gamma\vert = 1$ |
| Constant-$r$ circle | Center $\left(\frac{r}{1 + r}, 0\right)$ | radius $\frac{1}{1 + r}$ |
| Constant-$x$ arc | Center $\left(1, \frac{1}{x}\right)$ | radius $\frac{1}{\vert x\vert}$ |
| Landmarks | Short, match, open | left edge, center, right edge |
| VSWR circle | Constant $\vert\Gamma\vert$, centered on the chart | crosses the real axis at $r = \text{VSWR}$ and $r = 1/\text{VSWR}$ |
| Paper chart | $r$ on the real axis, $x$ at the rim | angle of $\Gamma$ on the inner rim scale; $\vert\Gamma\vert$ and VSWR on the ruler below |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L10_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L10_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} Where This Is Going
:::{present}
- **Lesson 11**: moving along the line is a rotation, and a quarter wavelength turns an impedance into an admittance.
- **Lessons 12 and 13**: matching networks drawn as paths to the center.
:::

Today we used the chart only to locate a load and read its reflection
coefficient and VSWR. Its real use comes from what happens when we move along
the line. Lesson 6 showed that the reflection coefficient keeps its magnitude
and changes only its phase with distance from the load, so on the chart the
point moves around its VSWR circle. Lesson 11 turns that into a procedure for
finding the input impedance of any length of line without the algebra of
Lesson 7, and shows how the same chart reads admittances.

Before Lesson 11, work through the first half of the Smith chart walkthrough on
the [materials page](../../materials.md), and bring a printed blank Smith chart
to class.
::::
