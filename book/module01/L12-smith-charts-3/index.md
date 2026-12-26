---
frame_view: true
---

# L12 - Smith Charts III

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Smith Charts III</h1>

<div class="title-rule"></div>

Today we match a load with a length of line and one capacitor or inductor.

Module 1: Foundations · Lesson 12

<div class="title-hero"><img src="../../viz/img/L12-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 5">
  <li>I can use the Smith Chart to solve transmission line problems.</li>
</ol>

:::{depth}
Lessons 8 and 9 matched loads with a length of line and one lumped element,
using algebra. The Smith chart turns that design into geometry: the match is
the center of the chart, a length of line rotates the load around its VSWR
circle, and a lumped element slides it along a grid circle. Today we derive
how a series element and a shunt element move a point, why the $r = 1$ circle
is the one to aim for, and how far to rotate to reach it. Then we design a
match for the load of Lessons 8 and 9 both ways, find that each way has two
answers, and choose between them. We finish by locating the two points where
a stub starts, which Lesson 13 needs. Work along on a
<a href="../../handouts/SmithChart_blank.pdf" target="_blank" rel="noopener">printed chart</a>.
:::
::::

::::{frame} Two Moves Reach the Center of the Chart
:class: compare

:::{step} A length of line turns the load around its VSWR circle, where $\vert\Gamma\vert$ stays fixed.
<img src="../../viz/img/L12-move-line.svg"
     alt="Smith chart with a load in the upper left on its dashed VSWR circle. A purple arc labeled line turns clockwise along that circle from the load to the point where it meets the r = 1 circle.">
:::
:::{step} A capacitor or an inductor slides the point along a grid circle, so $\vert\Gamma\vert$ changes.
<img src="../../viz/img/L12-move-element.svg"
     alt="The same Smith chart. A teal path labeled element runs along the r = 1 circle from the point the line reached down to the center of the chart, labeled match.">
:::
:::{takeaway}
The match is $z = 1$, the center. A line alone never reaches it, so we rotate onto a grid circle through the center, then slide along it.
:::

A load is matched when the source sees $Z_0$, which on the chart is the
center. Lesson 11 showed that a lossless line moves the point around a circle
centered on the chart, so a line alone can never reach the center from anywhere
else. We need a second move that changes $\vert\Gamma\vert$, and a lossless
capacitor or inductor provides one. The design has two steps: we choose a line
length that puts the point on a grid circle passing through the center, then
we choose an element that slides it along that circle to the center. The left
chart draws the first move and the right chart the second.
::::

::::{frame} A Series Reactance Slides z Along Its Constant-r Circle
:class: big-figure

:::{present}
<img src="../../viz/img/L12-series-moves.svg"
     alt="Smith chart with the r = 0.5 circle highlighted and a point z on it. A purple arrow labeled series L runs up the circle from z, clockwise, and a teal arrow labeled series C runs down it, counterclockwise."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An element in series adds its impedance. A lossless element adds only a reactance $x_s$, so $r$ does not change.
$$z_{new} = z + jx_s = r + j\left(x + x_s\right)$$
:::
:::{step} A series inductor adds positive reactance, which moves the point up the circle, clockwise.
$$\class{q1}{x_s = \frac{\omega L}{Z_0} > 0}$$
:::
:::{step} A series capacitor adds negative reactance, which moves the point down the circle, counterclockwise.
:class: result
$$\class{q2}{x_s = -\frac{1}{\omega C Z_0} < 0}$$
:::
:::{takeaway}
We read the size of the move from the reactance arcs where it starts and where it ends.
:::

An element in series with the line adds its impedance to the impedance already
there. A lossless element adds only reactance, so the resistance does not
change and the point stays on its constant-$r$ circle. An inductor adds
positive reactance and moves the point toward the upper half of the chart,
which on a constant-$r$ circle is clockwise. A capacitor adds negative
reactance and moves it counterclockwise toward the lower half. We read the
amount from the reactance arcs where the move starts and ends. The figure
draws both moves from one point on the $r = 0.5$ circle.
::::

