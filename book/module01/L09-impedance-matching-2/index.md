---
frame_view: true
---

# L9 - Impedance Matching II

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Impedance Matching II</h1>

<div class="title-rule"></div>

Today we match a load with a parallel component, and then with a stub of line.

Module 1: Foundations · Lesson 9

<div class="title-hero"><img src="../../viz/img/L09-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 3">
  <li>I can use the transmission line equation to match a load to a source using a length of transmission line.</li>
</ol>

:::{depth}
Lesson 8 matched a complex load with a length of line and one series
component. A series component has to cut into the line, which is awkward in a
coaxial cable. Today we put the component across the line instead, in parallel.
Parallel elements add as admittances, so we redo the Lesson 8 derivation with
admittance in place of impedance. Then we replace the component with a shorted
or open stub, so the whole matching network is made of transmission line. We
keep the same load as Lesson 8, $33.9 + j17.9\ \Omega$ at 1 GHz, so we can
compare the two designs directly.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 8: series matching**

$$\begin{aligned} z &= \frac{1 + \Gamma}{1 - \Gamma} \\ x &= \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}} \\ d &= \frac{\theta_\Gamma - \theta_d}{720^\circ}\ \lambda \end{aligned}$$
:::

Lesson 8 moved a distance $d$ from the load to a point where the normalized
impedance is $z = 1 + jx$, then canceled $jx$ with a series capacitor or
inductor. The reactance $x$ came from the magnitude of $\Gamma$, which does not
change along a lossless line, and the distance came from how far the phase of
$\Gamma$ has to rotate. For the $33.9 + j17.9\ \Omega$ load, the two answers were
a $5.44$ pF capacitor at $0.064\lambda$ and a $4.65$ nH inductor at
$0.269\lambda$.
::::

::::{frame} Parallel Elements Add as Admittances
:::{present}
<img src="../../viz/img/L09-parallel.svg"
     alt="A line of characteristic impedance Z0 with two elements connected across it, one with normalized admittance y1 and one with y2. Looking in from the line, the admittance is y1 plus y2."
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **normalized admittance** $y$ is the reciprocal of the normalized impedance, with conductance $g$ and susceptance $b$.
$$y = \frac{1}{z} = g + jb, \qquad Y = \frac{y}{Z_0}$$
:::
:::{step} Elements in parallel share one voltage and their currents add, so their admittances add.
$$y = \class{q1}{y_1} + \class{q2}{y_2}$$
:::
:::{step} We substitute $z = 1/y$ into the reflection coefficient of Lesson 8 and multiply the numerator and denominator by $y$.
:class: result
$$\Gamma = \frac{z - 1}{z + 1} = \frac{1/y - 1}{1/y + 1} = \frac{1 - y}{1 + y}$$
:::
:::{takeaway}
A match is still $y = 1$. A component across the line adds its admittance to the line's, so we design a parallel match in admittance.
:::

The **normalized admittance** $y$ is the reciprocal of the normalized impedance.
Its real part $g$ is the normalized conductance and its imaginary part $b$ is
the normalized susceptance. Two elements connected across the same pair of
conductors have the same voltage, and the current into the pair is the sum of
the two currents, so the admittance of the pair is $y_1 + y_2$, as the figure
shows. Impedances add the same way for elements in series, and that is why
admittance is the natural variable for a parallel component.

We substitute $z = 1/y$ into the reflection coefficient and multiply the
numerator and denominator by $y$, which gives $\Gamma$ in terms of $y$. The
result has the same form as before with the sign of the numerator flipped. A
match is still $y = 1$.
::::

::::{frame} A Parallel Element Cancels the Leftover Susceptance
:class: figure-first

:::{present}
<img src="../../viz/img/L09-shunt-match.svg"
     alt="A line of characteristic impedance Z0 ends in the load Z L. At a distance d from the load, where the normalized admittance looking toward the load is 1 plus jb, an element of susceptance minus jb connects across the line. Looking toward the load from the source side of the element, the admittance is 1."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We move a distance $\class{q1}{d}$ from the load, to a point where the conductance is $g = 1$.
