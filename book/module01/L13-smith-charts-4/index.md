---
frame_view: true
---

# L13 - Smith Charts IV

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Smith Charts IV</h1>

<div class="title-rule"></div>

Today we build the matching element out of the line itself.

Module 1: Foundations · Lesson 13

<div class="title-hero"><img src="../../viz/img/L13-hero.svg" alt=""></div>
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
design off the Smith chart: we start from the two points where Lessons 11 and
12 put a short and an open, read a stub's length as a turn around the rim from
its starting point, and design a **single-stub tuner**, a line of length $d$
from the load, then a stub of length $\ell$ in shunt. Work along on a
<a href="../../handouts/SmithChart_blank.pdf" target="_blank" rel="noopener">printed chart</a>.
:::
::::

::::{frame} A Single-Stub Tuner Is a Line and a Shunt Stub
:::{present}
<img src="../../viz/img/L13-stub-tuner.svg"
     alt="A transmission line of characteristic impedance Z0 runs from the source on the left to the load Z L on the right. A distance d from the load, a second length of line, the stub, hangs below the main line and connects across it; its length is l and its far end is a short or an open. Looking toward the load from the junction, the normalized admittance is 1 plus or minus jb."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **stub** is a length of line that ends in a short or an open. It connects across the line at a T junction.
:::
:::{step} The line, $\class{q1}{d}$ long, turns the load admittance to the $g = 1$ circle, as in Lesson 12's shunt procedure.
$$y = 1 \pm jb$$
:::
:::{step} The stub of length $\class{q2}{\ell}$ adds the opposite susceptance, which leaves $y = 1$, the match.
:class: result
$$\left(1 \pm jb\right) + \left(\mp jb\right) = 1$$
:::
:::{takeaway}
The tuner has two lengths to choose, $d$ and $\ell$, and it needs no capacitor or inductor.
:::

The tuner has two lengths to choose. The line of length $d$ rotates the load
admittance to the $g = 1$ circle, exactly as in Lesson 12's shunt procedure,
and leaves $y = 1 \pm jb$. The stub of length $\ell$ supplies the susceptance
that cancels what is left. It connects in shunt at a T junction, so its
admittance adds to the admittance of the line and load. The next frame finds
the stub's susceptance from its length.
::::

::::{frame} A Shorted or an Open Stub Is a Pure Susceptance
:class: chain

:::{step} A stub is a line with a known load, so Lesson 11's input impedance applies, with $\ell$ for the length. A short is $z_L = 0$.
$$z_{sc} = \frac{z_L + j\tan\beta\ell}{1 + jz_L\tan\beta\ell}\bigg\vert_{z_L = 0} = j\tan\beta\ell$$
:::
:::{step} The stub connects in shunt, so we need its admittance, which is the reciprocal.
$$y_{sc} = \frac{1}{j\tan\beta\ell} = -j\cot\beta\ell$$
:::
:::{step} An open is $z_L \to \infty$. We divide the top and bottom by $z_L$ first, and the terms with $1/z_L$ vanish in the limit.
$$\begin{aligned} z_{oc} &= \frac{1 + \left(j/z_L\right)\tan\beta\ell}{1/z_L + j\tan\beta\ell}\bigg\vert_{z_L \to \infty} \\ &= \frac{1}{j\tan\beta\ell} = -j\cot\beta\ell \end{aligned}$$
:::
:::{step} The open stub's admittance has the same form as the shorted stub's impedance.
:class: result
$$y_{oc} = \frac{1}{-j\cot\beta\ell} = j\tan\beta\ell$$
:::

A stub is a line with a known load, so Lesson 11's input impedance formula
applies directly. A short circuit is $z_L = 0$, which leaves only
$j\tan\beta\ell$, the normalized form of Lesson 7's $jZ_0\tan\beta\ell$. The
result is purely imaginary for every length, so the stub is a pure reactance,
as a lossless line ending in a lossless load must be. Its reciprocal gives the
susceptance a shorted stub adds in shunt. As $\ell$ runs from zero to
$\lambda/4$, the stub's reactance runs from zero to $+j\infty$: a short
shorted stub looks like an inductor.

