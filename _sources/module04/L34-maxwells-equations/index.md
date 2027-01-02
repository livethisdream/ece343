---
frame_view: true
---

# L34 - Maxwell's Equations

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Maxwell's Equations</h1>

<div class="title-rule"></div>

Today we collect the four laws of electromagnetics for fields that change with time.

Module 4: Dynamic Fields · Lesson 34

<div class="title-hero"><img src="../../viz/img/L34-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '8'; counter-reset: lo 2">
  <li>I know the forms of Maxwell's equations for time-varying fields and use them to calculate electric and magnetic fields for a variety of physical systems.</li>
</ol>

:::{depth}
Modules 2 and 3 derived four laws for fields that do not change with time, and
Lesson 33 added the two terms that a changing field brings: Faraday's
$\partial\mathbf{B}/\partial t$ and Maxwell's displacement current
$\partial\mathbf{D}/\partial t$. Today we write the four laws together as
**Maxwell's equations**, in integral and point form, and see what each says.
We then use the set three ways: to find
the voltage that a changing magnetic flux induces in a loop, to check that a
proposed pair of fields obeys all four laws, and to derive the voltage and
current ratios of an ideal transformer. Lessons 35 through 37 use the same
equations to show that the fields travel as a wave.
:::
::::

::::{frame} Where We Were
:::{present}
| Law | Static form | Lesson |
| :-- | :-- | :-: |
| Gauss's law | $\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{encl}$ | 20–21 |
| Gauss's law for magnetism | $\oint_S \mathbf{B}\cdot d\mathbf{s} = 0$ | 28 |
| $\mathbf{E}$ around a closed path | $\oint_C \mathbf{E}\cdot d\mathbf{l} = 0$ | 22 |
| Ampere's law | $\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$ | 29 |
:::

Lesson 30 closed Module 3 with this table of the laws of static fields. Two
laws describe the electric field and two the magnetic field, and in statics
the two halves never mix: charges make the electric field, currents make the
magnetic field, and neither field appears in the other's equations. Lesson 33
showed that this separation fails once the fields change. A changing magnetic
field creates an electric field that curls around it, so
the static law for $\mathbf{E}$ around a closed path gains a term. A charging capacitor carries a current
into one plate with no conduction current across the gap, so Ampere's law
gains a term in the changing electric flux. Today we write the four laws with
those two terms in place.
::::

::::{frame} Maxwell's Equations
:class: compare

:::{step} The two Gauss's laws add up the flux of $\class{q2}{\mathbf{D}}$ and of $\class{q2}{\mathbf{B}}$ over a closed surface $\class{q1}{S}$.
<img src="../../viz/img/L34-integral-closed.svg"
     alt="Two closed surfaces, each labeled S. Arrows of D leave a positive charge inside the first and cross its surface outward. Lines of B pass straight through the second, entering at the bottom and leaving at the top.">

$$\begin{aligned} \oint_{\class{q1}{S}} \class{q2}{\mathbf{D}}\cdot d\mathbf{s} &= Q_\text{encl} \\ \oint_{\class{q1}{S}} \class{q2}{\mathbf{B}}\cdot d\mathbf{s} &= 0 \end{aligned}$$
:::
:::{step} Faraday's law and the **Ampere–Maxwell law** add up $\mathbf{E}$ and $\mathbf{H}$ around the edge $\class{q1}{C}$ of an open surface $\class{q1}{S}$.
:class: result
<img src="../../viz/img/L34-integral-path.svg"
     alt="A closed path C traversed counterclockwise as seen from above, around a flat surface S. The normal n-hat points up, and arrows of B or D pass up through the surface.">

$$\begin{aligned} \oint_{\class{q1}{C}} \mathbf{E}\cdot d\mathbf{l} &= -\frac{d}{dt}\int_{\class{q1}{S}} \class{q2}{\mathbf{B}}\cdot d\mathbf{s} \\ \oint_{\class{q1}{C}} \mathbf{H}\cdot d\mathbf{l} &= I_\text{encl} + \frac{d}{dt}\int_{\class{q1}{S}} \class{q2}{\mathbf{D}}\cdot d\mathbf{s} \end{aligned}$$
:::
:::{takeaway}
The right-hand rule ties the path to its surface: with the fingers curled along $C$, the thumb gives the normal $\hat{\mathbf{n}}$ of $S$.
:::

Together with the material relations later in this lesson, these four
equations describe every classical electromagnetic field. The figures draw
each surface and path in purple and the field that passes through the
surface in teal. The two
Gauss's laws keep their static form: Lesson 20 derived Gauss's law from
Coulomb's law and Lesson 21 its point form, and Lesson 28 showed that magnetic
field lines close, so every line of $\mathbf{B}$ that enters a closed surface
also leaves it and the net magnetic flux out is zero.
Neither law contains a time derivative, so each holds at every instant even
when the fields change. Faraday's law is Lesson 33's: $\mathbf{E}$ added up
around a closed path $C$ equals the negative rate of change of the
magnetic flux through a surface $S$ bounded by $C$. The **Ampere–Maxwell law**
is Lesson 29's Ampere's law with Lesson 33's displacement current added:
$\mathbf{H}$ added up around $C$ equals the conduction current through $S$ plus the
rate of change of the electric flux through it. In both of these laws, the
right-hand rule of Lesson 29 ties the direction of travel around $C$ to the
normal of $S$: curl the fingers of the right hand along $C$, and the thumb
gives $\hat{\mathbf{n}}$. The path in the figure runs counterclockwise as seen
from above, so its normal points up.
::::

::::{frame} What Each Equation Says
:class: figure-first