$$y = 1 + jb$$
:::
:::{step} We connect an element with susceptance $\class{q2}{-jb}$ across the line at that point.
$$y = \left(1 + jb\right) + \class{q2}{\left(-jb\right)} = 1$$
:::
:::{step} The conductance passes through $g = 1$ twice in every half wavelength, so two distances work, each with its own $b$.
:::
:::{takeaway}
The design has the two unknowns of Lesson 8: the distance $d$, and the susceptance $b$ in place of the reactance $x$.
:::

The design follows Lesson 8 step for step. Moving away from the load rotates
$\Gamma$, and the normalized conductance passes through $g = 1$ twice in every
half wavelength. At either point the admittance is $y = 1 + jb$. A component
connected across the line at that point adds its own admittance, so a
susceptance of $-jb$ leaves $y = 1$, and the source sees $Z_0$. The next two
frames find the two unknowns, $b$ and $d$.
::::

::::{frame} The Magnitude of Γ Sets the Susceptance
:class: chain

:::{step} At the matching point we substitute $y = 1 + jb$ into the admittance form of $\Gamma$.
$$\Gamma = \frac{1 - (1 + jb)}{1 + (1 + jb)} = \frac{-jb}{2 + jb}$$
:::
:::{step} The magnitude of a quotient is the quotient of the magnitudes, and the magnitude of $-jb$ is $\vert b\vert$.
$$\vert\Gamma\vert^2 = \frac{b^2}{4 + b^2}$$
:::
:::{step} We multiply through by $4 + b^2$ and collect the terms in $b^2$.
$$b^2\left(1 - \vert\Gamma\vert^2\right) = 4\vert\Gamma\vert^2$$
:::
:::{step} The square root has two signs, one for each matching point.
:class: result
$$b = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}$$
:::
:::{takeaway}
$\vert\Gamma\vert$ does not change along a lossless line, so the load alone sets $b$, and $b$ has the same size as the reactance $x$ of Lesson 8.
:::

We substitute $y = 1 + jb$ into the admittance form of the reflection
coefficient. The magnitude of $-jb$ is $\vert b\vert$, the same as the magnitude
of $jx$ in Lesson 8, so the magnitude equation is identical with $b$ in place of
$x$. Since $\vert\Gamma\vert$ does not change along the line, we solve for $b$ exactly
as before: we multiply both sides by $4 + b^2$, collect the terms in $b^2$, and
take the square root. For the same load, the susceptance at the parallel
matching points has the same size as the reactance at the series matching
points.
::::

::::{frame} The Phase of Γ Sets the Distance
:::{present}
<img src="../../viz/img/L09-rotation.svg"
     alt="The complex plane of Gamma with a circle of constant magnitude. The load sits on the circle at the angle theta Gamma, in the second quadrant. An arc labeled 2 beta d runs clockwise along the circle from the load to the matching point, where y is 1 plus jb, at the angle theta d below the real axis."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For $b > 0$ the numerator $-jb$ sits at $-90^\circ$ and the denominator at $\tan^{-1}(b/2)$. For $b < 0$ every angle changes sign.
$$\class{q2}{\theta_d} = \angle\frac{-jb}{2 + jb} = \mp\left(90^\circ + \tan^{-1}\frac{\vert b\vert}{2}\right)$$
:::
:::{step} Moving a distance $d$ rotates the phase of the load by $-2\beta d$, and we set the rotated phase equal to $\theta_d$.
$$\theta_\Gamma - \class{q1}{2\beta d} = \class{q2}{\theta_d}$$
:::
:::{step} The rotation $2\beta d$ is $720^\circ$ for every wavelength of $d$.
:class: result
$$d = \frac{\theta_\Gamma - \theta_d}{720^\circ}\ \lambda$$
:::
:::{takeaway}
The upper sign is for $b > 0$. Add $360^\circ$ if $\theta_\Gamma - \theta_d$ is negative.
:::

The angles differ from Lesson 8 because of the minus sign. For $b > 0$ the
numerator $-jb$ sits at $-90^\circ$ and the denominator at
$\tan^{-1}(b/2)$, so the angle of the quotient is
$-90^\circ - \tan^{-1}(b/2)$. For $b < 0$ every angle changes sign. The rest of
the derivation follows Lesson 8: moving a distance $d$ rotates the load's phase by
$-2\beta d$, so we set $\theta_\Gamma - 2\beta d = \theta_d$ and solve for $d$,
at $720^\circ$ of rotation per wavelength.