An open circuit is $z_L \to \infty$, which we cannot substitute directly. We
divide the numerator and denominator by $z_L$ first; the terms with $1/z_L$
then vanish in the limit. The open stub's admittance has the same form as the
shorted stub's impedance. A short open stub, less than $\lambda/4$, has
positive susceptance and looks like a capacitor. Every value of $b$, positive
or negative, comes from a stub of each type shorter than $\lambda/2$. Lesson 9
reached the same two admittances, $-j\cot\beta\ell_s$ and $j\tan\beta\ell_s$,
from Lesson 7's impedances.
::::

::::{frame} A Stub Starts at the Open or the Short and Stays on the Rim
:class: big-figure

:::{present}
<img src="../../viz/img/L13-rim.svg"
     alt="Smith chart read as admittance, with the rim highlighted and the susceptance values marked along it, positive on the upper half and negative on the lower half. The open, y = 0, is at the left end of the real axis, where the wavelengths toward generator scale reads 0, and a teal arrow leaves it clockwise into the upper half. The short, y infinite, is at the right end, where the scale reads 0.25 wavelength, and a purple arrow leaves it clockwise into the lower half."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A short and an open both have $\vert\Gamma\vert = 1$, so a stub stays on the rim, where $g = 0$ and the grid reads $jb$.
:::
:::{step} Lessons 11 and 12 located both starts, read as admittance. An open stub starts at $\class{q2}{y = 0}$, the left end, where the scale reads $\class{q2}{0}$.
:::
:::{step} A shorted stub starts at $\class{q1}{y = \infty}$, the right end, where the WTG scale reads $\class{q1}{0.25\lambda}$.
:::
:::{step} A longer stub turns clockwise. The open stub enters the upper half, where $b > 0$, and the shorted stub enters the lower half.
:class: result
:::
:::{takeaway}
Read as impedance, the two ends trade places. A shunt stub adds admittance, so we read the rim as $y$.
:::

A stub's load is a short or an open, so we first locate both. Lesson 10 put
the short circuit, $z = 0$, at the left end of the real axis, where
$\Gamma = -1$, and the open circuit, $z \to \infty$, at the right end, where
$\Gamma = +1$. A shunt stub adds admittance, and Lesson 11 reads admittance at
$-\Gamma$, the point opposite through the center. Lesson 11's frame "Where a
Shorted Stub and an Open Stub Start" and Lesson 12's "Where Shorted and Open
Stubs Start on the Chart" showed that on the admittance reading the two ends
trade places, and we use their result here:

| Stub | Starts at | Admittance there | WTG reading |
| :-- | :-- | :-- | :-- |
| Open | the left end of the real axis | $y = 0$ | $0$ |
| Shorted | the right end of the real axis | $y = \infty$ | $0.25\lambda$ |

Both have $\vert\Gamma\vert = 1$, and a lossless line does not change
$\vert\Gamma\vert$, so a stub's VSWR circle is the outer circle, where
$g = 0$, and every point a stub can reach is a pure susceptance on the rim.
The upper half of the rim is positive susceptance and the lower half is
negative. The directions agree with the last frame. A short open stub has
$y = j\tan\beta\ell$, a small positive susceptance, and its point leaves the
left end clockwise into the upper half. A short shorted stub has
$y = -j\cot\beta\ell$, a large negative susceptance, and its point leaves the
right end clockwise into the lower half.
::::

::::{frame} A Stub's Length Is Its Turn Around the Rim
:class: big-figure

:::{present}
<img src="../../viz/img/L13-stub-length.svg"
     alt="Smith chart read as admittance with the rim highlighted. The point +j1 is at the top of the rim, where the wavelengths toward generator scale reads 0.125 wavelength. A teal arc turns clockwise from the open at the left end, 0.125 wavelength, to that point. A purple arc turns clockwise from the short at the right end, through the bottom and the left end, 0.375 wavelength, to the same point."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A stub is a line, so its length is the clockwise turn from its start to the susceptance it adds.
