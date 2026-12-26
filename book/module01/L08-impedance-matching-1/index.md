---
frame_view: true
---

# L8 - Impedance Matching I

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Impedance Matching I</h1>

<div class="title-rule"></div>

Today we match a complex load with a length of line and one series component.

Module 1: Foundations · Lesson 8

<div class="title-hero"><img src="../../viz/img/L08-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 3">
  <li>I can use the transmission line equation to match a load to a source using a length of transmission line.</li>
</ol>

:::{depth}
Lesson 7 found the impedance a source sees through a length of line, and the
quarter-wave transformer showed one way to use it: match a real load with a
section of different line. Most real loads are complex, though; an antenna, an
amplifier input, or a mixer port has both resistance and reactance. Today we
match a complex load with two parts: a length of the same $50\ \Omega$ line,
chosen so the input resistance becomes exactly $Z_0$, and a single capacitor or
inductor in series that cancels the reactance left over. Every step follows
from the reflection coefficient, and we work the example from the Spring 2025
course end to end.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 7: input impedance and power**

$$\begin{aligned} Z_\text{in} &= Z_0\ \frac{Z_L + jZ_0 \tan\beta d}{Z_0 + jZ_L \tan\beta d} \\ \Gamma(d) &= \Gamma\ e^{-j2\beta d} \\ P &= P_\text{inc}\left(1 - \vert\Gamma\vert^2\right) \end{aligned}$$
:::

Lesson 7 derived the input impedance of a line of length $\ell$ terminated in
$Z_L$; we now write the length as $d$, the distance from the load toward the
source, because we will be choosing it. Lesson 6 showed that the reflection
coefficient at that point is the load's $\Gamma$ rotated by $-2\beta d$, the
round-trip phase delay. Its magnitude does not change along a lossless line.
Lesson 7 also showed that the load absorbs only $1 - \vert\Gamma\vert^2$ of the
incident power.
::::

::::{frame} A Matching Network Removes the Reflected Wave
:class: compare

:::{step} Without a match, the load reflects part of the incident wave, and the two waves form a standing wave on the whole line.
<img src="../../viz/img/L08-unmatched.svg"
     alt="A line that ends in a mismatched load. An incident wave and a reflected wave both travel the whole line, and the voltage magnitude along it rises and falls.">

$$P = P_\text{inc}\left(1 - \vert\Gamma\vert^2\right)$$
:::
:::{step} A lossless **matching network** makes the source see $Z_0$, so the line that feeds the network carries no reflected wave.
<img src="../../viz/img/L08-matched.svg"
     alt="The same line with a matching network a short distance before the load. On the source side there is only an incident wave and the voltage magnitude is flat. Between the network and the load both waves remain.">

$$P = P_\text{inc}$$
:::
:::{takeaway}
Matching does not change the load. It changes what the line and the source see, and transmitters are built and tested into $50\ \Omega$.
:::

**Impedance matching** means adding a lossless network between the line and the
load so that the source sees $Z_0$. The left figure shows the line without the
network. The incident wave $V_0^+$ and the reflected wave $V_0^-$ travel the
whole line, and the magnitude of the voltage rises and falls with position, as
Lesson 6 found. The load absorbs only $1 - \vert\Gamma\vert^2$ of the incident
power, and the transmitter has to absorb the rest back into its own output
stage. Manufacturers build and test a transmitter into $50\ \Omega$, so a
reflected wave also means the transmitter is working into an impedance other
than the one its design assumed.

The right figure adds the network. With no reflected wave on the line that
feeds the network, the VSWR there is 1, and the magnitude of the voltage is the
same at every point. The network passes all of the incident power on to the
load, because a lossless network cannot dissipate any of it. Between the
network and the load both waves are still present. Matching does not change
the load; it changes what the line and the source see.
::::

::::{frame} In Normalized Impedance, a Match Is z = 1
:class: chain

