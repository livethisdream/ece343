---
frame_view: true
---

# L12 - Smith Charts III

::::{frame}
:class: title-frame

<div class="course-mark">ECE 343 · Spring 2027</div>

<h1 class="frame-title">Smith Charts III</h1>

<div class="title-rule"></div>

Today we match a load with a length of line and one capacitor or inductor.

Lesson 12 · Module 1: Foundations · Maj Ellis · Dr. Neil Rogers
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 5">
  <li>I can use the Smith Chart to solve transmission line problems.</li>
</ol>

:::{depth}
Lessons 8 and 9 matched loads with a quarter-wave transformer and with lumped
elements, using algebra. The Smith chart turns that design into geometry:
the match is the center of the chart, a length of line rotates the load around
its VSWR circle, and a lumped element slides it along a grid circle. Today we
derive how a series element and a shunt element move a point, why the $r = 1$
circle is the one to aim for, and how far to rotate to reach it. Then we design
a match for a real load both ways and find that each way has two answers.
:::
::::

::::{frame} The Goal: Reach the Center
:::{present}
- The match is $z = 1$: the center of the chart.
- Line: rotate on the VSWR circle; $\vert\Gamma\vert$ fixed.
- Reactive element: slide along a grid circle; $\vert\Gamma\vert$ changes.
- Plan: rotate onto a circle through the center, then slide in.
:::

A load is matched when the source sees $Z_0$, which on the chart is the
center. Lesson 11 showed that a lossless line moves the point around a circle
centered on the chart, so line alone can never reach the center from anywhere
else. We need a second move that changes $\vert\Gamma\vert$, and a lossless
capacitor or inductor provides one. The design has two steps: choose a line
length that puts the point on a grid circle passing through the center, then
choose an element that slides it along that circle to the center.
::::

::::{frame} Series Reactance Moves Along Constant r
:::{present}
$$z_{new} = z + jx_s = r + j\left(x + x_s\right)$$

- Series L, $x_s = \omega L/Z_0 > 0$: up the $r$ circle, clockwise.
- Series C, $x_s = -1/\left(\omega C Z_0\right) < 0$: down, counterclockwise.
:::

An element in series with the line adds its impedance to the impedance already
there. A lossless element adds only reactance, so the resistance does not
change and the point stays on its constant-$r$ circle. An inductor adds
positive reactance and moves the point toward the upper half of the chart,
which on a constant-$r$ circle is clockwise. A capacitor adds negative
reactance and moves it counterclockwise toward the lower half. The amount is
read from the reactance arcs where the move starts and ends.
::::

::::{frame} Shunt Susceptance Moves Along Constant g
:::{present}
<img src="../../viz/img/L12-element-moves.svg"
     alt="Two Smith charts with the r = 0.5 circle highlighted. Left, read as impedance: a red arrow up the circle labeled series L and an amber arrow down it labeled series C. Right, the same grid read as admittance with the g = 0.5 circle: a red arrow up labeled shunt C and an amber arrow down labeled shunt L"
     style="max-width: 680px; width: 100%; display: block; margin: 0 auto;">
:::

An element in shunt adds its admittance instead:
$y_{new} = y + jb_s = g + j\left(b + b_s\right)$. Lesson 11 placed admittance
on the same grid at $-\Gamma$, so the same picture applies with $g$ in place of
$r$ and $b$ in place of $x$. A capacitor adds positive susceptance,
$b_s = \omega C Z_0$, and moves $y$ up its constant-$g$ circle; an inductor
adds $b_s = -Z_0/(\omega L)$ and moves it down. The arrows are the same as for
series elements with the labels swapped, because a capacitor's susceptance and
an inductor's reactance are both positive. Mixing the two readings is the most
common Smith chart error, so we always state whether a point is $z$ or $y$.
::::

::::{frame} Why the r = 1 Circle
:::{present}
On the $r = 1$ circle, $\Gamma_r^2 + \Gamma_i^2 = \Gamma_r$, so $\Gamma_r = \vert\Gamma\vert^2$:

$$\begin{aligned} x &= \frac{2\Gamma_i}{\left(1 - \Gamma_r\right)^2 + \Gamma_i^2} = \frac{2\Gamma_i}{1 - 2\Gamma_r + \vert\Gamma\vert^2} = \frac{2\Gamma_i}{1 - \vert\Gamma\vert^2} \\ \Gamma_i &= \pm\sqrt{\Gamma_r - \Gamma_r^2} = \pm\vert\Gamma\vert\sqrt{1 - \vert\Gamma\vert^2} \\ x &= \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}} \end{aligned}$$
:::