:::{present}
<img src="../../viz/img/L34-equations.svg"
     alt="Four panels in a row. Gauss: arrows of D point outward from a positive charge. Gauss, magnetic: closed loops of B around two wire cross sections, one carrying current out of the page and one into it. Faraday: a field B pointing out of the page and growing, with E curling clockwise around it. Ampere–Maxwell: a current or a changing D out of the page, with H curling counterclockwise around it."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Electric flux begins and ends on charge.
$$\nabla\cdot\mathbf{D} = \rho_v$$
:::
:::{step} No magnetic charge exists, so the lines of $\mathbf{B}$ close on themselves.
$$\nabla\cdot\mathbf{B} = 0$$
:::
:::{step} A changing magnetic field creates an electric field that curls around it.
$$\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$$
:::
:::{step} Moving charge, or a changing electric field, creates a magnetic field that curls around it.
:class: result
$$\nabla\times\mathbf{H} = \mathbf{J} + \frac{\partial\mathbf{D}}{\partial t}$$
:::
:::{takeaway}
Time enters through the two curl equations, and they couple the fields: a change in either field creates the other.
:::

The point forms state each law at a single point. Lessons 21 and 28 derived
the two divergence equations, and Lesson 33 derived both curl equations:
the point form of Faraday's law with Stokes' theorem, and the Ampere–Maxwell
point form from the continuity equation and Gauss's law. Each equation names a source,
and the figure draws one panel per law, with every field in teal. Gauss's law says that electric flux
begins and ends on charge. Gauss's law for magnetism says that there is no
magnetic charge, so magnetic flux has nowhere to begin or end, and the lines
of $\mathbf{B}$ around the two wires of the second panel close on themselves. The two curl
equations are where time enters, and they couple the fields: a magnetic field
that changes with time creates an electric field that curls around it,
and an electric field that changes with time creates a magnetic field that
curls around it, just as a conduction current does. The minus sign in
Faraday's law is Lenz's law from Lesson 33: in the third panel the growing
flux points out of the page, and the clockwise $\mathbf{E}$ drives a current
whose own flux points into the page. In the fourth panel the current points
out of the page, and with the right thumb along it the fingers curl
counterclockwise, the way $\mathbf{H}$ does. Because each field's change
drives the other, the pair can sustain itself in a region with no charge and
no current at all, which is the electromagnetic wave of Lessons 35 through 37.
::::

::::{frame} The Set Conserves Charge
:class: chain

:::{step} We take the divergence of the Ampere–Maxwell law.
$$\nabla\cdot\left(\nabla\times\mathbf{H}\right) = \nabla\cdot\mathbf{J} + \nabla\cdot\frac{\partial\mathbf{D}}{\partial t}$$
:::
:::{step} The divergence of a curl is zero (Lesson 29), and we swap the order of the two derivatives.
$$0 = \nabla\cdot\mathbf{J} + \frac{\partial}{\partial t}\left(\nabla\cdot\mathbf{D}\right)$$
:::
:::{step} Gauss's law replaces $\nabla\cdot\mathbf{D}$ with $\rho_v$. The result is Lesson 33's continuity equation.
:class: result
$$\nabla\cdot\mathbf{J} = -\frac{\partial\rho_v}{\partial t}$$
:::
:::{takeaway}
Maxwell's equations contain the conservation of charge. Lesson 33 ran this argument in the other direction, to find the displacement current.
:::

The set conserves charge. We take the divergence of the Ampere–Maxwell law.
The divergence of a curl is zero (Lesson 29), we can take the divergence and
the time derivative in either order, and Gauss's law replaces
$\nabla\cdot\mathbf{D}$ with $\rho_v$:

$$\begin{aligned} \nabla\cdot\left(\nabla\times\mathbf{H}\right) &= \nabla\cdot\mathbf{J} + \nabla\cdot\frac{\partial\mathbf{D}}{\partial t} \\ 0 &= \nabla\cdot\mathbf{J} + \frac{\partial}{\partial t}\left(\nabla\cdot\mathbf{D}\right) \\ \nabla\cdot\mathbf{J} &= -\frac{\partial\rho_v}{\partial t} \end{aligned}$$

This is Lesson 33's continuity equation, which Lesson 33 used in the other
direction, to find the displacement current. We do not have to add the
conservation of charge to the four equations as a fifth law, because the
four already contain it.
::::

::::{frame} The Static Limit
:class: math-under

:::{present}
<img src="../../viz/img/L34-static.svg"
     alt="Charge makes the field E and current makes the field H. Two dashed, faded arrows join the two fields, one labeled the time derivative of B equals zero and the other the time derivative of D equals zero."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} When nothing changes with time, every time derivative is zero, and the two links between the fields vanish.
:::
:::{step} Faraday's law becomes the conservative field of Lesson 22.
$$\nabla\times\class{q2}{\mathbf{E}} = 0$$
:::
:::{step} The Ampere–Maxwell law becomes Lesson 29's Ampere's law, and the continuity equation becomes Lesson 27's steady current.
$$\nabla\times\class{q1}{\mathbf{H}} = \mathbf{J}, \qquad \nabla\cdot\mathbf{J} = 0$$
:::
:::{step} Charge alone sets $\class{q2}{\mathbf{E}}$, and current alone sets $\class{q1}{\mathbf{H}}$. These are Modules 2 and 3.
:class: result
:::
:::{takeaway}
A circuit much smaller than a wavelength sees nearly the same field everywhere at each instant, so we solve it as static. That is the **quasi-static** approximation.
:::