:::{step} We divide every impedance by $Z_0$, which defines the **normalized impedance** $z = r + jx$.
$$z = \frac{Z}{Z_0}$$
:::
:::{step} We divide the numerator and denominator of the reflection coefficient by $Z_0$.
$$\Gamma = \frac{Z - Z_0}{Z + Z_0} = \frac{z - 1}{z + 1}$$
:::
:::{step} To solve for $z$, we multiply both sides by $z + 1$ and collect the terms in $z$ on one side.
$$\begin{aligned} \Gamma (z + 1) &= z - 1 \\ z (1 - \Gamma) &= 1 + \Gamma \end{aligned}$$
:::
:::{step} Dividing by $1 - \Gamma$ gives $z$ in terms of $\Gamma$.
:class: result
$$z = \frac{1 + \Gamma}{1 - \Gamma}$$
:::
:::{takeaway}
A match is $z = 1$, where $\Gamma = 0$. Both relations hold at every point on the line.
:::

Matching problems become simpler if we divide every impedance by $Z_0$. The
**normalized impedance** $z = r + jx$ is dimensionless, and a match is $z = 1$.
Dividing the numerator and denominator of the reflection coefficient by $Z_0$
gives $\Gamma$ in terms of $z$ alone. Solving that relation the other way, by
multiplying through by $z + 1$ and collecting the terms in $z$, gives $z$ in
terms of $\Gamma$. Lesson 6 wrote the first relation at the load. Lesson 7
showed that it holds at any distance $d$ from the load, between the input
impedance there and the rotated reflection coefficient $\Gamma(d)$. The two
relations let us move freely between impedance and reflection coefficient at
any point on the line, which is the move the rest of this lesson depends on.
::::

::::{frame} A Length of Line and One Series Component Make the Match
:class: figure-first

:::{present}
<img src="../../viz/img/L08-series-match.svg"
     alt="A load ZL at the end of a line of characteristic impedance Z0. At a distance d from the load the normalized impedance is 1 plus jx. A series reactance minus jx sits there, and the source side of it sees z = 1."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We move a distance $\class{q1}{d}$ from the load, to a point where the normalized resistance is 1.
$$z = 1 + jx$$
:::
:::{step} Series impedances add, so a series reactance $\class{q2}{-jx}$ at that point cancels the reactance that is left.
$$(1 + jx) + \class{q2}{(-jx)} = 1$$
:::
:::{step} The source side sees a match. The design has two unknowns, the distance $\class{q1}{d}$ and the reactance $x$.
:class: result
:::
:::{takeaway}
For any load with $0 < \vert\Gamma\vert < 1$, the normalized resistance passes through 1 twice in every half wavelength.
:::

As we move away from the load, $\vert\Gamma\vert$ stays fixed and the phase of
$\Gamma$ rotates. The impedance changes with it. For any load with
$0 < \vert\Gamma\vert < 1$, the normalized resistance passes through $r = 1$
twice in every half wavelength; the next two frames show why, and the dots in
the Lesson 7 widget mark the two points. At either of those points the
impedance is $z = 1 + jx$: the resistance is already matched, and only a
reactance is left. Impedances in series add, so a capacitor or inductor in
series with reactance $-jx$ cancels it, and the source sees $z = 1$. The design
has two unknowns, the distance $d$ and the reactance $x$, and the next two
frames find them.
::::

::::{frame} The Magnitude of Γ Sets the Reactance
:::{present}
<img src="../../viz/img/L08-reactance.svg"
     alt="The complex plane of the reflection coefficient. A circle about the origin holds every point with the load's magnitude of gamma. A second curve holds every point where z = 1 plus jx. The two cross twice, once above the real axis where x is positive and once below it where x is negative."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We substitute $z = 1 + jx$ into the reflection coefficient.
$$\Gamma = \frac{(1 + jx) - 1}{(1 + jx) + 1} = \class{q2}{\frac{jx}{2 + jx}}$$
:::
:::{step} The magnitude of a quotient is the quotient of the magnitudes.
$$\vert\Gamma\vert^2 = \frac{x^2}{4 + x^2}$$
:::
:::{step} The load sets $\class{q1}{\vert\Gamma\vert}$, which does not change along the line, so we solve for $x$. The square root has two signs.
:class: result
$$\begin{aligned} x^2\left(1 - \vert\Gamma\vert^2\right) &= 4\vert\Gamma\vert^2 \\ x &= \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}} \end{aligned}$$
:::
:::{takeaway}
The circle of constant $\vert\Gamma\vert$ meets the points where $z = 1 + jx$ twice: once with $x > 0$ and once with $x < 0$.
:::