$$\ell = \text{WTG}_{jb} - \text{WTG}_\text{start}$$
:::
:::{step} The figure's stub adds $+j1$, which reads $0.125\lambda$. An open stub starts at $0$, so the reading is its length.
$$\class{q2}{\ell_\text{open} = 0.125\lambda}$$
:::
:::{step} A shorted stub starts at $0.25\lambda$. A negative difference means the turn passed the left end, so we add $0.5\lambda$.
:class: result
$$\class{q1}{\ell_\text{short}} = 0.125\lambda - 0.25\lambda + 0.5\lambda = \class{q1}{0.375\lambda}$$
:::
:::{takeaway}
The two stubs for one susceptance always differ by $0.25\lambda$, because a quarter wavelength of line turns a short into an open.
:::

A stub is a line, so the chart finds its length the same way it finds any
length: we rotate toward the generator from the stub's load to the
susceptance we need, and the rotation is the length. On the admittance
reading, the wavelengths toward generator scale reads $0$ at the left end,
where the open stub starts, and $0.25\lambda$ at the right end, where the
shorted stub starts. We find the target susceptance $jb$ on the rim, where
the arc of that value ends, and read its WTG value. For an open stub that
reading is the length. For a shorted stub we subtract $0.25\lambda$, and add
$0.5\lambda$ when the result is negative, because the scale starts over at the
left end. The two answers for one susceptance always differ by $0.25\lambda$:
a quarter wavelength of line turns a short into an open.

The figure draws both turns for a stub that adds $+j1$, which sits at the top
of the rim and reads $0.125\lambda$. The open stub is $0.125\lambda$ long, and
the shorted stub is $0.125\lambda - 0.25\lambda + 0.5\lambda = 0.375\lambda$
long. The stub equations give the same lengths: $\tan\beta\ell = 1$ at
$\beta\ell = 45^\circ$, which is $45^\circ/360^\circ = 0.125$ of a wavelength,
and $-\cot\beta\ell = 1$ at $\beta\ell = 135^\circ$, which is $0.375$ of a
wavelength.
::::

::::{frame} Three Steps Design the Tuner on the Chart
:class: compare

:::{step} We plot $y_L$ opposite $z_L$ and draw its VSWR circle.
<img src="../../viz/img/L13-proc-load.svg"
     alt="Smith chart read as admittance. The load admittance y L sits opposite the load impedance z L, through the center, on a dashed VSWR circle.">
:::
:::{step} We turn toward the generator to the $g = 1$ circle, where $y = 1 \pm jb$, and read $\class{q1}{d}$.
<img src="../../viz/img/L13-proc-line.svg"
     alt="The same chart with the g = 1 circle highlighted. A purple arc, d, turns clockwise along the VSWR circle from y L to the point 1 + jb on the g = 1 circle. An open dot marks the other crossing, 1 - jb.">
:::
:::{step} The stub must add $\mp jb$. We turn around the rim from the short or the open to it and read $\class{q2}{\ell}$.
<img src="../../viz/img/L13-proc-stub.svg"
     alt="Smith chart read as admittance with the rim highlighted. A teal arc, l, turns clockwise around the rim from the short at the right end to the point -jb in the lower half. A hollow dot marks the open at the left end.">
:::
:::{takeaway}
The VSWR circle crosses $g = 1$ twice, and the stub can end in a short or an open. The constraint we are designing to picks among the four.
:::

The procedure is Lesson 12's shunt procedure with the capacitor or inductor
replaced by a stub. The first two steps fix $d$ and leave $y = 1 \pm jb$. The
stub must add the opposite susceptance, which puts $y$ at the center. The
third step finds the stub length on the outer circle. The VSWR circle crosses
the $g = 1$ circle twice and the stub can end in a short or an open, so the
design has four versions, and we choose among them by the constraint we are
designing to. The three charts draw the steps for one load, the upper
crossing, and a shorted stub. The stub equations check each chart reading.