The figure draws the case $b > 0$ in the plane of $\Gamma$. The load and the
matching point lie on one circle, because $\vert\Gamma\vert$ does not change
along the line. Moving toward the source turns $\Gamma$ clockwise, so the
rotation $2\beta d$ runs clockwise from the load's phase $\theta_\Gamma$ to
the matching phase $\theta_d$, which is negative here.
::::

::::{frame} Worked Example: The Load Sets b and θd
:::{present}
<img src="../../viz/img/L09-load.svg"
     alt="The reflection coefficient of the load in the complex plane: an arrow of length 0.281 at an angle of 119.9 degrees from the real axis"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 8 found the reflection coefficient of the $33.9 + j17.9\ \Omega$ load on a $50\ \Omega$ line.
$$\Gamma = \class{q1}{0.281}\angle\class{q2}{119.9^\circ}$$
:::
:::{step} The magnitude sets the susceptance at the two matching points.
$$b = \pm\frac{2 \times \class{q1}{0.281}}{\sqrt{1 - \class{q1}{0.281}^2}} = \pm 0.585$$
:::
:::{step} The susceptance sets the phase at the matching points, with $\tan^{-1}(0.585/2) = 16.3^\circ$.
:class: result
$$\theta_d = \mp\left(90^\circ + 16.3^\circ\right) = \mp 106.3^\circ$$
:::
:::{takeaway}
Solution 1 is $b = -0.585$ at $\theta_d = +106.3^\circ$. Solution 2 is $b = +0.585$ at $\theta_d = -106.3^\circ$.
:::

The load and its reflection coefficient are the ones from Lesson 8, so
$\vert b\vert = 0.585$, the size of the reactance $x$ there. With
$\tan^{-1}(0.585/2) = 16.3^\circ$, the phase at the matching points is
$\mp 106.3^\circ$. The upper sign belongs to $b > 0$, so the matching point with
$b = +0.585$ has the phase $-106.3^\circ$, and the one with $b = -0.585$ has
$+106.3^\circ$. We number the solutions by distance from the load, and the next
frame shows that the second of these is the nearer one.
::::

::::{frame} Worked Example: Two Matching Points
:class: compare

:::{step} Solution 1 has $y = 1 - j0.585$, so the phase rotates from $119.9^\circ$ to $+106.3^\circ$.
<img src="../../viz/img/L09-sol1.svg"
     alt="Solution 1 in the complex plane of Gamma: a short clockwise arc of 13.6 degrees, from the load at 119.9 degrees to the matching point at 106.3 degrees">

$$d = \frac{\class{q1}{13.6^\circ}}{720^\circ}\ \lambda = 0.019\lambda$$
:::
:::{step} Solution 2 has $y = 1 + j0.585$, so the phase rotates from $119.9^\circ$ to $-106.3^\circ$.
<img src="../../viz/img/L09-sol2.svg"
     alt="Solution 2 in the complex plane of Gamma: a long clockwise arc of 226.2 degrees, from the load at 119.9 degrees to the matching point at minus 106.3 degrees">

$$d = \frac{\class{q1}{226.2^\circ}}{720^\circ}\ \lambda = 0.314\lambda$$
:::
:::{takeaway}
In RG-58 at 1 GHz, where $\lambda = 20$ cm, the two distances are $0.38$ cm and $6.28$ cm.
:::

For $b = -0.585$
the matching phase is $+106.3^\circ$, and the load's phase must rotate from
$119.9^\circ$ down to $106.3^\circ$, which takes only $13.6/720 = 0.019\lambda$.
For $b = +0.585$ the matching phase is $-106.3^\circ$, a rotation of
$226.2^\circ$, which takes $0.314\lambda$. In RG-58 at 1 GHz these distances are
0.38 cm and 6.28 cm.

| Solution | $y$ at the point | $\theta_d$ | $2\beta d$ | $d$ |
| :-- | :-- | :-- | :-- | :-- |
| 1 | $1 - j0.585$ | $+106.3^\circ$ | $13.6^\circ$ | $0.019\lambda$ |
| 2 | $1 + j0.585$ | $-106.3^\circ$ | $226.2^\circ$ | $0.314\lambda$ |
::::