We substitute $z = 1 + jx$ into the reflection coefficient. The magnitude of a
quotient is the quotient of the magnitudes, the numerator has magnitude
$\vert x\vert$, and the denominator has magnitude $\sqrt{2^2 + x^2}$, so

$$\vert\Gamma\vert^2 = \frac{x^2}{4 + x^2}$$

The magnitude of $\Gamma$ at the matching point is the same as at the load,
because it does not change along a lossless line, so $\vert\Gamma\vert$ is
known. Multiplying through by $4 + x^2$ and collecting the terms in $x^2$ gives
$x^2\left(1 - \vert\Gamma\vert^2\right) = 4\vert\Gamma\vert^2$, and the square
root gives two values of equal size and opposite sign. Both are valid, and each
one belongs to a different matching point.

The figure draws the two conditions in the complex plane of $\Gamma$. As we
move along the line, $\Gamma$ stays on the purple circle, whose radius is the
load's $\vert\Gamma\vert$. The teal curve holds the value of
$\frac{jx}{2 + jx}$ for every real $x$, so it holds every point where
$z = 1 + jx$. The two cross twice, once above the real axis, where $x$ is
positive, and once below it, where $x$ is negative. Lesson 10 builds the Smith
chart from curves like the teal one.
::::

::::{frame} The Phase of Γ Sets the Distance
:::{present}
<img src="../../viz/img/L08-distance.svg"
     alt="The complex plane of the reflection coefficient. The load sits on a circle about the origin at the angle theta gamma. An arrow along the circle, labeled 2 beta d, turns clockwise from the load to the matching point, which sits at the angle theta d."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The phase at the matching point is the angle of the numerator, $90^\circ$ for positive $x$, minus the angle of the denominator.
$$\class{q2}{\theta_d} = \angle\frac{jx}{2 + jx} = \pm\left(90^\circ - \tan^{-1}\frac{\vert x\vert}{2}\right)$$
:::
:::{step} A distance $d$ from the load, the load's phase $\theta_\Gamma$ has turned clockwise by $2\beta d$.
$$\theta_\Gamma - \class{q1}{2\beta d} = \class{q2}{\theta_d}$$
:::
:::{step} With $\beta = 2\pi/\lambda$ the rotation is $720^\circ$ per wavelength. We solve for $d$, adding or subtracting $360^\circ$ to keep the rotation between $0^\circ$ and $360^\circ$.
:class: result
$$\begin{aligned} \class{q1}{2\beta d} &= 720^\circ\ \frac{d}{\lambda} \\ d &= \frac{\theta_\Gamma - \theta_d}{720^\circ}\ \lambda \end{aligned}$$
:::

The phase of the reflection coefficient at the matching point, $\theta_d$, is
the angle of $\frac{jx}{2 + jx}$: the numerator sits at $90^\circ$ for positive
$x$, and the denominator at $\tan^{-1}(x/2)$, so their difference is the angle,
with the sign of $x$. Moving a distance $d$ from the load rotates the load's
phase $\theta_\Gamma$ by $-2\beta d$, the round-trip phase delay, so we set the
rotated phase equal to $\theta_d$ and solve for $d$. In the figure the rotation
is the purple arrow, which turns clockwise from the load to the matching point,
and $\theta_d$ is the teal angle. The open dot marks the second matching point,
at $-\theta_d$, which the rotation reaches if it continues.

Since $\beta = 2\pi/\lambda$, the rotation $2\beta d$ is $720^\circ$ for every
wavelength of $d$, so $d$ is the needed rotation divided by $720^\circ$, in
wavelengths. A rotation of $360^\circ$ returns $\Gamma$ to where it started, so
we add or subtract $360^\circ$ until the rotation lies between $0^\circ$ and
$360^\circ$. That gives the shortest positive $d$ under any convention for the
range of the angles. Each sign of $x$ has its own phase $\theta_d$, so each
matching point has its own distance.
::::