::::{frame} A Shunt Susceptance Slides y Along Its Constant-g Circle
:class: big-figure

:::{present}
<img src="../../viz/img/L12-shunt-moves.svg"
     alt="Smith chart read as admittance. The point y sits opposite the impedance z, through the center, on the highlighted g = 0.5 circle. A purple arrow labeled shunt C runs up the circle from y and a teal arrow labeled shunt L runs down it."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An element in shunt adds its admittance. Lesson 11 reads $y$ opposite $z$ on the same grid, as $g$ and $b$.
$$y_{new} = y + jb_s = g + j\left(b + b_s\right)$$
:::
:::{step} A shunt capacitor adds positive susceptance and moves $y$ up its constant-$g$ circle.
$$\class{q1}{b_s = \omega C Z_0 > 0}$$
:::
:::{step} A shunt inductor adds negative susceptance and moves $y$ down the circle.
:class: result
$$\class{q2}{b_s = -\frac{Z_0}{\omega L} < 0}$$
:::
:::{takeaway}
The arrows are the series arrows with the labels swapped, so we always state whether a point is $z$ or $y$.
:::

An element in shunt adds its admittance instead. Lesson 11 placed admittance
on the same grid at $-\Gamma$, the point opposite $z$ through the center, so
the same picture applies with $g$ in place of $r$ and $b$ in place of $x$. A
capacitor adds positive susceptance, $b_s = \omega C Z_0$, and moves $y$ up
its constant-$g$ circle; an inductor adds $b_s = -Z_0/(\omega L)$ and moves it
down. The arrows are the same as for series elements with the labels swapped,
because a capacitor's susceptance and an inductor's reactance are both
positive. Mixing the two readings is the most common Smith chart error, so we
always state whether a point is $z$ or $y$.
::::

::::{frame} Only the r = 1 Circle Passes Through the Center
:class: chain

:::{step} Lesson 10's circle for $r = 1$ has its center at $(1/2, 0)$ and a radius of $1/2$. On it, the real part of $\Gamma$ equals $\vert\Gamma\vert^2$.
$$\left(\Gamma_r - \tfrac{1}{2}\right)^2 + \Gamma_i^2 = \left(\tfrac{1}{2}\right)^2 \quad\Longrightarrow\quad \Gamma_r^2 + \Gamma_i^2 = \Gamma_r$$
:::
:::{step} We expand the denominator of Lesson 10's expression for $x$ and replace $\Gamma_r$ with $\vert\Gamma\vert^2$.
$$\begin{aligned} x &= \frac{2\Gamma_i}{\left(1 - \Gamma_r\right)^2 + \Gamma_i^2} = \frac{2\Gamma_i}{1 - 2\Gamma_r + \vert\Gamma\vert^2} \\ &= \frac{2\Gamma_i}{1 - \vert\Gamma\vert^2} \end{aligned}$$
:::
:::{step} We solve the circle for $\Gamma_i$, which has two signs.
$$\Gamma_i = \pm\sqrt{\Gamma_r - \Gamma_r^2} = \pm\vert\Gamma\vert\sqrt{1 - \vert\Gamma\vert^2}$$
:::
:::{step} Substituting $\Gamma_i$ gives the reactance where a VSWR circle meets the $r = 1$ circle. The load's $\vert\Gamma\vert$ alone sets it.
:class: result
$$x = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}$$
:::

