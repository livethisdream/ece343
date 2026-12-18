---
frame_view: true
---

# L13 - Smith Charts IV

::::{frame}
:class: title-frame

<div class="course-mark">ECE 343 · Spring 2027</div>

<h1 class="frame-title">Smith Charts IV</h1>

<div class="title-rule"></div>

Today we build the matching element out of the line itself.

Lesson 13 · Module 1: Foundations · Maj Ellis · Dr. Neil Rogers
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 5">
  <li>I can use the Smith Chart to solve transmission line problems.</li>
</ol>

:::{depth}
Lesson 12 matched a load with a length of line and one capacitor or inductor.
At microwave frequencies a lumped element is a poor reactance: a few picofarads
is hard to buy at the right value, and the leads of any part add inductance of
their own. A short piece of transmission line ending in a short or an open
circuit has a purely reactive input impedance that we set by cutting it to
length. That piece is a **stub**. Lesson 7 derived its reactance, and Lesson 9
used one to match this lesson's load with algebra. Today we read the same
design off the Smith chart: we find where a short and an open sit on the
chart, read a stub's length as a rotation from that point, and design a
**single-stub tuner**, a line of length $d$ from the load, then a stub of
length $\ell$ in shunt.
:::
::::

::::{frame} The Single-Stub Tuner
:::{present}
<img src="../../viz/img/L13-stub-tuner.svg"
     alt="A transmission line running from the source on the left to a load on the right. A distance d from the load, a second length of line, the stub, hangs down in shunt; its length is l and its far end is a short or an open"
     style="max-width: 680px; width: 100%; display: block; margin: 0 auto;">
:::

The tuner has two lengths to choose. The line of length $d$ rotates the load
admittance to the $g = 1$ circle, exactly as in Lesson 12's shunt procedure.
The stub of length $\ell$ supplies the susceptance that cancels what is left.
It connects in shunt at a T junction, and the next frames find its
susceptance from its length.
::::

::::{frame} The Shorted Stub
:::{present}
From Lesson 11, with $z_L = 0$:

$$\begin{aligned} z_{sc} &= \frac{z_L + j\tan\beta\ell}{1 + jz_L\tan\beta\ell}\bigg\vert_{z_L = 0} = j\tan\beta\ell \\ y_{sc} &= \frac{1}{j\tan\beta\ell} = -j\cot\beta\ell \end{aligned}$$
:::

A stub is a line with a known load, so Lesson 11's input impedance formula
applies directly. A short circuit is $z_L = 0$, which leaves only
$j\tan\beta\ell$, the normalized form of Lesson 7's $jZ_0\tan\beta\ell$. The result is purely imaginary for every length, so the stub
is a pure reactance, as a lossless line ending in a lossless load must be. Its
reciprocal gives the susceptance a shorted stub adds in shunt. As $\ell$ runs
from zero to $\lambda/4$, the stub's reactance runs from zero to $+j\infty$: a
short shorted stub looks like an inductor.
::::

::::{frame} The Open Stub
:::{present}
Divide the top and bottom by $z_L$, then let $z_L \to \infty$:

$$\begin{aligned} z_{oc} &= \frac{1 + \left(j/z_L\right)\tan\beta\ell}{1/z_L + j\tan\beta\ell}\bigg\vert_{z_L \to \infty} = \frac{1}{j\tan\beta\ell} = -j\cot\beta\ell \\ y_{oc} &= j\tan\beta\ell \end{aligned}$$
:::

An open circuit is $z_L \to \infty$, which we cannot substitute directly. We
divide the numerator and denominator by $z_L$ first; the terms with $1/z_L$
then vanish in the limit. The open stub's admittance has the same form as the
shorted stub's impedance. A short open stub, less than $\lambda/4$, has
positive susceptance and looks like a capacitor. Every value of $b$, positive
or negative, comes from a stub of each type shorter than $\lambda/2$.
::::