::::{frame} Worked Example: The Load, the Reactance, and the Phase
:class: chain

:::{step} The load is $Z_L = 33.9 + j17.9\ \Omega$ on a $50\ \Omega$ line at 1 GHz. We divide it by $50\ \Omega$.
$$z_L = 0.678 + j0.358$$
:::
:::{step} We substitute $z_L$ into the reflection coefficient.
$$\Gamma = \frac{z_L - 1}{z_L + 1} = \frac{-0.322 + j0.358}{1.678 + j0.358}$$
:::
:::{step} Multiplying by the conjugate of the denominator gives the rectangular form, and its magnitude and angle give the polar form.
$$\Gamma = -0.140 + j0.243 = 0.281\angle 119.9^\circ$$
:::
:::{step} The magnitude sets the reactance at the matching points.
$$x = \pm\frac{2 \times 0.281}{\sqrt{1 - 0.281^2}} = \pm 0.585$$
:::
:::{step} The reactance sets the phase at the matching points, and the angle of $2 + j0.585$ is $16.3^\circ$.
:class: result
$$\theta_d = \pm\left(90^\circ - 16.3^\circ\right) = \pm 73.7^\circ$$
:::

This is the matching example from the Spring 2025 course. We normalize the load
by dividing by $50\ \Omega$, then compute the reflection coefficient from
$\frac{z_L - 1}{z_L + 1}$. Multiplying the numerator and denominator by the
conjugate of the denominator gives the rectangular form, and its magnitude and
angle give the polar form. The load reflects $0.281^2 = 7.9\%$ of the incident
power, a VSWR of 1.78. That is a modest mismatch, and it makes a good first
example because both matching points are easy to see.

With $\vert\Gamma\vert = 0.281$, the reactance at the matching points is
$x = \pm 0.585$, and $\tan^{-1}(0.585/2) = 16.3^\circ$, so the phase at the
matching points is $\pm\left(90^\circ - 16.3^\circ\right) = \pm 73.7^\circ$.
::::

::::{frame} Worked Example: Two Rotations Reach a Matching Point
:class: compare

:::{step} For $x = +0.585$, the phase rotates from $119.9^\circ$ down to $73.7^\circ$.
<img src="../../viz/img/L08-sol1.svg"
     alt="The reflection coefficient of the load at 119.9 degrees turns clockwise through 46.2 degrees to the matching point at 73.7 degrees">

$$d_1 = \frac{\class{q1}{46.2^\circ}}{720^\circ}\ \lambda = 0.064\lambda$$
:::
:::{step} For $x = -0.585$, the phase rotates on, down to $-73.7^\circ$.
<img src="../../viz/img/L08-sol2.svg"
     alt="The reflection coefficient of the load at 119.9 degrees turns clockwise through 193.6 degrees to the matching point at minus 73.7 degrees">

$$d_2 = \frac{\class{q2}{193.6^\circ}}{720^\circ}\ \lambda = 0.269\lambda$$
:::
:::{takeaway}
The impedance is $z = 1 + j0.585$ at $0.064\lambda$ and $z = 1 - j0.585$ at $0.269\lambda$. Lesson 12 finds the same two points on the Smith chart.
:::

For the first solution the load's phase must rotate from $119.9^\circ$ down to
$73.7^\circ$, a rotation of $119.9^\circ - 73.7^\circ = 46.2^\circ$, which
takes $d_1 = 46.2/720 = 0.064\lambda$. For the second it must rotate down to
$-73.7^\circ$, a rotation of $119.9^\circ + 73.7^\circ = 193.6^\circ$, which
takes $d_2 = 0.269\lambda$. Each figure draws the load's $\Gamma$, the matching
point, and the rotation between them. Both rotations already lie between
$0^\circ$ and $360^\circ$, so neither needs a multiple of $360^\circ$.