When nothing changes with time, every time derivative in the set is zero. The
figure draws $\mathbf{E}$ in teal and $\mathbf{H}$ in purple, with the two
links between them faded, because each link is a time derivative. The
curl of $\mathbf{E}$ vanishes, which is the conservative field of Lesson 22,
and the Ampere–Maxwell law reduces to Lesson 29's Ampere's law. The
continuity equation reduces to $\nabla\cdot\mathbf{J} = 0$, the steady
current of Lesson 27. The two
Gauss's laws keep their form. What remains is the table of static fields from
the start of the lesson, in which the electric field depends only on charge
and the magnetic field only on current. The static results also hold
approximately when the fields change slowly enough. A circuit much smaller
than a wavelength, the condition of Lesson 3's electrical length, sees the
same field everywhere at each instant, so we can solve it as if it were
static at each moment. That **quasi-static** approximation is how we treat
the loops and the transformer later in this lesson.
::::

::::{frame} The Material Relations
:class: chain

:::{step} Three relations, from Lessons 20, 28, and 27, bring in the material.
$$\mathbf{D} = \epsilon\mathbf{E}, \quad \mathbf{B} = \mu\mathbf{H}, \quad \mathbf{J} = \sigma\mathbf{E}$$
:::
:::{step} In a uniform material they put the Ampere–Maxwell law in terms of $\mathbf{E}$ and $\mathbf{H}$ alone, with a conduction term and a displacement term.
$$\nabla\times\mathbf{H} = \sigma\mathbf{E} + \epsilon\frac{\partial\mathbf{E}}{\partial t}$$
:::
:::{step} For a field that varies as $\cos\omega t$, the amplitudes of the two terms compare as Lesson 33's ratio.
:class: result
$$\frac{\sigma E_0}{\omega\epsilon E_0} = \frac{\sigma}{\omega\epsilon}$$
:::

Maxwell's equations hold in any material. The material enters through three
relations from earlier lessons: $\mathbf{D} = \epsilon\mathbf{E}$ from Lesson
20, $\mathbf{B} = \mu\mathbf{H}$ from Lesson 28, and Ohm's law in point form,
$\mathbf{J} = \sigma\mathbf{E}$, from Lesson 27. In a uniform material with
constant $\epsilon$, $\mu$, and $\sigma$, the three relations let us write the
set in $\mathbf{E}$ and $\mathbf{H}$ alone. The Ampere–Maxwell law then has a
conduction term and a displacement term side by side. For a field that varies
as $\cos\omega t$, the conduction term has amplitude $\sigma E_0$ and the
displacement term $\omega\epsilon E_0$, so their ratio is $\sigma/(\omega\epsilon)$,
the ratio Lesson 33 computed for copper, seawater, and polyethylene to decide
which current dominates.
::::

::::{frame} Example 1: A Loop in a Ramping Field
:class: math-under

:::{present}
<img src="../../viz/img/L34-loop.svg"
     alt="A circular wire loop of radius a with a resistor R in a small gap at the front. The path C runs along the wire, counterclockwise as seen from above, and the normal n-hat points up along z. The field B of t points up through the loop. The induced current runs clockwise, against the direction of C."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A loop of radius $a = 10$ cm, with a $1\ \text{k}\Omega$ resistor in a small gap, lies in a uniform $\class{q2}{\mathbf{B}} = \hat{\mathbf{z}}\ B(t)$.
:::
:::{step} We travel $\class{q1}{C}$ counterclockwise. The fingers curl along $\class{q1}{C}$ and the thumb gives $\hat{\mathbf{n}} = \hat{\mathbf{z}}$, so the flux is the field times the area.
$$\Phi = \pi a^2\ \class{q2}{B}(t)$$
:::
:::{step} Faraday's law makes the EMF around $\class{q1}{C}$ minus the rate of change of that flux.
$$\oint_{\class{q1}{C}} \mathbf{E}\cdot d\mathbf{l} = -\pi a^2\ \frac{d\class{q2}{B}}{dt}$$
:::
:::{step} While $B$ grows, the EMF is negative. The current runs clockwise, against $\class{q1}{C}$, and its field points down, against the growth (Lenz's law).
:class: result
:::
:::{takeaway}
The wire carries almost no electric field, so the whole EMF appears across the resistor in the gap.
:::

A wire loop of radius $a = 10$ cm lies
in the $xy$ plane with a $1\ \text{k}\Omega$ resistor in a small gap. A
uniform magnetic flux density $\mathbf{B} = \hat{\mathbf{z}}\ B(t)$ fills the
region. It is zero before $t = 0$, rises linearly to $B_0 = 0.2$ T over
$t_0 = 3$ s, and then holds steady:

$$B(t) = \begin{cases} 0 & t < 0 \\ B_0\ t/t_0 & 0 \le t \le t_0 \\ B_0 & t > t_0 \end{cases}$$

We want the voltage across the resistor
and the current through it. The figure draws the path $C$ in purple and
$\mathbf{B}$ in teal, as Lesson 33 did. We take $C$ along the wire,
counterclockwise as seen from $+z$, so by the right-hand rule the normal of
the flat surface $S$ inside the loop is $+\hat{\mathbf{z}}$.
$\mathbf{B}$ is uniform and along the normal, so the flux through $S$ is the
field times the area, $\Phi = \pi a^2 B(t)$, and Faraday's law gives the
EMF around $C$ as the negative rate of change of that flux. While the flux
along $\hat{\mathbf{n}}$ grows, the EMF is negative, so the electric field
drives current clockwise as seen from $+z$, opposite to $C$. With the right
fingers curled along that current, the thumb points along
$-\hat{\mathbf{z}}$: the current's own magnetic field inside the loop opposes
the growing flux, as Lenz's law requires. The loop is a
fraction of a meter across and the field changes over seconds, so the
quasi-static approximation holds, and the wire, a good conductor, carries
essentially no electric field: the whole EMF appears
across the gap.
::::

::::{frame} Example 1: The Induced Voltage
:::{present}
<img src="../../viz/img/L34-ramp.svg"
     alt="Two stacked plots against time in seconds. B rises linearly from 0 at t equals 0 to 0.2 tesla at t equals 3 seconds and then holds. The EMF around the loop is a constant minus 2.09 millivolts between 0 and 3 seconds and zero otherwise."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} $\class{q2}{B}$ rises from zero to $B_0 = 0.2$ T over $t_0 = 3$ s, so the flux grows at a constant rate.