The only constant-$r$ circle through the center is $r = 1$, so after the
rotation the input must sit on it, at $z = 1 + jx$; the series element then
adds $-jx$. Lesson 10's circle with $r = 1$ has center $(1/2, 0)$ and radius
$1/2$, and expanding it gives $\Gamma_r^2 + \Gamma_i^2 = \Gamma_r$: on this
circle the real part of $\Gamma$ equals $\vert\Gamma\vert^2$. We substitute
that into Lesson 10's expression for $x$, expand
$\left(1 - \Gamma_r\right)^2 + \Gamma_i^2 = 1 - 2\Gamma_r + \vert\Gamma\vert^2$,
and replace $\Gamma_r$ again. Solving the circle for $\Gamma_i$ finishes the
chain. The circle is the only one of constant $r$ that passes through the
center, since its left edge is at $\Gamma = 0$. The VSWR circle crosses $r = 1$ twice, at $\pm x$. Lesson 8 reached the
same expression by taking the magnitude of $\Gamma$ at $z = 1 + jx$; here it
comes from the geometry of two circles.
::::

::::{frame} The VSWR Circle Crosses r = 1 at ±φ
:class: big-figure

:::{present}
<img src="../../viz/img/L12-crossings.svg"
     alt="Smith chart with a dashed VSWR circle and the highlighted r = 1 circle. They cross at two points, 1 + jx above the real axis and 1 - jx below it. A ray of length magnitude of Gamma runs from the center to the upper crossing at the angle phi, and its projection on the real axis has length magnitude of Gamma squared."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The upper crossing sits at the angle $\class{q1}{\phi}$, and the last frame showed that its real part is $\vert\Gamma\vert^2$.
$$\cos\class{q1}{\phi} = \frac{\Gamma_r}{\vert\Gamma\vert} = \frac{\vert\Gamma\vert^2}{\vert\Gamma\vert} = \vert\Gamma\vert$$
:::
:::{step} Lesson 11's formula turns the angles $\pm\class{q1}{\phi}$ into readings on the WTG scale. The upper sign is for $1 + jx$.
$$\text{WTG} = \frac{180^\circ \mp \class{q1}{\phi}}{720^\circ}\ \lambda$$
:::
:::{step} The line length is the crossing's reading minus the load's. When the difference is negative, we add $0.5\lambda$.
:class: result
$$d = \text{WTG}_\text{crossing} - \text{WTG}_\text{load}$$
:::
:::{takeaway}
The two matching points are $1 + jx$ at $+\phi$ and $1 - jx$ at $-\phi$, with $\phi = \cos^{-1}\vert\Gamma\vert$.
:::

The angle $\phi$ of the upper crossing follows from its real part:
$\cos\phi = \Gamma_r/\vert\Gamma\vert = \vert\Gamma\vert^2/\vert\Gamma\vert = \vert\Gamma\vert$.
The crossings sit at $\pm\cos^{-1}\vert\Gamma\vert$, which sets how far to
rotate. The figure draws the triangle: the ray to the crossing has length
$\vert\Gamma\vert$, and its projection on the real axis has length
$\vert\Gamma\vert^2$.

Which crossing comes first depends on where the load sits. The upper crossing,
$1 + jx$, reads $(180^\circ - \phi)/720^\circ$ wavelengths on the WTG scale and
the lower crossing, $1 - jx$, reads $(180^\circ + \phi)/720^\circ$. The line
length $d$ is the crossing's WTG reading minus the load's. When the difference
is negative, the turn has passed the left edge, where the scale starts over,
and we add $0.5\lambda$. A load at $26.6^\circ$ with $\vert\Gamma\vert = 0.447$
reads $0.213\lambda$, and its crossings read $0.162\lambda$ and
$0.338\lambda$. The lower crossing is $0.338 - 0.213 = 0.125\lambda$ away and
the upper one is $0.162 - 0.213 + 0.5 = 0.449\lambda$ away, so for this load
the shortest line ends at $1 - jx$.
::::

::::{frame} Four Steps Match a Load with a Series Element
:class: figure-first