| Solution | $z$ at the point | $2\beta d$ | $d$ |
| :-- | :-- | :-- | :-- |
| 1 | $1 + j0.585$ | $119.9^\circ - 73.7^\circ = 46.2^\circ$ | $0.064\lambda$ |
| 2 | $1 - j0.585$ | $119.9^\circ + 73.7^\circ = 193.6^\circ$ | $0.269\lambda$ |

Lesson 12 finds the same two points on the Smith chart.
::::

::::{frame} Worked Example: The Components
:class: figure-first

:::{present}
<img src="../../viz/img/L08-components.svg"
     alt="The two finished designs. Solution 1 is a 5.44 picofarad series capacitor 1.28 centimeters from the load. Solution 2 is a 4.65 nanohenry series inductor 5.38 centimeters from the load."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The reactance to cancel is $x Z_0$, and in RG-58 at 1 GHz the wavelength is 20 cm.
$$x Z_0 = 0.585 \times 50 = 29.2\ \Omega$$
:::
:::{step} Solution 1 has $+j29.2\ \Omega$ at its matching point, so it needs a series capacitor.
$$\begin{aligned} \frac{1}{\omega C} &= 29.2\ \Omega \\ \class{q1}{C} &= \class{q1}{5.44\ \text{pF}} \\ d_1 &= 0.064 \times 20 = \class{q1}{1.28\ \text{cm}} \end{aligned}$$
:::
:::{step} Solution 2 has $-j29.2\ \Omega$, so it needs a series inductor.
:class: result
$$\begin{aligned} \omega L &= 29.2\ \Omega \\ \class{q2}{L} &= \class{q2}{4.65\ \text{nH}} \\ d_2 &= 0.269 \times 20 = \class{q2}{5.38\ \text{cm}} \end{aligned}$$
:::

The reactance to cancel is $x Z_0 = 0.585 \times 50 = 29.2\ \Omega$. Solution 1
has $+j29.2\ \Omega$ at its matching point, so it needs a series capacitor with
reactance $-j29.2\ \Omega$:

$$\frac{1}{\omega C} = 29.2\ \Omega \quad\Longrightarrow\quad C = \frac{1}{2\pi \times 10^9 \times 29.24} = 5.44\ \text{pF}$$

Solution 2 has $-j29.2\ \Omega$, so it needs a series inductor with
$\omega L = 29.2\ \Omega$, which gives $L = 4.65$ nH. In RG-58 at 1 GHz the
wavelength is 20 cm, so the two distances are $0.064 \times 20 = 1.28$ cm and
$0.269 \times 20 = 5.38$ cm. The figure draws the two designs with their lines
to the same scale.

| Solution | Cancel | Component at 1 GHz | $d$ in RG-58 |
| :-- | :-- | :-- | :-- |
| 1 | $+j29.2\ \Omega$ | capacitor, $5.44$ pF | $1.28$ cm |
| 2 | $-j29.2\ \Omega$ | inductor, $4.65$ nH | $5.38$ cm |
::::

::::{frame} Checking the Design
:class: viz-frame

:::{present}
<iframe src="../../viz/input-impedance.html"
        width="100%" height="497"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Normalized input resistance and reactance of a terminated 50 ohm line against distance from the load"
        data-autosize>
</iframe>
:::

Select the $33.9 + j17.9\ \Omega$ preset. The dots, where the input resistance
equals $Z_0$, fall at $0.064\lambda$ and $0.269\lambda$, and the readout lists
both. Move the cursor to $0.064\lambda$: the input impedance reads about
$50 + j29.2\ \Omega$, so a series capacitor with $-j29.2\ \Omega$ leaves
$50\ \Omega$. At $0.269\lambda$ it reads $50.0 - j29.2\ \Omega$, which the
inductor cancels. Try a load with a larger mismatch and watch the reactance at
the matching points grow.
::::