The only constant-$r$ circle through the center is $r = 1$, so after the
rotation the input must sit on it, at $z = 1 + jx$; the series element then
adds $-jx$. Lesson 10's circle with $r = 1$ has center $(1/2, 0)$ and radius
$1/2$, and expanding it gives $\Gamma_r^2 + \Gamma_i^2 = \Gamma_r$: on this
circle the real part of $\Gamma$ equals $\vert\Gamma\vert^2$. We substitute
that into Lesson 10's expression for $x$, expand
$\left(1 - \Gamma_r\right)^2 + \Gamma_i^2 = 1 - 2\Gamma_r + \vert\Gamma\vert^2$,
and replace $\Gamma_r$ again. Solving the circle for $\Gamma_i$ finishes the
chain. The VSWR circle crosses $r = 1$ twice, at $\pm x$. The angle $\phi$ of
the upper crossing follows from its real part:
$\cos\phi = \Gamma_r/\vert\Gamma\vert = \vert\Gamma\vert^2/\vert\Gamma\vert = \vert\Gamma\vert$,
so the crossings sit at $\pm\cos^{-1}\vert\Gamma\vert$, which sets how far to
rotate.
::::

::::{frame} The Series-Element Procedure
:::{present}
1. Plot $z_L$ and its VSWR circle.
2. Mark both $r = 1$ crossings: $z = 1 \pm jx$.
3. Choose one by the design constraint.
4. $d$ = WTG of crossing − WTG of load.
5. Add series $\mp jx$; convert $xZ_0$ to C or L.
:::

The procedure follows the two moves, and it has a choice in the middle. The
VSWR circle crosses the $r = 1$ circle twice, and both crossings are valid
designs. We choose between them by the **design constraint**. If the line
between the load and the element must be as short as possible, we take the
crossing we reach first turning toward the generator. If the element must be
an inductor, or a capacitor, we take the crossing whose reactance that element
cancels. When Lesson 13 replaces the element with a stub, the constraint is
often the shortest stub, which can be the other crossing.

Which crossing comes first depends on where the load sits. The upper crossing,
$1 + jx$, reads $(180^\circ - \phi)/720^\circ$ wavelengths on the WTG scale and
the lower crossing, $1 - jx$, reads $(180^\circ + \phi)/720^\circ$, with
$\phi = \cos^{-1}\vert\Gamma\vert$. The line length $d$ is the crossing's WTG
reading minus the load's. When the difference is negative, the turn has passed
the left edge, where the scale starts over, and we add $0.5\lambda$. A load at
$26.6^\circ$ with $\vert\Gamma\vert = 0.447$ reads $0.213\lambda$, and its
crossings read $0.162\lambda$ and $0.338\lambda$. The lower crossing is
$0.338 - 0.213 = 0.125\lambda$ away and the upper one is
$0.162 - 0.213 + 0.5 = 0.449\lambda$ away, so for this load the shortest line
ends at $1 - jx$. The element cancels the reactance at the chosen point, and
its value comes from $\omega L = xZ_0$ for an inductor or
$1/(\omega C) = xZ_0$ for a capacitor.
::::

::::{frame} Worked Example: Series Capacitor
:::{present}
<img src="../../viz/img/L12-series-match.svg"
     alt="Smith chart with the r = 1 circle highlighted. The load 0.678 + j0.358 is on a small dashed VSWR circle; a green clockwise arc carries it to 1 + j0.585 on the r = 1 circle, and an amber path down the r = 1 circle carries it to the center"
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Worked example — 33.9 + j17.9 Ω at 1 GHz
:class: tip
The load $Z_L = 33.9 + j17.9\ \Omega$ terminates a $50\ \Omega$ line, so
$z_L = 0.678 + j0.358$ and $\Gamma_L = 0.281\angle 119.9^\circ$, which reads
$0.0834\lambda$ on the WTG scale. The $r = 1$ circle needs
$x = 2(0.281)/\sqrt{1 - 0.281^2} = 0.585$, and its crossings are at
$\pm\cos^{-1}0.281 = \pm 73.7^\circ$, which read $0.1476\lambda$ and
$0.3524\lambda$ on the WTG scale. We want the shortest line, and turning
clockwise from the load reaches the upper crossing first:
$d = 0.1476\lambda - 0.0834\lambda = 0.0642\lambda$, a turn of $46.2^\circ$.
The input there is $z = 1 + j0.585$. A series capacitor of $-j0.585$, or
$-j29.2\ \Omega$, finishes the match:

$$C = \frac{1}{\omega\left(29.2\right)} = \frac{1}{2\pi\left(10^9\right)\left(29.2\right)} = 5.44\ \text{pF}$$

On a cable with $v_p = 2\times10^{8}\ \text{m/s}$, $\lambda = 20\ \text{cm}$, so
the capacitor goes $12.8\ \text{mm}$ from the load.
:::
::::

::::{frame} The Second Solution
:::{present}
The lower crossing, $z = 1 - j0.585$:

- $d = 0.3524\lambda - 0.0834\lambda = 0.2689\lambda$
- Series inductor: $L = \dfrac{0.585\left(50\right)}{2\pi\left(10^9\right)} = 4.65\ \text{nH}$
:::

The other crossing of $r = 1$ is below the real axis, at $0.3524\lambda$ on the
WTG scale. The difference of the two readings gives a line $0.2689\lambda$
long, which is $2 \times 73.7^\circ$ of rotation past the first solution, and
the input there is $1 - j0.585$. The reactance to cancel is now negative, so
the element is an inductor. The first solution uses less line, which means
less loss and a wider bandwidth, because a shorter line changes its electrical
length less as the frequency moves. When the constraint is the element and not
the line, the second solution is the design: an inductor may be easier to
build than a capacitor, or the element may have to sit farther from the load.
::::

::::{frame} Shunt-Element Matching
:::{present}
Start from $y_L$ at $-\Gamma_L$; rotate to the $g = 1$ circle; cancel $b$.

- $d = 0.0189\lambda$: $y = 1 - j0.585$, shunt C of $+j0.585$: $C = 1.86\ \text{pF}$
- $d = 0.3142\lambda$: $y = 1 + j0.585$, shunt L of $-j0.585$: $L = 13.6\ \text{nH}$
:::

A shunt element adds admittance, so we work with $y$ throughout. The load
admittance is the point opposite the load, $-\Gamma_L$, at
$0.281\angle -60.1^\circ$, which reads $0.3334\lambda$ on the WTG scale. The
rotation is the same clockwise turn, because admittance moves along the line
exactly as impedance does, and the $g = 1$ circle is the same circle as
$r = 1$, so its crossings still read $0.1476\lambda$ and $0.3524\lambda$.
Turning clockwise from $0.3334\lambda$ reaches the lower crossing first, after
$0.3524\lambda - 0.3334\lambda = 0.0189\lambda$. There $y = 1 - j0.585$, and a
shunt capacitor with $\omega C = 0.585/50$ cancels it. The upper crossing is
$0.1476\lambda - 0.3334\lambda + 0.5\lambda = 0.3142\lambda$ from the load and
needs a shunt inductor with $1/(\omega L) = 0.585/50$. As with the series
element, the constraint decides between them.
::::

::::{frame} Matching on the Explorer
:class: viz-frame

:::{present}
<iframe src="../../viz/smith-chart.html?R=33.9&X=17.9&d=0.0642"
        width="100%" height="458"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Smith chart explorer: rotate the example load to the r = 1 circle"
        data-autosize>
</iframe>
:::

The explorer opens on the worked example with the line set to $0.0642\lambda$.
The input sits on the highlighted $r = 1$ circle, and the readout gives
$z_{in} \approx 1 + j0.585$, the reactance the series capacitor must cancel.
Drag $d$ to $0.269\lambda$ for the second series solution. Turn on Admittance
to show the amber $y_{in}$ point, and drag $d$ to $0.019\lambda$ and
$0.314\lambda$ to find the two shunt solutions, where the amber point lands on
the same circle.
::::

::::{frame} Board Problem: A Series-Inductor Match
:::{present}
A load $Z_L = 20 - j30\ \Omega$ terminates a $50\ \Omega$ line at $2\ \text{GHz}$. Match it with a length of line and a series **inductor**.

- Find $d$ and $L$.
- Would the shortest line use the same element?
:::