$$\frac{d\class{q2}{B}}{dt} = \frac{B_0}{t_0}$$
:::
:::{step} The EMF is constant during the ramp.
$$\class{q1}{\oint_C \mathbf{E}\cdot d\mathbf{l}} = -\frac{\pi(0.1)^2(0.2)}{3} = -2.09\ \text{mV}$$
:::
:::{step} The resistor carries the whole EMF, and Ohm's law gives its current for the 3 s of the ramp.
:class: result
$$\frac{2.09\ \text{mV}}{1\ \text{k}\Omega} = 2.09\ \mu\text{A}$$
:::
:::{takeaway}
The EMF depends on how fast the flux changes, not on how large it is: after $t_0$ the field is at its largest and the EMF is zero.
:::

Faraday's law gives the EMF as the negative rate of change of the flux
$\pi a^2 B(t)$:

$$\begin{aligned} \oint_C \mathbf{E}\cdot d\mathbf{l} &= -\frac{d}{dt}\left[\pi a^2 B(t)\right] \\ &= -\pi a^2\frac{B_0}{t_0} \\ &= -\frac{\pi(0.1)^2(0.2)}{3} \\ &= -2.09\ \text{mV} \end{aligned}$$

During the ramp the
flux grows at the constant rate $\pi a^2 B_0/t_0$, so the EMF is a
constant $-2.09$ mV for $0 < t < t_0$; before the ramp and after it the flux does not change,
and the EMF is zero. The figure plots $B$ in teal and the EMF in purple. The
minus sign means the current runs clockwise, as the previous frame found. The resistor carries the full
$2.09$ mV, so Ohm's law gives a current of
$2.09\ \text{mV}/1\ \text{k}\Omega = 2.09\ \mu$A for the 3 s of the ramp. The
voltage depends on how fast the flux changes, not on how large it is: at
$t = 5$ s the field is at its largest and the voltage is zero.

Faraday's law also gives the induced electric field itself. We remove the
wire and let the field fill a circular region centered on the $z$ axis. A
circle of radius $r$ about the axis then sees the same field at every point,
so $\mathbf{E}$ has one magnitude all the way around it and points along
$\hat{\boldsymbol{\phi}}$, and during the ramp

$$\begin{aligned} E_\phi\ 2\pi r &= -\pi r^2\ \frac{B_0}{t_0} \\ E_\phi &= -\frac{r}{2}\frac{B_0}{t_0} \\ &= -\frac{0.1}{2}\times\frac{0.2}{3} = -3.33\ \text{mV/m} \quad \text{at } r = a \end{aligned}$$

The field grows in proportion to $r$, and around the circle of radius $a$ it
adds up to $2\pi(0.1)(3.33\ \text{mV/m}) = 2.09$ mV, the voltage the wire
loop delivers to its gap.
::::

::::{frame} Example 2: A Sinusoidal Field
:class: figure-first

:::{present}
<img src="../../viz/img/L34-sine.svg"
     alt="B and the EMF around the loop against time in milliseconds over two periods, each plotted against its own peak. B is a sine wave with a peak of 0.2 tesla. The EMF is a negative cosine with a peak of 39.5 volts, and it reaches its positive peak a quarter period after B does, where B passes through zero."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The same loop sits in a field that varies sinusoidally at $f = 1$ kHz, with $B_0 = 0.2$ T.
$$\class{q2}{B} = B_0\sin\omega t$$
:::
:::{step} Faraday's law differentiates the flux $\pi a^2 B_0\sin\omega t$, with $\omega = 2\pi f = 6283$ rad/s.
$$\class{q1}{\oint_C \mathbf{E}\cdot d\mathbf{l}} = -\pi a^2 B_0\ \omega\cos\omega t$$
:::
:::{step} The amplitude of the EMF is 39.5 V, which drives 39.5 mA through the resistor.
:class: result
$$\pi(0.1)^2(0.2)(6283) = 39.5\ \text{V}$$
:::
:::{takeaway}
The EMF peaks where $B$ passes through zero, because the flux changes fastest there. Its amplitude is $\omega t_0 = 18{,}850$ times the ramp's 2.09 mV.
:::

Example 2 keeps the loop and the resistor and drives the field sinusoidally at $f = 1$ kHz, with the same amplitude
$B_0 = 0.2$ T. The flux is $\pi a^2 B_0\sin\omega t$, with
$\omega = 2\pi f = 6283$ rad/s, and Faraday's law differentiates it:

$$\begin{aligned} B(t) &= B_0\sin\omega t \\ \oint_C \mathbf{E}\cdot d\mathbf{l} &= -\pi a^2 B_0\ \omega\cos\omega t \\ &= -(39.5\ \text{V})\cos\omega t \end{aligned}$$