:::{present}
<img src="../../viz/img/L08-series-match.svg"
     alt="A line of characteristic impedance Z0 ends in the load Z L. At a distance d from the load, where the normalized impedance looking toward the load is 1 plus jx, a series element of reactance minus jx sits in the line. Looking toward the load from the source side of the element, the impedance is 1."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We plot $z_L$, draw its VSWR circle, and mark both crossings of the $r = 1$ circle, at $z = 1 \pm jx$.
:::
:::{step} We choose one crossing by the constraint we are designing to.
:::
:::{step} The line length $\class{q1}{d}$ is the crossing's WTG reading minus the load's.
:::
:::{step} A series element adds $\class{q2}{\mp jx}$ to reach $z = 1$. Its value comes from $\omega L = xZ_0$ or $1/(\omega C) = xZ_0$.
:class: result
:::

The procedure follows the two moves, and it has a choice in the middle. The
figure is the circuit of Lesson 8: a line of length $d$ from the load, then
the series element. The VSWR circle crosses the $r = 1$ circle twice, and both
crossings are valid designs. We choose between them by the **design
constraint**, which a later frame takes up with the numbers of the worked
example. The element cancels the reactance at the chosen point, and its value
comes from $\omega L = xZ_0$ for an inductor or $1/(\omega C) = xZ_0$ for a
capacitor.
::::

::::{frame} Worked Example: The Load and Its Two Crossings
:class: big-figure

:::{present}
<img src="../../viz/img/L12-example-load.svg"
     alt="Smith chart with the load 0.678 + j0.358 in the upper left on a small dashed VSWR circle, and the highlighted r = 1 circle. The VSWR circle crosses it at 1 + j0.585 and 1 - j0.585. Rays from the three points reach the rim at 0.0834, 0.1476, and 0.3524 wavelengths on the wavelengths toward generator scale, which reads 0 at the left end and 0.25 wavelength at the right end."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We normalize the $33.9 + j17.9\ \Omega$ load of Lessons 8 and 9 to $50\ \Omega$ and plot it.
$$\class{q1}{z_L = 0.678 + j0.358}$$
:::
:::{step} The compass gives $\vert\Gamma\vert$, and the ray through the load gives its angle and its WTG reading.
$$\Gamma_L = 0.281\angle 119.9^\circ, \qquad \class{q1}{0.0834\lambda}$$
:::
:::{step} The VSWR circle crosses the $r = 1$ circle at $\class{q2}{z = 1 \pm j0.585}$.
$$x = \frac{2\left(0.281\right)}{\sqrt{1 - 0.281^2}} = 0.585$$
:::
:::{step} The crossings sit at $\pm\cos^{-1}0.281 = \pm 73.7^\circ$, and the rays through them give their WTG readings.
:class: result
$$\class{q2}{0.1476\lambda} \quad \text{and} \quad \class{q2}{0.3524\lambda}$$
:::

:::{admonition} Worked example — 33.9 + j17.9 Ω at 1 GHz
:class: tip
The load $Z_L = 33.9 + j17.9\ \Omega$ terminates a $50\ \Omega$ line, so
$z_L = 0.678 + j0.358$ and $\Gamma_L = 0.281\angle 119.9^\circ$, which reads
$0.0834\lambda$ on the WTG scale. The $r = 1$ circle needs
$x = 2(0.281)/\sqrt{1 - 0.281^2} = 0.585$, and its crossings are at
$\pm\cos^{-1}0.281 = \pm 73.7^\circ$, which read $0.1476\lambda$ and
$0.3524\lambda$ on the WTG scale. On paper we would read each of these values
off the chart to two or three figures; the formulas of the last two frames
give the figures quoted here.
:::
::::

::::{frame} Worked Example: Each Crossing Gives a Match
:class: big-figure

:::{present}
<img src="../../viz/img/L12-series-both.svg"
     alt="The right two thirds of the Smith chart, enlarged. A purple arc turns clockwise from the load, 0.0642 wavelength, to 1 + j0.585 on the r = 1 circle, and continues, 0.2689 wavelength in all, to 1 - j0.585. A teal path labeled C runs down the r = 1 circle from the upper crossing to the center, and a teal path labeled L runs up it from the lower crossing to the center."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Turning clockwise from the load, we reach the upper crossing first, where $z = 1 + j0.585$.