::::{frame} Worked Example: Shunt Components
:class: figure-first

:::{present}
<img src="../../viz/img/L09-shunt-designs.svg"
     alt="The two designs drawn to one scale. Solution 1 is a 1.86 picofarad capacitor across the line 0.019 wavelengths from the load. Solution 2 is a 13.6 nanohenry inductor across the line 0.314 wavelengths from the load."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We divide $b$ by $Z_0$ to find the susceptance to cancel, in siemens.
$$\frac{\vert b\vert}{Z_0} = \frac{0.585}{50\ \Omega} = 11.7\ \text{mS}$$
:::
:::{step} Solution 1 has $-j11.7$ mS at its point, so it needs a capacitor, whose admittance is $j\omega C$.
$$\begin{aligned} \omega C &= 11.7\ \text{mS} \\ C &= \class{q2}{1.86\ \text{pF}} \end{aligned}$$
:::
:::{step} Solution 2 has $+j11.7$ mS, so it needs an inductor, whose admittance is $-j/\omega L$.
$$\begin{aligned} \frac{1}{\omega L} &= 11.7\ \text{mS} \\ L &= \class{q2}{13.6\ \text{nH}} \end{aligned}$$
:::

The susceptance to cancel is $b/Z_0 = 0.585/50 = 11.7$ mS. Solution 1 has
$-j11.7$ mS at its matching point, so it needs a parallel element with
$+j11.7$ mS. A capacitor has admittance $j\omega C$:

$$\omega C = 11.7\ \text{mS} \quad\Longrightarrow\quad C = \frac{0.0117}{2\pi \times 10^9} = 1.86\ \text{pF}$$

Solution 2 has $+j11.7$ mS, so it needs an inductor, whose admittance is
$\frac{1}{j\omega L} = -\frac{j}{\omega L}$. Setting $\frac{1}{\omega L} = 11.7$
mS gives $L = 13.6$ nH. The figure draws both designs with the distance $d$ to
one scale: the capacitor sits almost at the load, and the inductor sits about
a third of a wavelength away.

| Solution | Cancel | Component at 1 GHz |
| :-- | :-- | :-- |
| 1 | $-j11.7$ mS | capacitor, $1.86$ pF |
| 2 | $+j11.7$ mS | inductor, $13.6$ nH |
::::

::::{frame} A Stub Is a Susceptance Made of Line
:class: compare

:::{step} Lesson 7 gave the input impedance of a shorted stub. Its admittance is $y = Z_0/Z_\text{in}$, with $1/j = -j$.
<img src="../../viz/img/L09-stub-short.svg"
     alt="A shorted stub: two conductors of length l s joined by a short at the far end, with the admittance y seen at the open end">

$$\begin{aligned} Z_\text{in} &= jZ_0\tan\beta\ell_s \\ y &= \class{q1}{-j\cot\beta\ell_s} \end{aligned}$$
:::
:::{step} The open stub of Lesson 7 inverts the same way, and its admittance is a tangent.
<img src="../../viz/img/L09-stub-open.svg"
     alt="An open stub: two conductors of length l s left open at the far end, with the admittance y seen at the near end">

$$\begin{aligned} Z_\text{in} &= -jZ_0\cot\beta\ell_s \\ y &= \class{q2}{j\tan\beta\ell_s} \end{aligned}$$
:::
:::{takeaway}
A stub of the same line, cut to the length $\ell_s$ and connected across the line at the matching point, supplies the canceling susceptance with no lumped component.
:::

Lesson 7 showed that a shorted or open stub has a purely reactive input
impedance, so its admittance is purely susceptive. We take the reciprocal of
each input impedance and multiply by $Z_0$ to normalize it, using
$\frac{1}{j} = -j$ and $\frac{1}{\tan} = \cot$. A stub of the same line, cut to
the right length $\ell_s$ and connected across the line at the matching point,
supplies the canceling susceptance with no lumped component at all.
::::