::::{frame} The Design Constraint Picks the Solution
:::{present}
<img src="../../viz/img/L08-bandwidth.svg"
     alt="VSWR against frequency from 0.6 to 1.4 gigahertz for the two designs. Both reach 1 at 1 gigahertz. Solution 1 stays below a VSWR of 1.5 from 0.75 to 1.34 gigahertz, and solution 2 from 0.82 to 1.14 gigahertz."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Both designs match at 1 GHz. Away from it, the line is a different fraction of a wavelength and the component's reactance changes.
:::
:::{step} Solution 1 has the shorter line, and it keeps the VSWR below 1.5 over 590 MHz.
$$\class{q1}{0.75\ \text{to}\ 1.34\ \text{GHz}}$$
:::
:::{step} Solution 2 keeps the VSWR below 1.5 over 320 MHz.
$$\class{q2}{0.82\ \text{to}\ 1.14\ \text{GHz}}$$
:::
:::{step} The component can decide the choice the other way, because we have to pick a value we can build.
:::
:::{takeaway}
A shorter line spans fewer degrees of phase, so its input impedance moves less as the frequency changes.
:::

At 1 GHz both designs work equally well. Away from 1 GHz, neither does: the line
length is a different fraction of a wavelength, and the component's reactance
changes. A shorter line spans fewer degrees of phase, so its input impedance
moves less as the frequency changes, and the match usually degrades more slowly.
When bandwidth is the constraint we are designing to, that makes solution 1 the
choice.

The figure plots the VSWR on the source side of each design against frequency.
To draw it we have to say how the load changes with frequency, so the figure
takes the load to be a $33.9\ \Omega$ resistor in series with a $2.85$ nH
inductor, which is $33.9 + j17.9\ \Omega$ at 1 GHz. Solution 1 keeps the VSWR
below 1.5 from 0.75 to 1.34 GHz, a band of 590 MHz. Solution 2 keeps it below
1.5 from 0.82 to 1.14 GHz, a band of 320 MHz. A different load changes the
numbers.

The component can decide the choice the other way: if the required capacitance
is too small to build accurately at the design frequency, the inductor and the
longer line may be the practical design.
::::

::::{frame} Five Steps Match a Load with One Series Component
:class: chain

:::{step} We normalize the load.
$$z_L = Z_L / Z_0$$
:::
:::{step} We find the reflection coefficient in polar form.
$$\Gamma = \frac{z_L - 1}{z_L + 1} = \vert\Gamma\vert\angle\theta_\Gamma$$
:::
:::{step} The magnitude gives the reactance at the matching points, and the reactance gives the phase there. Each has two signs.
$$x = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}, \quad \theta_d = \pm\left(90^\circ - \tan^{-1}\frac{\vert x\vert}{2}\right)$$
:::
:::{step} The rotation from $\theta_\Gamma$ to $\theta_d$ gives the distance.
$$d = \frac{\theta_\Gamma - \theta_d}{720^\circ}\ \lambda$$
:::
:::{step} A series component cancels $jx$: a capacitor where $x$ is positive, an inductor where it is negative.
:class: result
$$(1 + jx) + (-jx) = 1$$
:::

These five steps match any load with $0 < \vert\Gamma\vert < 1$ to a lossless
line with one series component, and they are the same steps the 2025 slides
used. Steps 3 and 4 have two solutions, one for each sign of $x$. Lesson 9
repeats the procedure with admittances, so the component goes in parallel
instead of in series, and then replaces that component with a stub. Lessons 10
through 13 do the same design graphically on the Smith chart, where steps 2
through 4 become a rotation on a circle.
::::

::::{frame} Example Problem: A Series Match
:::{present}
$Z_L = 25 + j25\ \Omega$ terminates a $50\ \Omega$ line at $500$ MHz, where $\lambda = 40$ cm.

- Find both series matching designs: $d$ and the component.
- Which one uses the shortest line?
:::

:::{admonition} Example problem — solution
:class: tip
We follow the procedure. The normalized load is $z_L = 0.5 + j0.5$, and its
reflection coefficient is

$$\Gamma = \frac{z_L - 1}{z_L + 1} = \frac{-0.5 + j0.5}{1.5 + j0.5} = \frac{(-0.5 + j0.5)(1.5 - j0.5)}{1.5^2 + 0.5^2} = \frac{-0.5 + j1.0}{2.5} = -0.2 + j0.4$$