$$\class{q1}{d} = 0.1476\lambda - 0.0834\lambda = \class{q1}{0.0642\lambda}$$
:::
:::{step} A series capacitor adds $-j0.585$, which is $-j29.2\ \Omega$, and slides the point down to the center.
$$\frac{1}{\omega\class{q2}{C}} = 29.2\ \Omega, \qquad \class{q2}{C} = 5.44\ \text{pF}$$
:::
:::{step} For the second solution we keep turning to the lower crossing, where $z = 1 - j0.585$.
$$\class{q1}{d} = 0.3524\lambda - 0.0834\lambda = \class{q1}{0.2689\lambda}$$
:::
:::{step} There a series inductor adds $+j0.585$, up to the center.
:class: result
$$\omega\class{q2}{L} = 29.2\ \Omega, \qquad \class{q2}{L} = 4.65\ \text{nH}$$
:::
:::{takeaway}
Lesson 8's algebra gave the same two designs: $5.44$ pF at $0.064\lambda$ and $4.65$ nH at $0.269\lambda$.
:::

The figure enlarges the right two thirds of the chart. Turning clockwise from the load reaches the upper crossing first:
$d = 0.1476\lambda - 0.0834\lambda = 0.0642\lambda$, a turn of $46.2^\circ$.
The input there is $z = 1 + j0.585$. A series capacitor of $-j0.585$, or
$-j29.2\ \Omega$, finishes the match:

$$C = \frac{1}{\omega\left(29.2\right)} = \frac{1}{2\pi\left(10^9\right)\left(29.2\right)} = 5.44\ \text{pF}$$

On a cable with $v_p = 2\times10^{8}\ \text{m/s}$, $\lambda = 20\ \text{cm}$, so
the capacitor goes $12.8\ \text{mm}$ from the load.

The second solution keeps turning. The other crossing of $r = 1$ is below the
real axis, at $0.3524\lambda$ on the WTG scale. The difference of the two
readings gives a line $0.2689\lambda$ long, which is $2 \times 73.7^\circ$ of
rotation past the first solution, and the input there is $1 - j0.585$. The
reactance to cancel is now negative, so the element is an inductor:

$$L = \frac{0.585\left(50\right)}{2\pi\left(10^9\right)} = 4.65\ \text{nH}$$

To find the second solution on a paper chart, we do not start over. We keep
the same VSWR circle, mark the mirror image of the first crossing below the
real axis, read its WTG value, and subtract the load's reading again. The
reactance there has the same size and the opposite sign, so the element
changes from a capacitor to an inductor, or the reverse. Both designs agree
with Lesson 8, which found $5.44$ pF at $0.064\lambda$ and $4.65$ nH at
$0.269\lambda$ with algebra.
::::

::::{frame} The Design Constraint Picks the Crossing
:class: figure-first

:::{present}
<img src="../../viz/img/L08-components.svg"
     alt="The two finished designs. Solution 1 is a 5.44 picofarad series capacitor 1.28 centimeters from the load. Solution 2 is a 4.65 nanohenry series inductor 5.38 centimeters from the load."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For the shortest line, we take the crossing we reach first turning toward the generator. Here that is solution 1, $\class{q1}{1.28\ \text{cm}}$ of line.
:::
:::{step} If the element must be an inductor, we take the crossing with negative reactance: solution 2, at $\class{q2}{5.38\ \text{cm}}$.
:::
:::{step} In Lesson 13 the element is a stub, and the constraint can be the shortest stub, which may belong to the other crossing.
:::
:::{takeaway}
Both crossings match the load. We choose by whichever constraint we are designing to, such as the shortest line length or the shortest stub length.
:::