:::{admonition} Board problem — solution
:class: tip
We normalize the load and plot it where the $r = 0.4$ circle meets the
$x = -0.6$ arc, in the lower half of the chart:

$$z_L = \frac{20 - j30}{50} = 0.4 - j0.6$$

We draw the VSWR circle through the load. The compass on the ruler under the
chart reads $\vert\Gamma\vert \approx 0.56$, and the ray through the load reads
about $0.405\lambda$ on the WTG scale. The mapping from Lesson 10 gives the
reflection coefficient to three figures,

$$\Gamma_L = \frac{z_L - 1}{z_L + 1} = \frac{-0.6 - j0.6}{1.4 - j0.6} = -0.207 - j0.517 = 0.557\angle -111.8^\circ$$

and Lesson 11's formula gives its WTG reading:

$$\frac{180^\circ - \theta_\Gamma}{720^\circ}\lambda = \frac{180^\circ + 111.8^\circ}{720^\circ}\lambda = 0.4053\lambda$$

The VSWR circle crosses the $r = 1$ circle at $z = 1 \pm jx$, and the grid
reads $x \approx 1.34$. This lesson's formulas give the reactance and the angle
of the two crossings:

$$\begin{aligned} x &= \frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}} = \frac{2\left(0.557\right)}{\sqrt{1 - 0.557^2}} = 1.342 \\ \phi &= \cos^{-1}\vert\Gamma\vert = \cos^{-1}0.557 = 56.1^\circ \end{aligned}$$

The two crossings read, on the WTG scale,

$$\begin{aligned} 1 + j1.342: \quad \frac{180^\circ - 56.1^\circ}{720^\circ}\lambda &= 0.1720\lambda \\ 1 - j1.342: \quad \frac{180^\circ + 56.1^\circ}{720^\circ}\lambda &= 0.3280\lambda \end{aligned}$$

The design constraint chooses between them. A series inductor adds positive
reactance, so it can cancel only a negative reactance, and the rotation must
end at the lower crossing, $1 - j1.342$. That crossing reads less than the
load on the WTG scale, so the turn passes the left edge of the chart and we add
$0.5\lambda$:

$$d = 0.3280\lambda - 0.4053\lambda + 0.5\lambda = 0.423\lambda$$

The inductor adds $+j1.342$, which is $1.342 \times 50 = 67.1\ \Omega$:

$$L = \frac{67.1}{\omega} = \frac{67.1}{2\pi\left(2\times10^{9}\right)} = 5.34\ \text{nH}$$

For the shortest line, we turn clockwise from $0.4053\lambda$ and reach the
upper crossing first:

$$d = 0.1720\lambda - 0.4053\lambda + 0.5\lambda = 0.267\lambda$$

The input there is $z = 1 + j1.342$, and the element that cancels it is a
series capacitor:

$$C = \frac{1}{\omega\left(67.1\right)} = \frac{1}{2\pi\left(2\times10^{9}\right)\left(67.1\right)} = 1.19\ \text{pF}$$

The shortest line therefore does not use an inductor. Requiring an inductor
lengthens the line by

$$0.423\lambda - 0.267\lambda = 0.156\lambda$$
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Series element | Adds $jx_s$; moves along constant $r$ | L up, C down |
| Shunt element | Adds $jb_s$; moves along constant $g$ | C up, L down |
| Target circle | $r = 1$ for series, $g = 1$ for shunt | the only circle through the center |
| Reactance there | $x = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}$ | crossing at $\cos^{-1}\vert\Gamma\vert$ |
| Element values | From $x Z_0$ or $b/Z_0$ | $\omega L = xZ_0$, $\frac{1}{\omega C} = xZ_0$ |
| Two solutions | Two crossings of the VSWR circle | choose by the design constraint; $d$ = WTG of crossing − WTG of load |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L12_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L12_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} Where This Is Going
:::{present}
- **Lesson 13**: replace the lumped element with a shorted or open stub of line.
:::

A 5.44 pF capacitor at 1 GHz is hard to buy with the right value and harder to
mount without adding inductance of its own. At microwave frequencies we build
the reactance from the line itself: a short length of line ending in a short
or an open circuit has a purely reactive input impedance, as Lesson 7 showed.
Lesson 13 places that stub on the chart and uses the shunt procedure from today
to design a single-stub tuner.
::::