1. Plot $y_L$ at $-\Gamma_L$ and draw its VSWR circle.
2. Rotate toward the generator to $g = 1$, where $y = 1 \pm jb$, and read $d$.
3. The stub must add $\mp jb$. Rotate around the rim from the short or the
   open to $\mp jb$ and read $\ell$.
::::

::::{frame} Worked Example: The Line Turns the Load to g = 1
:class: big-figure

:::{present}
<img src="../../viz/img/L13-line.svg"
     alt="The right two thirds of the Smith chart, enlarged and read as admittance. The load admittance y L sits opposite the load impedance z L, through the center, on a dashed VSWR circle. A short purple arc, d, turns clockwise from y L to 1 - j0.585 on the g = 1 circle, and a teal path labeled stub runs up that circle to the center. An open dot marks the other crossing, 1 + j0.585."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 12's load, $33.9 + j17.9\ \Omega$ on $50\ \Omega$, has $y_L$ at $0.281\angle -60.1^\circ$, which reads $0.3334\lambda$.
$$y_L = 1.153 - j0.609$$
:::
:::{step} Turning toward the generator, we reach the lower crossing of $g = 1$ first. It reads $0.3524\lambda$.
$$\class{q1}{d} = 0.3524\lambda - 0.3334\lambda = \class{q1}{0.0189\lambda}$$
:::
:::{step} There the grid reads $y = 1 - j0.585$, so the stub must add $\class{q2}{+j0.585}$ to reach the center.
:class: result
$$\left(1 - j0.585\right) + \class{q2}{j0.585} = 1$$
:::
:::{takeaway}
This is Lesson 12's shunt match, with a stub of $+j0.585$ in place of the $1.86$ pF capacitor.
:::

Lesson 12's load has $\Gamma_L = 0.281\angle 119.9^\circ$, so $y_L$ sits at
$0.281\angle -60.1^\circ$, where the grid reads $y_L = 1.153 - j0.609$ and
the WTG scale reads $0.3334\lambda$. The figure enlarges the right two thirds
of the chart. Rotating $d = 0.0189\lambda$ toward the generator reaches the
lower crossing of the $g = 1$ circle, where $y = 1 - j0.585$. The stub must
add $+j0.585$. Up to here the design is Lesson 12's shunt match, which
canceled the same susceptance with a $1.86$ pF capacitor.
::::

::::{frame} Worked Example: The Stub Turns Around the Rim to +j0.585
:class: big-figure

:::{present}
<img src="../../viz/img/L13-stub-first.svg"
     alt="Smith chart read as admittance with the rim highlighted. The arc of susceptance 0.585 runs out to the rim at the point +j0.585, in the upper left, where the wavelengths toward generator scale reads 0.084 wavelength. A teal arc turns clockwise from the open at the left end, 0.084 wavelength, to that point. A purple arc turns clockwise from the short at the right end, through the bottom and the left end, 0.334 wavelength, to the same point."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We follow the arc of $b = 0.585$ out to the rim. The point $+j0.585$ reads $0.084\lambda$ on the WTG scale.
:::
:::{step} An open stub starts at $0$, so its length is the reading.
$$\class{q2}{\ell_\text{open} = 0.084\lambda}$$
:::
:::{step} A shorted stub starts at $0.25\lambda$. The difference is negative, so we add $0.5\lambda$.
:class: result
$$\class{q1}{\ell_\text{short}} = 0.084\lambda - 0.25\lambda + 0.5\lambda = \class{q1}{0.334\lambda}$$
:::
:::{takeaway}
The stub equations agree: $\tan\beta\ell = 0.585$ at $30.3^\circ$, and $-\cot\beta\ell = 0.585$ at $120.3^\circ$.
:::