The EMF follows
$-\cos\omega t$, with amplitude
$\pi a^2 B_0\omega = \pi(0.1)^2(0.2)(6283) = 39.5$ V. The resistor current
has amplitude $39.5\ \text{V}/1\ \text{k}\Omega = 39.5$ mA. The figure plots
$B$ in teal and the EMF in purple, each against its own peak. The voltage is
largest when $B$ passes through zero, where the flux changes fastest, and it
lags $B$ by a quarter period. Compared with Example 1, the same field
amplitude produces about $19{,}000$ times the voltage. The voltage follows the
rate of change of $B$: its peak is $B_0\omega$ here and $B_0/t_0$ during the
ramp, and their ratio is $\omega t_0 = 2\pi(1000)(3) = 18{,}850$. The induced
voltage grows in proportion to frequency, which is why power transformers and
the coupled coils of wireless chargers work with alternating current.
::::

::::{frame} Faraday's Law Finds H
:::{present}
<img src="../../viz/img/L34-pair.svg"
     alt="Axes with x up, z to the right, and y out of the page. At one instant, arrows of E point along plus and minus x and arrows of H along plus and minus y, both varying as one cosine along z, so that E and H are largest at the same places."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We propose $\class{q2}{\mathbf{E}}$ along $\hat{\mathbf{x}}$, in a uniform lossless region with no charge or current.
$$\class{q2}{\mathbf{E}} = \hat{\mathbf{x}}\ E_0\cos(\omega t - \beta z)$$
:::
:::{step} $E_x$ depends only on $z$, so Lesson 17's curl keeps one term, along $\hat{\mathbf{y}}$.
$$\nabla\times\class{q2}{\mathbf{E}} = \hat{\mathbf{y}}\ \frac{\partial E_x}{\partial z} = \hat{\mathbf{y}}\ \beta E_0\sin(\omega t - \beta z)$$
:::
:::{step} Faraday's law sets that curl equal to $-\mu\ \partial\mathbf{H}/\partial t$, and we integrate over time.
$$\class{q1}{\mathbf{H}} = \hat{\mathbf{y}}\ \frac{\beta E_0}{\mu\omega}\cos(\omega t - \beta z)$$
:::
:::{step} $\class{q1}{\mathbf{H}}$ is in phase with $\class{q2}{\mathbf{E}}$ and perpendicular to it. Fingers along $\mathbf{E}$, curled toward $\mathbf{H}$, put the thumb along $+z$.
:class: result
:::

Maxwell's equations also tell us whether a proposed field can exist, and if it
can, what field must accompany it. We take an electric field along
$\hat{\mathbf{x}}$ that varies with $z$ and $t$ as $\cos(\omega t - \beta z)$,
in a region with permittivity $\epsilon$, permeability $\mu$, and no charge or
current. Because $E_x$ depends only on $z$, the only surviving term of the
Cartesian curl from Lesson 17 is the $\hat{\mathbf{y}}$ component
$\partial E_x/\partial z$. Faraday's law sets that curl equal to
$-\mu\ \partial\mathbf{H}/\partial t$:

$$\begin{aligned} \nabla\times\mathbf{E} &= \hat{\mathbf{y}}\ \frac{\partial E_x}{\partial z} \\ &= \hat{\mathbf{y}}\ \beta E_0\sin(\omega t - \beta z) \\ &= -\mu\frac{\partial\mathbf{H}}{\partial t} \\ \mathbf{H} &= \hat{\mathbf{y}}\ \frac{\beta E_0}{\mu\omega}\cos(\omega t - \beta z) \end{aligned}$$

Integrating with respect to time, and
dropping the constant of integration, which would be a static field
unrelated to this one, gives $\mathbf{H}$ along $\hat{\mathbf{y}}$, in phase
with $\mathbf{E}$ and perpendicular to it. The figure draws the pair at one
instant, with $\mathbf{E}$ in teal and $\mathbf{H}$ in purple: $x$ points up,
$z$ to the right, and $y$ out of the page. With the fingers of the right hand
along $\mathbf{E}$ and curled toward $\mathbf{H}$, the thumb points along
$+\hat{\mathbf{z}}$, because $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$.
That is the direction in which the pattern $\cos(\omega t - \beta z)$ moves
as $t$ grows. The two Gauss's laws hold
automatically: $D_x$ does not depend on $x$ and $B_y$ does not depend on $y$,
so both divergences are zero.
::::

::::{frame} The Ampere–Maxwell Law Sets β
:class: chain

:::{step} The curl of $\hat{\mathbf{y}}\ H_y(z, t)$ has one term, along $\hat{\mathbf{x}}$.
$$\nabla\times\mathbf{H} = -\hat{\mathbf{x}}\ \frac{\partial H_y}{\partial z} = -\hat{\mathbf{x}}\ \frac{\beta^2 E_0}{\mu\omega}\sin(\omega t - \beta z)$$
:::
:::{step} With no conduction current, the Ampere–Maxwell law requires that curl to equal $\epsilon\ \partial\mathbf{E}/\partial t$.
$$\epsilon\frac{\partial\mathbf{E}}{\partial t} = -\hat{\mathbf{x}}\ \epsilon\omega E_0\sin(\omega t - \beta z)$$
:::
:::{step} The two sides agree at every point and time only if their coefficients match.
$$\frac{\beta^2}{\mu\omega} = \epsilon\omega \quad\Longrightarrow\quad \beta = \omega\sqrt{\mu\epsilon}$$
:::
:::{step} The amplitudes then have the ratio $\eta$, the intrinsic impedance, which Lesson 37 derives.
:class: result
$$\frac{E_0}{H_0} = \frac{\mu\omega}{\beta} = \sqrt{\frac{\mu}{\epsilon}} = \eta$$
:::
:::{takeaway}
In free space at 100 MHz, $\beta = 2.10$ rad/m, and $E_0 = 1$ V/m comes with $H_0 = 2.65$ mA/m.
:::