::::{frame} Worked Example: Four Stub Lengths
:::{present}
<img src="../../viz/img/L09-stub-b.svg"
     alt="Normalized stub susceptance against stub length from zero to half a wavelength. The shorted stub follows minus cotangent and the open stub follows tangent. A susceptance of plus 0.585 comes from an open stub of 0.084 wavelengths or a shorted stub of 0.334 wavelengths; minus 0.585 comes from a shorted stub of 0.166 wavelengths or an open stub of 0.416 wavelengths."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A shorted stub has $b_s = \class{q1}{-\cot\beta\ell_s}$ and an open stub $b_s = \class{q2}{\tan\beta\ell_s}$. Each reaches every susceptance in under half a wavelength.
:::
:::{step} Solution 1 needs $b_s = +0.585$, which an open stub gives at $30.3^\circ$. A stub's length is one-way, so we divide by $360^\circ$, not $720^\circ$.
$$\ell_s = \frac{30.3^\circ}{360^\circ}\ \lambda = \class{q2}{0.084\lambda}$$
:::
:::{step} A shorted stub gives $+0.585$ when $\cot\beta\ell_s = -0.585$, which first happens at $120.3^\circ$.
$$\ell_s = \frac{120.3^\circ}{360^\circ}\ \lambda = \class{q1}{0.334\lambda}$$
:::
:::{step} Solution 2 needs $b_s = -0.585$: a shorted stub at $59.7^\circ$, or an open stub at $149.7^\circ$.
:class: result
$$\ell_s = \class{q1}{0.166\lambda} \qquad \text{or} \qquad \ell_s = \class{q2}{0.416\lambda}$$
:::

The figure plots the susceptance of each stub against its length. Both curves
run from $-\infty$ to $+\infty$, so every susceptance is available from a stub
shorter than half a wavelength. The dashed lines mark the two susceptances this
design needs, and each line crosses each curve once.

Solution 1 needs a stub with normalized susceptance $b_s = +0.585$. An open stub
gives it when $\tan\beta\ell_s = 0.585$, so $\beta\ell_s = 30.3^\circ$ and
$\ell_s = 30.3/360 = 0.084\lambda$. A shorted stub gives it when
$\cot\beta\ell_s = -0.585$, which first happens at $\beta\ell_s = 120.3^\circ$.
Solution 2 needs $b_s = -0.585$: a shorted stub at $59.7^\circ$, or an open
stub at $149.7^\circ$. A stub's length is a one-way trip, so it is $360^\circ$
per wavelength, not $720^\circ$.

| Solution | Stub must give | Shorted: $\cot\beta\ell_s = -b_s$ | Open: $\tan\beta\ell_s = b_s$ |
| :-- | :-- | :-- | :-- |
| 1 | $b_s = +0.585$ | $0.334\lambda$ (6.68 cm) | $0.084\lambda$ (1.68 cm) |
| 2 | $b_s = -0.585$ | $0.166\lambda$ (3.32 cm) | $0.416\lambda$ (8.32 cm) |
::::

::::{frame} Checking the Design
:class: viz-frame

:::{present}
<iframe src="../../viz/input-impedance.html"
        width="100%" height="497"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Normalized input conductance and susceptance of a terminated 50 ohm line against distance from the load"
        data-autosize>
</iframe>
:::

Select the $33.9 + j17.9\ \Omega$ preset and turn on Admittance. The green dots
now mark where the input conductance equals $1/Z_0 = 20$ mS, at $0.019\lambda$
and $0.314\lambda$. Move the cursor to $0.019\lambda$: the input admittance reads
$20.0 - j11.7$ mS, which the $1.86$ pF capacitor or the open stub cancels. Then
select the Short preset, turn Admittance on, and move the cursor to
$0.334\lambda$ to see the shorted stub for solution 1 supply $+j11.7$ mS.
::::

::::{frame} The Design Constraint Picks the Solution
:class: figure-first

:::{present}
<img src="../../viz/img/L09-designs.svg"
     alt="Line length and stub length of the four stub designs in RG-58 at 1 GHz. Solution 1 with an open stub: 0.38 cm of line and a 1.68 cm stub. Solution 1 with a shorted stub: 0.38 cm and 6.68 cm. Solution 2 with a shorted stub: 6.28 cm and 3.32 cm. Solution 2 with an open stub: 6.28 cm and 8.32 cm."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A design for the shortest line uses solution 1, whose matching point is $\class{q1}{0.38\ \text{cm}}$ from the load.