::::{frame} Shorts and Opens on the Chart
:::{present}
<img src="../../viz/img/L13-stub-starts.svg"
     alt="Two Smith charts. Left, read as impedance: the short, z = 0, is at the left end of the real axis and the open, z infinite, is at the right end. Right, read as admittance: the two swap, with the open, y = 0, at the left end where the wavelengths toward generator scale reads 0, and the short, y infinite, at the right end where the scale reads 0.25 wavelength; arrows show both turning clockwise as the stub gets longer"
     style="max-width: 680px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
- Impedance: short at the left end, open at the right end.
- Admittance: they swap. Short, $y = \infty$, right end; open, $y = 0$, left end.
:::

A stub's load is a short or an open, so we first locate both. Lesson 10 put
the short circuit, $z = 0$, at the left end of the real axis, where
$\Gamma = -1$, and the open circuit, $z \to \infty$, at the right end, where
$\Gamma = +1$. A shunt stub adds admittance, and Lesson 11 reads admittance at
$-\Gamma$, the point opposite through the center. On the admittance reading
the two ends trade places: a short has $y = \infty$ and sits at the right end,
and an open has $y = 0$ and sits at the left end. Both have
$\vert\Gamma\vert = 1$, so a stub's VSWR circle is the outer circle, where
$g = 0$, and every point a stub can reach is a pure susceptance on the rim.
The upper half of the rim is positive susceptance and the lower half is
negative.
::::

::::{frame} Stub Length on the Chart
:::{present}
- Longer stub: turn clockwise around the rim, toward the generator.
- $\ell$ = WTG of the target $jb$ − WTG of the start.
- Open stub starts at $0$; shorted stub starts at $0.25\lambda$.
- Negative result: add $0.5\lambda$.
:::

A stub is a line, so the chart finds its length the same way it finds any
length: we rotate toward the generator from the stub's load to the
susceptance we need, and the rotation is the length. On the admittance
reading, the wavelengths toward generator scale reads $0$ at the left end,
where the open stub starts, and $0.25\lambda$ at the right end, where the
shorted stub starts. We find the target susceptance $jb$ on the rim and read
its WTG value. For an open stub that reading is the length. For a shorted stub
we subtract $0.25\lambda$, and add $0.5\lambda$ when the result is negative,
because the scale starts over at the left end. The two answers for one
susceptance always differ by $0.25\lambda$: a quarter wavelength of line turns
a short into an open.
::::

::::{frame} The Single-Stub Procedure
:::{present}
1. Plot $y_L$ at $-\Gamma_L$; draw its VSWR circle.
2. Rotate toward the generator to $g = 1$: $y = 1 \pm jb$; read $d$.
3. Need a stub of $\mp jb$.
4. Rotate around the rim from the short or the open to $\mp jb$; read $\ell$.
:::

The procedure is Lesson 12's shunt procedure with the capacitor or inductor
replaced by a stub. The first two steps fix $d$ and leave $y = 1 \pm jb$. The
stub must add the opposite susceptance, which puts $y$ at the center. The
third step finds the stub length on the outer circle. The algebra of the
previous frames checks each chart reading.
::::

::::{frame} Worked Example: Single-Stub Match
:::{present}
<img src="../../viz/img/L13-stub-match.svg"
     alt="Two Smith charts read as admittance. Left: the load admittance on its dashed VSWR circle, a green arc of 0.0189 wavelength to 1 - j0.585 on the g = 1 circle, and an amber path up the circle to the center. Right: the stub on the outer circle, a red arc from the short at the right edge clockwise 0.334 wavelength to +j0.585, and a green arc from the open at the left edge 0.084 wavelength to the same point"
     style="max-width: 680px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Worked example — 33.9 + j17.9 Ω with a stub
:class: tip
Lesson 12's load has $\Gamma_L = 0.281\angle 119.9^\circ$, so $y_L$ sits at
$0.281\angle -60.1^\circ$. Rotating $d = 0.0189\lambda$ toward the generator
reaches $y = 1 - j0.585$. The stub must add $+j0.585$:

$$\begin{aligned} \text{short: } -\cot\beta\ell &= 0.585, & \beta\ell &= 180^\circ - 59.7^\circ = 120.3^\circ, & \ell &= 0.334\lambda \\ \text{open: } \tan\beta\ell &= 0.585, & \beta\ell &= 30.3^\circ, & \ell &= 0.0842\lambda \end{aligned}$$

On the chart, the $+j0.585$ point on the rim reads $0.084\lambda$ on the WTG
scale. The open stub starts at $0$, so $\ell = 0.084\lambda$. The shorted stub
starts at $0.25\lambda$, so
$\ell = 0.084\lambda - 0.25\lambda + 0.5\lambda = 0.334\lambda$. Both agree
with the algebra. At 1 GHz on a cable
with $v_p = 2\times10^{8}\ \text{m/s}$, $\lambda = 20\ \text{cm}$: $d = 3.78$ mm,
and the stub is $16.8$ mm open or $66.8$ mm shorted.
:::
::::

::::{frame} Choosing Short or Open
:::{present}
- Shorter stub: less frequency sensitivity, less loss.
- Coax: shorted. An open end radiates and has fringing capacitance.
- Microstrip: open. A short needs a via to ground.
:::

Either stub type gives the same susceptance at the design frequency, so the
choice comes from how the stub is built and how it behaves off frequency. A
stub's susceptance changes with frequency faster the longer it is, so the
shorter option keeps the match over a wider band; here that is the
$0.084\lambda$ open stub. Construction can override that. An open end of a
coaxial line is not a clean open, because fields fringe past the end and some
power radiates, so coaxial tuners use shorted stubs. On a circuit board an
open stub is just an etched trace, while a short needs a via through the
board.
::::

::::{frame} The Second Solution
:::{present}
Continue to the upper crossing, $y = 1 + j0.585$, at $d = 0.3142\lambda$:

- Stub must add $-j0.585$.
- Short: $\cot\beta\ell = 0.585$, $\ell = 0.166\lambda$.
- Open: $\tan\beta\ell = -0.585$, $\ell = 0.416\lambda$.
:::

The VSWR circle crosses $g = 1$ twice, so the tuner has a second design. The
second crossing needs a longer line from the load and a stub of negative
susceptance, which is inductive. A shorted stub less than $\lambda/4$ long
supplies it, so the second design pairs a long $d$ with a short shorted stub.
On the chart, $-j0.585$ reads $0.416\lambda$ on the WTG scale: the open stub
is $0.416\lambda$ long, and the shorted stub is
$0.416\lambda - 0.25\lambda = 0.166\lambda$.
Its total length of line is larger than the first design's open-stub version,
so it gives the narrower bandwidth of the two. It does have the shortest
shorted stub, $0.166\lambda$, which can suit a coaxial tuner.
::::

::::{frame} The Stub on the Explorer
:class: viz-frame

:::{present}
<iframe src="../../viz/smith-chart.html?R=0&X=0&d=0.334&adm=1"
        width="100%" height="458"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Smith chart explorer: a shorted stub, rotated to find its input admittance"
        data-autosize>
</iframe>
:::

A stub is just a line with a short or open load, so the explorer can model it.
It opens on a short, $R_L = 0$ and $X_L = 0$, rotated $0.334\lambda$: the
admittance readout gives $y_{in} \approx +j0.58$, the stub of the worked
example. Drag $d$ back to zero and forward again: the amber admittance point
starts at the right edge and sweeps clockwise around the outer circle through
every susceptance. Then set $33.9 + j17.9\ \Omega$ and $d = 0.0189\lambda$ to
see the point the stub cancels.
::::

::::{frame} Board Problem: The Shortest Open Stub
:::{present}
A load $Z_L = 25 - j50\ \Omega$ terminates a $50\ \Omega$ microstrip line. Design a single-stub tuner with an **open** shunt stub, as short as possible.

- Find $d$ and $\ell$.
:::

:::{admonition} Board problem — solution
:class: tip
We normalize the load and plot it in the lower half of the chart:

$$z_L = \frac{25 - j50}{50} = 0.5 - j1.0$$