:::{admonition} Worked example — 33.9 + j17.9 Ω with a stub
:class: tip
The line of the last frame, $d = 0.0189\lambda$, leaves $y = 1 - j0.585$, and
the stub must add $+j0.585$. The stub equations give its length:

$$\begin{aligned} \text{short: } -\cot\beta\ell &= 0.585, & \beta\ell &= 180^\circ - 59.7^\circ = 120.3^\circ, & \ell &= 0.334\lambda \\ \text{open: } \tan\beta\ell &= 0.585, & \beta\ell &= 30.3^\circ, & \ell &= 0.0842\lambda \end{aligned}$$

On the chart, the $+j0.585$ point on the rim reads $0.084\lambda$ on the WTG
scale. The open stub starts at $0$, so $\ell = 0.084\lambda$. The shorted stub
starts at $0.25\lambda$, so
$\ell = 0.084\lambda - 0.25\lambda + 0.5\lambda = 0.334\lambda$. Both agree
with the algebra, and with Lesson 9, which found the same two stubs. At 1 GHz
on a cable
with $v_p = 2\times10^{8}\ \text{m/s}$, $\lambda = 20\ \text{cm}$: $d = 3.78$ mm,
and the stub is $16.8$ mm open or $66.8$ mm shorted.
:::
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

A stub is a line with a short or open load, so the explorer can model it.
It opens on a short, $R_L = 0$ and $X_L = 0$, rotated $0.334\lambda$: the
admittance readout gives $y_{in} \approx +j0.58$, the shorted stub of the
worked example. Drag $d$ back to zero and forward again: the admittance point
starts at the right edge and sweeps clockwise around the outer circle through
every susceptance. Then set $33.9 + j17.9\ \Omega$ and $d = 0.0189\lambda$ to
see the point the stub cancels.
::::

::::{frame} The Second Crossing Needs More Line and a Stub of −j0.585
:class: big-figure

:::{present}
<img src="../../viz/img/L13-stub-second.svg"
     alt="Smith chart read as admittance. Near the center, a navy arc turns clockwise along the dashed VSWR circle from the load admittance y L, 0.3142 wavelength, to 1 + j0.585 on the g = 1 circle. On the rim, the arc of susceptance -0.585 ends at the point -j0.585, in the lower left, where the wavelengths toward generator scale reads 0.416 wavelength. A purple arc turns clockwise from the short at the right end, 0.166 wavelength, to that point, and a teal arc turns clockwise from the open at the left end, over the top, 0.416 wavelength, to the same point."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We keep turning to the upper crossing, $y = 1 + j0.585$, which reads $0.1476\lambda$.
$$d = 0.1476\lambda - 0.3334\lambda + 0.5\lambda = 0.3142\lambda$$
:::
:::{step} The stub must now add $-j0.585$, which reads $0.416\lambda$ on the rim. That reading is the open stub's length.
$$\class{q2}{\ell_\text{open} = 0.416\lambda}$$
:::
:::{step} The shorted stub starts at $0.25\lambda$, so it is a quarter wavelength shorter.
:class: result
$$\class{q1}{\ell_\text{short}} = 0.416\lambda - 0.25\lambda = \class{q1}{0.166\lambda}$$
:::
:::{takeaway}
A negative susceptance is inductive, and a shorted stub shorter than $\lambda/4$ supplies it: $\cot\beta\ell = 0.585$ at $59.7^\circ$.
:::

The VSWR circle crosses $g = 1$ twice, so the tuner has a second design. We
continue past the first crossing to the upper one, $y = 1 + j0.585$, which
reads $0.1476\lambda$. The reading is less than the load's, so the turn has
passed the left end and we add $0.5\lambda$: $d = 0.3142\lambda$. The second
crossing needs a longer line from the load and a stub of negative
susceptance, which is inductive. A shorted stub less than $\lambda/4$ long
supplies it, so the second design pairs a long $d$ with a short shorted stub.
On the chart, $-j0.585$ reads $0.416\lambda$ on the WTG scale: the open stub
is $0.416\lambda$ long, and the shorted stub is
$0.416\lambda - 0.25\lambda = 0.166\lambda$. The stub equations agree:

$$\begin{aligned} \text{short: } \cot\beta\ell &= 0.585, & \beta\ell &= 59.7^\circ, & \ell &= 0.166\lambda \\ \text{open: } \tan\beta\ell &= -0.585, & \beta\ell &= 180^\circ - 30.3^\circ = 149.7^\circ, & \ell &= 0.416\lambda \end{aligned}$$
::::

::::{frame} The Design Constraint Picks the Stub
:class: figure-first

:::{present}
<img src="../../viz/img/L13-designs.svg"
     alt="Line length and stub length of the four designs, in wavelengths. Solution 1 with an open stub: 0.0189 wavelength of line and a 0.084 wavelength stub. Solution 1 with a shorted stub: 0.0189 and 0.334. Solution 2 with a shorted stub: 0.3142 and 0.166. Solution 2 with an open stub: 0.3142 and 0.416."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For the shortest line, we take solution 1, with $\class{q1}{0.0189\lambda}$ between the load and the stub.
:::
:::{step} For the shortest stub, we take solution 1's open stub, $\class{q2}{0.084\lambda}$. If the design requires a shorted stub, the shortest is solution 2's, $\class{q2}{0.166\lambda}$.
:::
:::{step} Coax uses shorted stubs, because an open end radiates. Microstrip uses open stubs, because a short needs a via to ground.
:::
:::{takeaway}
All four designs match the load. We choose by whichever constraint we are designing to, such as the shortest line length or the shortest stub length.
:::

Two crossings and two kinds of stub give four designs, and all four produce
the same match at the design frequency. We choose by whichever constraint we
are designing to. If the constraint is the shortest line between the load and
the stub, the design is solution 1, at $0.0189\lambda$. If the constraint is
the shortest stub, the design is the $0.084\lambda$ open stub, which also
belongs to solution 1. The two constraints can disagree: when the design
requires a shorted stub, the shortest line still belongs to solution 1, with a
$0.334\lambda$ stub, but the shortest stub is the $0.166\lambda$ stub of
solution 2, which needs $0.3142\lambda$ of line.

The constraints come from how the stub is built and how it behaves off
frequency. A stub's susceptance changes with frequency faster the longer it
is, and so does the rotation along the line, so shorter lengths keep the
match over a wider band; here that is solution 1 with the $0.084\lambda$ open
stub. Solution 2 has more line in total than that design, so it gives the
narrower bandwidth of the two. Construction can override that. An open end of
a coaxial line is not a clean open, because fields fringe past the end and
some power radiates, so coaxial tuners use shorted stubs, and solution 2's
$0.166\lambda$ stub can suit one. On a circuit board an open stub is just an
etched trace, while a short needs a via through the board.
::::

::::{frame} Example Problem: The Shortest Open Stub
:::{present}
A load $Z_L = 25 - j50\ \Omega$ terminates a $50\ \Omega$ microstrip line. Design a single-stub tuner with an **open** shunt stub, as short as possible.

- Find $d$ and $\ell$.
:::

:::{admonition} Example problem — solution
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

<img src="../../viz/img/L13-example.svg"
     alt="Smith chart read as admittance. The load impedance z L is in the lower half and the load admittance y L is opposite it, in the upper half, on a dashed VSWR circle. The circle crosses the g = 1 circle at 1 + j1.58 and 1 - j1.58. Rays from y L and from the two crossings reach the rim at 0.115, 0.178, and 0.322 wavelengths on the wavelengths toward generator scale."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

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
| Two solutions | Two crossings of $g = 1$ | choose by the constraint we are designing to; the shorter total line has the wider band |
| Short or open | Built as the medium allows | coax shorted, microstrip open |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L13_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L13_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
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