:::
:::{step} A design for the shortest stub uses the $\class{q2}{1.68\ \text{cm}}$ open stub. If the design requires a shorted stub, it uses solution 2, at $\class{q2}{3.32\ \text{cm}}$.
:::
:::{step} An open stub radiates from its open end at high frequency. A shorted stub puts a DC short across the line.
:::
:::{takeaway}
A load has two matching points and two kinds of stub. We choose among the four designs by the constraint we are designing to: shortest line or shortest stub.
:::

All four designs match the load exactly at 1 GHz, so the match itself does not
choose between them. We choose by the constraint we are designing to. If the
constraint is the shortest line, the design is solution 1, with $0.38$ cm
between the stub and the load. If the constraint is the shortest stub, the
design is the $1.68$ cm open stub, which also belongs to solution 1. The two
constraints can disagree: when the design requires a shorted stub, the shortest line
still belongs to solution 1, with a $6.68$ cm stub, but the shortest stub is
the $3.32$ cm stub of solution 2, which needs $6.28$ cm of line.

The kind of stub is a constraint of its own. The open end of a stub is not a
perfect open circuit; it radiates a little and has fringing capacitance, so at
high frequency a shorted stub often behaves more predictably. A shorted stub also
puts a DC short across the line, which is harmless for a signal path but
matters when the line carries bias current to an amplifier. Shorter lengths
usually hold the match over a wider band, for the same reason as in Lesson 8.
::::

::::{frame} The Procedure
:::{present}
<img src="../../viz/img/L09-stub-match.svg"
     alt="A shorted stub of length l s connects across the line at a distance d from the load, at the point where the normalized admittance looking toward the load is 1 plus jb"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We normalize the load as an admittance and find its reflection coefficient.
$$y_L = \frac{Z_0}{Z_L}, \qquad \Gamma = \frac{1 - y_L}{1 + y_L}$$
:::
:::{step} We find the susceptance $b$ and the phase $\theta_d$ at the two matching points.
$$b = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}$$
:::
:::{step} We find the distance from the load to each matching point.
$$\class{q1}{d} = \frac{\theta_\Gamma - \theta_d}{720^\circ}\ \lambda$$
:::
:::{step} We cancel $jb$ with a parallel component, or with a stub of length $\class{q2}{\ell_s}$.
:class: result
$$-\cot\beta\class{q2}{\ell_s} = -b \qquad \text{or} \qquad \tan\beta\class{q2}{\ell_s} = -b$$
:::

These steps match any load with one parallel element, and they differ from the
series procedure only in the angle $\theta_d$ and in what the last step adds.
The reflection coefficient can be found from either $z_L$ or $y_L$; the two
forms give the same $\Gamma$. The figure shows the finished network with a
shorted stub: the distance $d$ runs from the load to the stub, and the stub's
length $\ell_s$ sets its susceptance to $-b$. Lessons 10 through 13 do this
design on the Smith chart, where finding $d$ becomes a rotation on a circle and
finding the stub length becomes reading a second point off the chart's edge.
::::

::::{frame} Example Problem: A Shorted-Stub Match
:::{present}
$Z_L = 100 + j50\ \Omega$ terminates a $50\ \Omega$ line at $1$ GHz, where $\lambda = 20$ cm.

- Match it with a shorted stub, using the shortest stub.
- Find $d$ and $\ell_s$ in centimeters.
:::

:::{admonition} Example problem — solution
:class: tip
We follow the procedure. The normalized load is $z_L = 2 + j1$, so its
normalized admittance is

$$y_L = \frac{1}{2 + j1} = \frac{2 - j1}{2^2 + 1^2} = 0.4 - j0.2$$

and the reflection coefficient is

$$\Gamma = \frac{1 - y_L}{1 + y_L} = \frac{0.6 + j0.2}{1.4 - j0.2} = \frac{(0.6 + j0.2)(1.4 + j0.2)}{1.4^2 + 0.2^2} = \frac{0.8 + j0.4}{2.0} = 0.4 + j0.2$$