The Ampere–Maxwell law is the test. With no conduction current, it
requires $\nabla\times\mathbf{H} = \epsilon\ \partial\mathbf{E}/\partial t$.
The curl of $\hat{\mathbf{y}}\ H_y(z, t)$ has only the component
$-\partial H_y/\partial z$ along $\hat{\mathbf{x}}$:

$$\begin{aligned} \nabla\times\mathbf{H} &= -\hat{\mathbf{x}}\ \frac{\partial H_y}{\partial z} \\ &= -\hat{\mathbf{x}}\ \frac{\beta^2 E_0}{\mu\omega}\sin(\omega t - \beta z) \\ \epsilon\frac{\partial\mathbf{E}}{\partial t} &= -\hat{\mathbf{x}}\ \epsilon\omega E_0\sin(\omega t - \beta z) \\ \beta &= \omega\sqrt{\mu\epsilon} \\ \frac{E_0}{H_0} &= \sqrt{\frac{\mu}{\epsilon}} = \eta \end{aligned}$$

Both sides vary as
$\sin(\omega t - \beta z)$, so they agree at every point and time only if
their coefficients match, $\beta^2/(\mu\omega) = \epsilon\omega$. The pair of
fields therefore satisfies all four of Maxwell's equations only when
$\beta = \omega\sqrt{\mu\epsilon}$, and the ratio of the amplitudes becomes
$\mu\omega/\beta = \sqrt{\mu/\epsilon}$, the intrinsic impedance $\eta$ that
Lessons 6 and 30 quoted and Lesson 37 derives. In free space at 100 MHz, $\beta = 2.10$ rad/m, a wavelength of
$3.00$ m, and a field of $E_0 = 1$ V/m comes with $H_0 = 2.65$ mA/m. This
pair is a uniform plane wave, which Lessons 35 through 37 derive directly from
Maxwell's equations.
::::

::::{frame} Example Problem: H Inside a Capacitor
:::{present}
Circular plates of radius 5 cm hold a uniform field $\mathbf{E} = \hat{\mathbf{z}}\ 10^4\sin(2\pi\times10^6\ t)$ V/m in the air between them.

Find $\mathbf{H}$ between the plates, 2 cm from the axis.

<img src="../../viz/img/L34-capacitor.svg"
     alt="Two circular plates of radius 5 centimeters, one above the other, with the z axis through their centers, a uniform field E pointing up between them, and a point marked 2 centimeters from the axis."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
No conduction current flows in the air, so the Ampere–Maxwell law in integral
form keeps only the displacement term:

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = \frac{d}{dt}\int_S \mathbf{D}\cdot d\mathbf{s}$$

We take $C$ as a circle of radius $r$ about the axis, between the plates,
traversed counterclockwise as seen from $+z$, so the normal of the flat disc
$S$ inside it is $\hat{\mathbf{z}}$. The field is the same all the way around the axis,
so $\mathbf{H}$ has the same magnitude everywhere on $C$ and points along
$\hat{\boldsymbol{\phi}}$, as it did around a wire in Lesson 29. The left side
is $H_\phi\ 2\pi r$. On the right, $\mathbf{D} = \epsilon_0\mathbf{E}$ is
uniform over the disc, so the flux is $\epsilon_0 E\ \pi r^2$:

$$\begin{aligned} H_\phi\ 2\pi r &= \epsilon_0\ \pi r^2\ \frac{\partial E}{\partial t} \\ &= \epsilon_0\ \pi r^2\ \omega E_0\cos\omega t \\ H_\phi &= \frac{\epsilon_0\ \omega E_0\ r}{2}\cos\omega t \end{aligned}$$

The displacement current density has the amplitude

$$\epsilon_0\omega E_0 = 8.854\times10^{-12} \times 2\pi\times10^6 \times 10^4 = 0.556\ \text{A/m}^2$$

the value Lesson 33 found for the same field. At $r = 2$ cm,

$$\begin{aligned} H_\phi &= \frac{0.556 \times 0.02}{2}\cos\omega t \\ &= 5.56\cos\left(2\pi\times10^6\ t\right)\ \ \text{mA/m} \end{aligned}$$

so $\mathbf{H} = \hat{\boldsymbol{\phi}}\ 5.56\cos(2\pi\times10^6\ t)$ mA/m. We
check the amplitude against Lesson 29's field of a wire. The disc of radius
2 cm carries a displacement current with the amplitude

$$i_d = 0.556 \times \pi \times 0.02^2 = 0.699\ \text{mA}$$

and a wire carrying that current makes the same field at 2 cm:

$$\frac{i_d}{2\pi r} = \frac{0.699\times10^{-3}}{2\pi \times 0.02} = 5.56\ \text{mA/m}$$

The field grows in proportion
to $r$ out to the edge of the plates, because a larger circle encloses more
of the displacement current.
:::
::::

::::{frame} Voltage Follows the Turns Ratio
:class: math-under

:::{present}
<img src="../../viz/img/L34-transformer.svg"
     alt="A rectangular magnetic core with a winding of N1 turns on the left leg and N2 turns on the right leg. A dashed line for the core flux Phi runs clockwise through both legs. The current i1 enters the positive top terminal of the left winding, and i2 leaves the positive top terminal of the right winding. The terminal voltages are v1 and v2."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **transformer** is two windings on one core. Its high $\mu_r$ keeps the flux $\class{q2}{\Phi}$ in the core, through every turn (Lesson 31).