The real part is negative and the imaginary part is positive, so the angle is
in the second quadrant:

$$\begin{aligned} \vert\Gamma\vert &= \sqrt{0.2^2 + 0.4^2} = 0.447 \\ \theta_\Gamma &= 180^\circ - \tan^{-1}\frac{0.4}{0.2} = 116.6^\circ \end{aligned}$$

The reactance and the phase at the matching points are

$$\begin{aligned} x &= \pm\frac{2 \times 0.447}{\sqrt{1 - 0.447^2}} = \pm\frac{0.894}{0.894} = \pm 1.0 \\ \theta_d &= \pm\left(90^\circ - \tan^{-1}\frac{1.0}{2}\right) = \pm\left(90^\circ - 26.6^\circ\right) = \pm 63.4^\circ \end{aligned}$$

The two distances are

$$\begin{aligned} d_1 &= \frac{116.6^\circ - 63.4^\circ}{720^\circ}\ \lambda = \frac{53.1^\circ}{720^\circ}\ \lambda = 0.074\lambda = 2.95\ \text{cm} \\ d_2 &= \frac{116.6^\circ + 63.4^\circ}{720^\circ}\ \lambda = \frac{180^\circ}{720^\circ}\ \lambda = 0.250\lambda = 10.0\ \text{cm} \end{aligned}$$

At $d_1$ the impedance is $z = 1 + j1.0$, which is $50 + j50\ \Omega$, so we
cancel $+j50\ \Omega$ with a series capacitor:

$$\frac{1}{\omega C} = 50\ \Omega \quad\Longrightarrow\quad C = \frac{1}{2\pi \times 500 \times 10^6 \times 50} = 6.37\ \text{pF}$$

At $d_2$ the impedance is $z = 1 - j1.0$, which is $50 - j50\ \Omega$, so we
cancel $-j50\ \Omega$ with a series inductor:

$$\omega L = 50\ \Omega \quad\Longrightarrow\quad L = \frac{50}{2\pi \times 500 \times 10^6} = 15.9\ \text{nH}$$

The first design uses the shortest line: $2.95$ cm, with the $6.37$ pF
capacitor. The second distance is exactly a quarter wavelength, and Lesson 7
showed that a quarter-wave line inverts the normalized load, which checks the
impedance at $d_2$:

$$\frac{1}{0.5 + j0.5} = 1 - j1.0$$
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Match | The source sees $Z_0$; no reflected wave before the network | $z = 1$ |
| Normalized impedance | $z = \frac{Z}{Z_0}$ | $\Gamma = \frac{z - 1}{z + 1}$, $z = \frac{1 + \Gamma}{1 - \Gamma}$ |
| Reactance at the matching point | From $\vert\Gamma\vert$, two signs | $x = \pm\frac{2\vert\Gamma\vert}{\sqrt{1 - \vert\Gamma\vert^2}}$ |
| Distance to the matching point | Rotation of $\Gamma$ divided by $720^\circ$ per wavelength | $d = \frac{\theta_\Gamma - \theta_d}{720^\circ}\lambda$ |
| Worked example | $33.9 + j17.9\ \Omega$ at 1 GHz | $0.064\lambda$ and $5.44$ pF, or $0.269\lambda$ and $4.65$ nH |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L08_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L08_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 9**: the same design in admittance, with a parallel component, then a stub in its place.
- **Lessons 10–13**: the same design on the Smith chart.
:::

A series component has to break the line, which is easy on a circuit board and
awkward in a coaxial cable. Lesson 9 works the same problem with admittances,
which add in parallel, so the matching component connects across the line
instead of in series with it. A parallel component can be another length of
line, a shorted or open stub from Lesson 7, so the whole matching network can be
built from transmission line alone.

Before Lesson 9, review sections 3.21 through 3.23 of Ellingson,
*Electromagnetics*, Vol. 1, and the shorted and open stubs from Lesson 7.
::::