In polar form,

$$\begin{aligned} \vert\Gamma\vert &= \sqrt{0.4^2 + 0.2^2} = 0.447 \\ \theta_\Gamma &= \tan^{-1}\frac{0.2}{0.4} = 26.6^\circ \end{aligned}$$

The susceptance and the phase at the matching points are

$$\begin{aligned} b &= \pm\frac{2 \times 0.447}{\sqrt{1 - 0.447^2}} = \pm 1.0 \\ \theta_d &= \mp\left(90^\circ + \tan^{-1}\frac{1.0}{2}\right) = \mp\left(90^\circ + 26.6^\circ\right) = \mp 116.6^\circ \end{aligned}$$

For $b = +1.0$ the matching phase is $-116.6^\circ$:

$$d_1 = \frac{26.6^\circ + 116.6^\circ}{720^\circ}\ \lambda = \frac{143.1^\circ}{720^\circ}\ \lambda = 0.199\lambda$$

For $b = -1.0$ the matching phase is $+116.6^\circ$. The difference
$26.6^\circ - 116.6^\circ = -90^\circ$ is negative, so we add $360^\circ$:

$$d_2 = \frac{-90^\circ + 360^\circ}{720^\circ}\ \lambda = \frac{270^\circ}{720^\circ}\ \lambda = 0.375\lambda$$

Next we find the stub for each distance. At $d_1$ the admittance is
$y = 1 + j1.0$, so the stub must give $b_s = -1.0$. A shorted stub has
$y = -j\cot\beta\ell_s$, so we need $\cot\beta\ell_s = 1.0$, which is
$\beta\ell_s = 45^\circ$:

$$\ell_s = \frac{45^\circ}{360^\circ}\ \lambda = 0.125\lambda$$

At $d_2$ the admittance is $y = 1 - j1.0$, so the stub must give
$b_s = +1.0$. A shorted stub then needs $\cot\beta\ell_s = -1.0$, which first
happens at $\beta\ell_s = 135^\circ$:

$$\ell_s = \frac{135^\circ}{360^\circ}\ \lambda = 0.375\lambda$$

The first solution has the shortest shorted stub. With $\lambda = 20$ cm,

$$d = 0.199 \times 20 = 3.98\ \text{cm}, \qquad \ell_s = 0.125 \times 20 = 2.50\ \text{cm}$$

This design also has the shorter line. An open stub would change the answer.
An open stub has $y = j\tan\beta\ell_s$, so it gives $b_s = +1.0$ at
$\tan\beta\ell_s = 1.0$, which is the same length, $0.125\lambda$. That
susceptance matches the line at $d_2 = 0.375\lambda$, not at $d_1$.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Normalized admittance | $y = \frac{1}{z} = g + jb$ | $\Gamma = \frac{1 - y}{1 + y}$ |
| Susceptance at the matching point | From $\vert\Gamma\vert$, two signs | $b = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}$ |
| Phase at the matching point | Angle of $\frac{-jb}{2 + jb}$ | $\theta_d = \mp\left(90^\circ + \tan^{-1}\frac{\vert b\vert}{2}\right)$ |
| Stub admittance | Shorted and open stubs of length $\ell_s$ | $-j\cot\beta\ell_s$ and $j\tan\beta\ell_s$ |
| Worked example | $33.9 + j17.9\ \Omega$ at 1 GHz | $0.019\lambda$ with $1.86$ pF or a $0.084\lambda$ open stub |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L09_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L09_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 10**: the Smith chart, a plot of $\Gamma$ with impedance drawn on it.
- **Lessons 11–13**: these matching designs, worked on the chart.
:::

Every matching design in Lessons 8 and 9 came down to the same move: rotate
$\Gamma$ at constant magnitude until the real part of $z$ or $y$ equals 1. The
Smith chart draws the circles of constant $r$ and constant $g$ on the plane of
$\Gamma$, so that move becomes a rotation you can see and measure with a
compass. Lesson 10 builds the chart from $z = \frac{1 + \Gamma}{1 - \Gamma}$, the
relation we derived in Lesson 8.

Before Lesson 10, print a blank Smith chart from the handouts on the
[Materials](../../materials.md) page and bring it to class.
::::