:::
:::{step} With the right fingers curled along $i_1$ in the turns, the thumb points up the left leg, the way $\class{q2}{\Phi}$ goes.
:::
:::{step} Faraday's law gives each turn an EMF of $d\Phi/dt$, and the turns of each winding add in series.
$$v_1 = \class{q1}{N_1}\frac{d\class{q2}{\Phi}}{dt}, \qquad v_2 = \class{q1}{N_2}\frac{d\class{q2}{\Phi}}{dt}$$
:::
:::{step} Both windings link the same flux, so dividing eliminates it.
:class: result
$$\frac{v_2}{v_1} = \frac{\class{q1}{N_2}}{\class{q1}{N_1}}$$
:::
:::{takeaway}
The voltage ratio is the turns ratio at every instant, whatever the shape of the waveform, as long as the flux changes.
:::

A **transformer** is two windings on one closed core. Lesson 31 showed that a
core with $\mu_r$ in the thousands draws the magnetic field into itself, so
nearly all of the flux $\Phi$ stays in the core and passes through every turn
of both windings. We model the ideal case, in which all of the flux stays in
the core and the windings have no resistance. The figure draws the flux in
teal and the two windings in purple. The current $i_1$ enters the top
terminal of winding 1 and crosses the front of the left leg from left to
right. With the fingers of the right hand curled along the current in the
turns, the thumb points up the left leg, so the flux of $i_1$ runs clockwise
around the core in the figure. Each turn of winding 1 is a
closed path around the core, and Faraday's law gives an EMF of
$d\Phi/dt$ in magnitude around it. The wire has no resistance, so it carries
no electric field, and as in Example 1 the whole EMF appears between
the ends of the winding. The $N_1$ turns are in series, so their
voltages add to $v_1 = N_1\ d\Phi/dt$ at the terminals. Winding 2 links the
same flux, so $v_2 = N_2\ d\Phi/dt$:

$$\begin{aligned} v_1 &= N_1\frac{d\Phi}{dt} \\ v_2 &= N_2\frac{d\Phi}{dt} \\ \frac{v_2}{v_1} &= \frac{N_2}{N_1} \end{aligned}$$

For the signs, we wind both windings
the same way around the core's flux and mark as positive the terminal of each
that a growing $\Phi$ makes positive, so $v_1$ and $v_2$ are positive
together; the figure marks those terminals. Lenz's law checks the secondary:
a growing $\Phi$ makes $v_2$ positive and drives $i_2$ out of the top
terminal and through a load, and that current crosses the front of the right
leg from left to right, so its own flux points up the right leg, against the
growing flux that runs down it. Dividing eliminates the flux. The voltage
ratio is the turns ratio, and it holds at every instant, whatever the shape of
the waveform, as long as the flux changes.
::::

::::{frame} Current Follows the Inverse Ratio
:::{present}
<img src="../../viz/img/L34-transformer-path.svg"
     alt="The same core and windings. A dashed path of length l sub c runs clockwise through the middle of the core, and its normal n-hat points into the page. In the window, the turns of winding 1 carry current into the page beside the left leg, and the turns of winding 2 carry current out of the page beside the right leg."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} $\mathbf{H}$ added up around the core path $\class{q1}{\ell_c}$ equals the current through the window. Fingers along the path put the thumb into the page.
:::
:::{step} $i_1$ crosses the window into the page $N_1$ times, and $i_2$ comes back out $N_2$ times.
$$H\class{q1}{\ell_c} = N_1 i_1 - N_2 i_2$$
:::
:::{step} With $B = \mu H$ and $\Phi = BA$, a finite flux needs almost no net current when $\mu$ is very large.
$$N_1 i_1 - N_2 i_2 = \frac{\Phi\ \class{q1}{\ell_c}}{\mu A} \to 0$$
:::
:::{step} The current ratio is the inverse of the turns ratio, so the power in equals the power out.
:class: result
$$\frac{i_2}{i_1} = \frac{N_1}{N_2}, \qquad v_1 i_1 = v_2 i_2$$
:::

The currents come from Ampere's law around the dashed path of length
$\ell_c$ through the core, drawn in purple. At 60 Hz the wavelength is about 5000 km, so the
displacement current in the core is negligible, and the quasi-static Ampere's
law of Lesson 29 applies: $\mathbf{H}$ added up around the path equals the
current through the surface it bounds, which is the core's window. We travel
the path clockwise, the way the flux goes, so with the right fingers curled
along it the thumb, and the normal of the window, point into the page.
Winding 1 carries $i_1$ through the window into the page $N_1$ times. Winding 2 turns the same way, but the figure draws
$i_2$ leaving its positive terminal while $i_1$ enters its own, so $i_2$
crosses the window $N_2$ times in the opposite sense, out of the page. If $H$ is uniform along
the path, the sum around it is $H\ell_c$. With $B = \mu H$ and $\Phi = BA$ for
a core of cross-sectional area $A$, the sum is
$\Phi\ell_c/(\mu A)$:

$$\begin{aligned} H\ell_c &= N_1 i_1 - N_2 i_2 \\ N_1 i_1 - N_2 i_2 &= \frac{\Phi\ \ell_c}{\mu A} \to 0 \\ \frac{i_2}{i_1} &= \frac{N_1}{N_2} \\ v_1 i_1 &= v_2 i_2 \end{aligned}$$

A finite flux needs almost no net current when $\mu$ is
very large, so in the ideal transformer, with $\mu \to \infty$, the two terms balance. The current
ratio is the inverse of the turns ratio, and multiplying the two ratios shows
that the power into winding 1 equals the power out of winding 2: the ideal
transformer stores and dissipates nothing.
::::