The stub is in shunt, so we work in admittance. The point opposite the load
through the center reads $y_L = 0.4 + j0.8$, and from here on every reading is
an admittance. We check the reflection by computing the reciprocal:

$$y_L = \frac{1}{0.5 - j1.0} = \frac{0.5 + j1.0}{1.25} = 0.4 + j0.8$$

The ray through $y_L$ reads about $0.115\lambda$ on the WTG scale, and the
compass on the ruler reads $\vert\Gamma\vert \approx 0.62$.

The VSWR circle crosses the $g = 1$ circle at $y = 1 \pm jb$, and the grid
reads $b \approx 1.58$. Lesson 12's formula gives the same value:

$$b = \frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}} = \frac{2\left(0.620\right)}{\sqrt{1 - 0.620^2}} = 1.581$$

The upper crossing, $1 + j1.58$, reads $0.178\lambda$ on the WTG scale, and the
lower crossing, $1 - j1.58$, reads $0.322\lambda$.

An open stub starts at the left end of the admittance chart, where the WTG
scale reads $0$, so its length is the WTG reading of the susceptance it must
add. The table gives the line length and the open stub for each crossing.

| Crossing | $d$ | Stub adds | Rim reading | Open stub $\ell$ |
| :-- | :-- | :-- | :-- | :-- |
| $1 + j1.58$ | $0.178\lambda - 0.115\lambda = 0.063\lambda$ | $-j1.58$ | $0.340\lambda$ | $0.340\lambda$ |
| $1 - j1.58$ | $0.322\lambda - 0.115\lambda = 0.207\lambda$ | $+j1.58$ | $0.160\lambda$ | $0.160\lambda$ |

The design constraint is the shortest stub, so we choose the second row:
$d = 0.207\lambda$ and an open stub of $\ell = 0.160\lambda$. The first
crossing has the shorter line, but its open stub is more than twice as long.

We check both stub lengths with the admittance of an open stub,
$y = j\tan\beta\ell$:

$$\begin{aligned} \tan\beta\ell = 1.581: \quad \beta\ell &= 57.7^\circ, & \ell &= \frac{57.7^\circ}{360^\circ}\lambda = 0.160\lambda \\ \tan\beta\ell = -1.581: \quad \beta\ell &= 180^\circ - 57.7^\circ = 122.3^\circ, & \ell &= \frac{122.3^\circ}{360^\circ}\lambda = 0.340\lambda \end{aligned}$$

A shorted stub would reverse the choice. It starts at $0.25\lambda$, so the
first crossing needs a shorted stub of only

$$0.340\lambda - 0.25\lambda = 0.090\lambda$$
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Shorted stub | Line ending in a short | $z = j\tan\beta\ell$, $y = -j\cot\beta\ell$ |
| Open stub | Line ending in an open | $z = -j\cot\beta\ell$, $y = j\tan\beta\ell$ |
| Short and open | Ends of the real axis | as $z$: short left, open right; as $y$: short right, open left |
| Stub length | Clockwise turn on the rim to $jb$ | WTG of $jb$, minus $0$ (open) or $0.25\lambda$ (short); add $0.5\lambda$ if negative |
| Single-stub tuner | Line $d$, then shunt stub $\ell$ | $d$ to $g = 1$; stub cancels $b$ |
| Two solutions | Two crossings of $g = 1$ | the shorter total line has the wider band |
| Short or open | Built as the medium allows | coax shorted, microstrip open |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L13_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L13_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} Where This Is Going
:::{present}
- **Lesson 14**: transients. A pulse on the line, before any steady state exists.
:::

Every lesson since Lesson 6 assumed a single frequency in steady state, which
is why one complex reflection coefficient could describe a line.
Lesson 14 drops that assumption. A voltage step launched onto a line bounces
between the source and the load, and each bounce is set by a reflection
coefficient at that end. The lab in Lessons 15 and 16 measures both pictures:
the bounces in time and the reflection coefficient on a network analyzer's
Smith chart.
::::