Both crossings are valid designs, and the match itself does not choose
between them. We choose by whichever constraint we are designing to. If the
line between the load and the element must be as short as possible, we take
the crossing we reach first turning toward the generator, which for this load
is solution 1. Less line means less loss and a wider bandwidth, because a
shorter line changes its electrical length less as the frequency moves. If
the element must be an inductor, or a capacitor, we take the crossing whose
reactance that element cancels; an inductor may be easier to build than a
$5.44$ pF capacitor, or the element may have to sit farther from the load.
That is solution 2 here. When Lesson 13 replaces the element with a stub, the
constraint can be the shortest stub length, and the shortest stub can belong
to the crossing with the longer line. The figure, from Lesson 8, draws the two
designs in RG-58 at 1 GHz, where $\lambda = 20$ cm, with their lines to one
scale.
::::

::::{frame} A Shunt Match Starts from the Load Admittance
:class: big-figure

:::{present}
<img src="../../viz/img/L12-shunt-match.svg"
     alt="The right two thirds of the Smith chart, enlarged and read as admittance. The load admittance y L sits opposite the load impedance z L, through the center. A short purple arc, d, turns clockwise from y L to 1 - j0.585 on the g = 1 circle, and a teal path, C, runs up that circle to the center. An open dot marks the other crossing, 1 + j0.585."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A shunt element adds admittance, so we plot $y_L$ at $-\Gamma_L$. It reads $0.3334\lambda$ on the WTG scale.
$$y_L = 1.153 - j0.609$$
:::
:::{step} The $g = 1$ circle is the $r = 1$ circle, so the crossings read the same. We reach the lower one first.
$$\class{q1}{d} = 0.3524\lambda - 0.3334\lambda = 0.0189\lambda$$
:::
:::{step} There $y = 1 - j0.585$, and a shunt capacitor adds $+j0.585$.
$$\omega\class{q2}{C} = \frac{0.585}{50\ \Omega}, \qquad \class{q2}{C} = 1.86\ \text{pF}$$
:::
:::{step} The upper crossing, $y = 1 + j0.585$, needs a shunt inductor of $13.6$ nH.
:class: result
$$d = 0.1476\lambda - 0.3334\lambda + 0.5\lambda = 0.3142\lambda$$
:::
:::{takeaway}
The algebra of Lesson 9 gave the same two designs: $1.86$ pF at $0.019\lambda$ and $13.6$ nH at $0.314\lambda$.
:::

A shunt element adds admittance, so we work with $y$ throughout. The figure
enlarges the right two thirds of the chart again. The load
admittance is the point opposite the load, $-\Gamma_L$, at
$0.281\angle -60.1^\circ$, which reads $0.3334\lambda$ on the WTG scale; the
grid there reads $y_L = 1.153 - j0.609$. The
rotation is the same clockwise turn, because admittance moves along the line
exactly as impedance does, and the $g = 1$ circle is the same circle as
$r = 1$, so its crossings still read $0.1476\lambda$ and $0.3524\lambda$.
Turning clockwise from $0.3334\lambda$ reaches the lower crossing first, after
$0.3524\lambda - 0.3334\lambda = 0.0189\lambda$. There $y = 1 - j0.585$, and a
shunt capacitor with $\omega C = 0.585/50$ cancels it, which gives
$C = 1.86\ \text{pF}$. The upper crossing is
$0.1476\lambda - 0.3334\lambda + 0.5\lambda = 0.3142\lambda$ from the load and
needs a shunt inductor with $1/(\omega L) = 0.585/50$, which gives
$L = 13.6\ \text{nH}$. As with the series element, the constraint we are
designing to decides between them. Lesson 9 found the same two designs with
algebra.
::::

::::{frame} Where Shorted and Open Stubs Start on the Chart
:class: big-figure