::::{frame} Worked Example: A 120 V to 12 V Transformer
:::{present}
<img src="../../viz/img/L34-core.svg"
     alt="The flux density in the core over one period of the 60 hertz line. In a core of area 6 square centimeters it is a sine wave that peaks at 1.25 tesla, below the saturation band from 1.5 to 1.7 tesla. In a core of 4 square centimeters it would peak at 1.88 tesla, above the band."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The turns ratio is $120/12 = 10$, so $N_1 = 600$ needs $N_2 = 60$. A $6\ \Omega$ load draws $I_2$, and $I_1$ follows the inverse ratio.
$$I_2 = \frac{12}{6} = 2\ \text{A}, \qquad I_1 = 2\times\frac{60}{600} = 0.2\ \text{A}$$
:::
:::{step} Integrating $v_1 = N_1\ d\Phi/dt$ at 60 Hz gives the peak flux, with $V_\text{1,pk} = 120\sqrt{2} = 169.7$ V.
$$\Phi_\text{pk} = \frac{V_\text{1,pk}}{N_1\omega} = \frac{169.7}{(600)(377)} = 0.750\ \text{mWb}$$
:::
:::{step} Dividing by the core's area of $6\ \text{cm}^2$ gives the peak flux density.
:class: result
$$\class{q2}{B_\text{pk}} = \frac{\Phi_\text{pk}}{A} = 1.25\ \text{T}$$
:::
:::{takeaway}
A $4\ \text{cm}^2$ core would need 1.88 T, above the 1.5 to 1.7 T where silicon steel saturates.
:::

:::{admonition} Worked example — sizing a power transformer
:class: tip
A transformer steps a $120$ V rms, $60$ Hz line down to $12$ V rms for a
$6\ \Omega$ load. The turns ratio is $120/12 = 10$, so with $N_1 = 600$ the
secondary needs $N_2 = 60$ turns. The load draws $I_2 = 12/6 = 2$ A, the
primary draws $I_1 = 2\times60/600 = 0.2$ A, and both sides carry
$P = 24$ W.

The core must carry the flux that Faraday's law requires. With
$v_1 = V_\text{1,pk}\cos\omega t$ and $v_1 = N_1\ d\Phi/dt$, integrating gives
$\Phi = (V_\text{1,pk}/N_1\omega)\sin\omega t$, so the peak flux is
$V_\text{1,pk}/(N_1\omega)$. The peak line voltage is
$120\sqrt{2} = 169.7$ V and $\omega = 2\pi(60) = 377$ rad/s, so
$\Phi_\text{pk} = 0.750$ mWb. Through a core of area $6\ \text{cm}^2$, the
peak flux density is $1.25$ T. Silicon-steel cores **saturate** near $1.5$
to $1.7$ T: by then the field has lined up nearly all of the iron's atomic
magnetic moments (Lesson 31), so more $H$ adds little $B$, $\mu$ falls, and
the ideal model fails. A $4\ \text{cm}^2$
core would need $1.88$ T, which is why the design uses the larger core or more
primary turns. The flux does not depend on the load, because $v_1$ alone sets
it.
:::

The figure plots the flux density over one period: the $6\ \text{cm}^2$
core in teal, the $4\ \text{cm}^2$ core as a dashed gray line, and the band
from 1.5 to 1.7 T where the steel saturates.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Gauss's law | Charge is the source of $\mathbf{D}$ | $\nabla\cdot\mathbf{D} = \rho_v$ |
| Gauss's law for magnetism | No magnetic charge | $\nabla\cdot\mathbf{B} = 0$ |
| Faraday's law | A changing $\mathbf{B}$ creates an $\mathbf{E}$ that curls around it | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ |
| Ampere–Maxwell law | Current and a changing $\mathbf{D}$ drive $\mathbf{H}$ | $\nabla\times\mathbf{H} = \mathbf{J} + \partial\mathbf{D}/\partial t$ |
| Continuity | The set conserves charge | $\nabla\cdot\mathbf{J} = -\partial\rho_v/\partial t$ |
| Static limit | $\partial/\partial t = 0$ | The laws of Modules 2 and 3 |
| Material relations | Uniform material | $\mathbf{D} = \epsilon\mathbf{E}$, $\mathbf{B} = \mu\mathbf{H}$, $\mathbf{J} = \sigma\mathbf{E}$ |
| Induced voltage | Loop of fixed area $A$ in uniform $B(t)$ | $\vert v\vert = A\ \vert dB/dt\vert$ |
| Plane-wave pair | $\hat{\mathbf{x}}\ E$ and $\hat{\mathbf{y}}\ H$ along $z$ | $\beta = \omega\sqrt{\mu\epsilon}$, $E/H = \eta$ |
| Ideal transformer | Shared core flux | $v_2/v_1 = N_2/N_1$, $i_2/i_1 = N_1/N_2$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L34_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L34_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 35**: Maxwell's equations in phasor form, decoupled into a wave equation for $\mathbf{E}$ alone.
- **Lesson 36**: its solutions, including waves in lossy material.
:::

Today we collected Maxwell's equations in integral and point form and saw
that the set conserves charge. The field
pair we checked was a wave traveling along $z$ at
$\omega/\beta = 1/\sqrt{\mu\epsilon}$, and we found it by guessing. Lesson 35
removes the guess: in a region with no charge or current, it writes the
equations in the phasor form of Lesson 2 and combines the two curl equations
into one wave equation for $\mathbf{E}$, the field counterpart of the
transmission-line wave equation of Lesson 4. Lesson 36 solves it.

Before Lesson 35, read sections 9.1 and 9.2 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