:::{present}
<img src="../../viz/img/L12-stub-starts.svg"
     alt="Smith chart read as admittance, with the rim highlighted. The open, y = 0, is at the left end of the real axis, where the wavelengths toward generator scale reads 0. The short, y infinite, is at the right end, where the scale reads 0.25 wavelength. A teal arc turns clockwise around the rim from the open, 0.084 wavelength, to the point +j0.585, and a purple arc turns clockwise from the short, 0.334 wavelength, to the same point."
     style="max-width: 430px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A stub ends in a short or an open. Both have $\vert\Gamma\vert = 1$, so a stub stays on the rim.
:::
:::{step} Read as admittance, an open is $y = 0$: the left end, which reads $\class{q2}{0}$ on the WTG scale.
:::
:::{step} A short is $y = \infty$: the right end, which reads $\class{q1}{0.25\lambda}$ on the scale. Read as impedance, the two ends trade places.
:::
:::{step} A longer stub turns clockwise from its start. The first shunt solution needs $+j0.585$, which reads $0.084\lambda$.
:class: result
$$\class{q2}{\ell_\text{open} = 0.084\lambda}, \qquad \class{q1}{\ell_\text{short} = 0.334\lambda}$$
:::
:::{takeaway}
A stub's length is the WTG reading of its susceptance minus that of its start: $0$ for an open stub, $0.25\lambda$ for a shorted one.
:::

Lesson 13 replaces the shunt capacitor or inductor with a **stub**, a short
length of line that ends in a short circuit or an open circuit. To use one on
the chart we have to know where it starts. Lesson 10 put the short circuit,
$z = 0$, at the left end of the real axis and the open circuit,
$z \to \infty$, at the right end. A shunt stub adds admittance, and Lesson 11
reads admittance at the opposite point, so on the admittance reading the two
ends trade places: an open stub starts at the left end, where $y = 0$ and the
WTG scale reads $0$, and a shorted stub starts at the right end, where
$y = \infty$ and the scale reads $0.25\lambda$. Both have
$\vert\Gamma\vert = 1$, so every point a stub reaches is on the rim, where the
admittance is a pure susceptance.

A stub is a line, so a longer stub turns clockwise around the rim from its
start, and its length is the WTG reading of the susceptance it adds minus the
reading of its start. The first shunt solution needs $+j0.585$, which sits on
the rim at $0.084\lambda$. An open stub is therefore $0.084\lambda$ long, and a
shorted stub is $0.084\lambda - 0.25\lambda + 0.5\lambda = 0.334\lambda$ long.
Lesson 9 found the same two lengths from $\tan\beta\ell_s$ and
$\cot\beta\ell_s$. Lesson 13 works the whole design on the chart and derives
these readings.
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
to show the $y_{in}$ point, and drag $d$ to $0.019\lambda$ and $0.314\lambda$
to find the two shunt solutions, where the $y_{in}$ point lands on the same
circle.
::::

::::{frame} Example Problem: A Series-Inductor Match
:::{present}
A load $Z_L = 20 - j30\ \Omega$ terminates a $50\ \Omega$ line at $2\ \text{GHz}$. Match it with a length of line and a series **inductor**.

- Find $d$ and $L$.
- Would the shortest line use the same element?
:::

:::{admonition} Example problem — solution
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
| Two solutions | Two crossings of the VSWR circle | choose by the constraint we are designing to; $d$ = WTG of crossing − WTG of load |
| Stub starts | Read as admittance, on the rim | open at the left end, WTG $0$; short at the right end, WTG $0.25\lambda$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L12_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L12_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 13**: replace the lumped element with a shorted or open stub of line.
:::

A 5.44 pF capacitor at 1 GHz is hard to buy with the right value and harder to
mount without adding inductance of its own. At microwave frequencies we build
the reactance from the line itself: a short length of line ending in a short
or an open circuit has a purely reactive input impedance, as Lesson 7 showed.
Lesson 13 places that stub on the chart, starting from the two points we
located today, and uses the shunt procedure to design a single-stub tuner.
::::
