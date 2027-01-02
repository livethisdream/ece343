---
frame_view: true
---

# L27 - Current Density, Conductivity, and Resistance

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Current Density, Conductivity, and Resistance</h1>

<div class="title-rule"></div>

Today we describe current at a point and derive the resistance of a conductor from it.

Module 3: Magnetostatics · Lesson 27

<div class="title-hero"><img src="../../viz/img/L27-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '6'">
  <li>I can calculate the total current through a surface area given a current distribution.</li>
  <li>I can use Ohm's Law for electromagnetics to calculate the relationship between a current distribution and an electric field.</li>
  <li>I can articulate and identify what makes a material a good conductor and how conductivity relates to resistance.</li>
</ol>

:::{depth}
Module 2 held every charge still. Module 3 lets charge move at a steady rate,
and steady currents produce the magnetic field that the rest of the module
studies. Before we reach the magnetic field, we need a way to describe current
at a point inside a conductor, not only as a number on an ammeter. That
description is the **current density**, and integrating it over a surface
gives the current through that surface. Next we find what makes charge move
in a material: an electric field, related to the current density by Ohm's law
in point form, with the material's **conductivity** as the constant of
proportionality. The conductivity separates good conductors from insulators,
and integrating the point form over a wire recovers the resistance of circuit
theory. The same method applied to a coaxial cable gives the conductance
$G'$ that Lesson 3 put in the lumped-element model.
:::
::::

::::{frame} Static Charge to Steady Current
:class: figure-first

:::{present}
<img src="../../viz/img/L27-static-steady.svg"
     alt="Three panels. First, a metal bar on its own, labeled E equals zero. Second, the same bar connected across a battery, with a field E pointing along the bar from the positive end to the negative end. Third, the same circuit with a current I flowing around the loop and through the bar."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} **Lesson 24**: in electrostatics the free charge in a conductor settles until $\mathbf{E} = 0$ inside.
:::
:::{step} A battery holds a field $\class{q2}{\mathbf{E}}$ inside the wire, and the field pushes the free charge.
:::
:::{step} The charge flows as a current. A **steady** current does not change with time.
:class: result
:::

Lesson 24 showed that the free charge in a conductor rearranges itself until
the field inside is zero, and then nothing moves. A battery prevents that
equilibrium. It keeps one end of a wire at a higher potential than the other,
so a field persists inside the metal and keeps pushing the free charge along
it. The charge flows as a current, and as long as the battery holds its
voltage, the current stays constant. A **steady current** is the subject of
this module: charge moves, but the amount of charge at every point stays the
same, so the field it produces does not change with time either. Module 4
lifts that restriction.
::::

::::{frame} Current Density
:class: math-under

:::{present}
<img src="../../viz/img/L27-charge-tube.svg"
     alt="Side view of a small area delta S seen edge-on, with unit normal n-hat pointing right. Positive charges move with velocity u, tilted upward from the normal. The charges inside a slanted tube of slant length u delta t behind the area all cross it in the time delta t. The height of the tube measured along n-hat is u dot n-hat delta t."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Charge of density $\rho_v$ moves with velocity $\class{q2}{\mathbf{u}}$ toward a small area $\class{q1}{\Delta S}$ whose unit normal is $\class{q1}{\hat{\mathbf{n}}}$.
:::
:::{step} In a time $\Delta t$, every charge in the slanted tube crosses the area. The tube's height along the normal sets its volume.
$$\Delta Q = \rho_v\ \left(\class{q2}{\mathbf{u}}\cdot\class{q1}{\hat{\mathbf{n}}}\ \Delta t\right)\ \class{q1}{\Delta S}$$
:::
:::{step} We divide by $\Delta t$ to get the current through the area.
$$\Delta I = \Delta Q/\Delta t = \left(\rho_v\ \class{q2}{\mathbf{u}}\right)\cdot\class{q1}{\hat{\mathbf{n}}\ \Delta S}$$
:::
:::{step} The vector that multiplies $\hat{\mathbf{n}}\ \Delta S$ is the **current density**, in $\text{A/m}^2$.
:class: result
$$\mathbf{J} = \rho_v\ \class{q2}{\mathbf{u}}$$
:::
:::{takeaway}
$\mathbf{J}$ points along the motion of positive charge, and its magnitude is the current per unit area.
:::

To describe current at a point, we picture a small flat area $\Delta S$, with
unit normal $\hat{\mathbf{n}}$, inside a region where charge of volume
density $\rho_v$ moves with velocity $\mathbf{u}$, teal in the figure. The figure shows the area, in purple,
edge-on. In a short time $\Delta t$, each charge travels a distance
$u\ \Delta t$ along $\mathbf{u}$. The charges that cross $\Delta S$ in that
time are exactly the ones that start inside the tube behind it: its end is
$\Delta S$, and its sides run parallel to $\mathbf{u}$ for the slant length
$u\ \Delta t$. Charges farther back do not reach the area in time, and
charges already past it have crossed. Counting the charge in the tube gives
the charge that crosses the area, and dividing by $\Delta t$ gives the current.

The slanted tube has the same volume as a straight
tube with the same end $\Delta S$ and the same height, measured along the
normal. The tilt shortens that height: the slant length is $u\ \Delta t$, and
its component along $\hat{\mathbf{n}}$ is $\mathbf{u}\cdot\hat{\mathbf{n}}\ \Delta t$,
so the volume is $\left(\mathbf{u}\cdot\hat{\mathbf{n}}\ \Delta t\right)\Delta S$.
The charge in the tube is the volume density times that volume. Dividing by
$\Delta t$ gives the current through $\Delta S$, and the factor
$\rho_v\mathbf{u}$ that multiplies $\hat{\mathbf{n}}\ \Delta S$ is the
**current density** $\mathbf{J}$, in amperes per square meter. It is a vector:
it points along the motion of positive charge, and its magnitude is the
current per unit area through a surface perpendicular to it.
::::

::::{frame} Current Is the Flux of J
:::{present}
<img src="../../viz/img/L27-flux.svg"
     alt="A surface S seen at an angle. The current density J crosses it as a set of parallel arrows. Shading marks one small element of the surface, and its vector d s points along the normal to the surface there."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We divide a surface $S$ into small pieces. Each has a vector $\class{q1}{d\mathbf{s}} = \hat{\mathbf{n}}\ ds$ along its normal and carries the current $\class{q2}{\mathbf{J}}\cdot\class{q1}{d\mathbf{s}}$.
:::
:::{step} We add the currents through all of the pieces.
:class: result
$$I = \int_S \class{q2}{\mathbf{J}}\cdot\class{q1}{d\mathbf{s}}$$
:::
:::{step} We choose the direction of $\class{q1}{d\mathbf{s}}$. A negative $I$ means the current flows the other way.
:::
:::{takeaway}
Lesson 20 took the same flux integral of $\mathbf{D}$ and found charge. The flux of $\mathbf{J}$ is current.
:::

A large surface is a collection of small pieces, and the current through it is
the sum of the currents through the pieces. Each piece, purple in the figure, contributes
$\mathbf{J}\cdot\hat{\mathbf{n}}\ ds$, and in the limit of small pieces the sum
becomes the surface integral of the current density, teal in the figure. This is the same flux
integral that Lesson 20 used for $\mathbf{D}$ in Gauss's law, now applied to
$\mathbf{J}$: the current through a surface is the flux of the current density
through it. We choose the direction of $d\mathbf{s}$ when we set up the
problem, and a negative $I$ means the current flows opposite to the direction
we chose.
::::

::::{frame} Worked Example: Current in a Wire
:class: compare

:::{step} A wire of radius $a$ carries $\class{q2}{\mathbf{J}} = \hat{\mathbf{z}}\ J_z$. We sum over rings of area $\class{q1}{2\pi\rho\ d\rho}$.
<img src="../../viz/img/L27-wire-ring.svg"
     alt="The round cross section of a wire of radius a, seen end-on, with the current density J coming out of the page. Shading marks a thin ring of radius rho and width d rho.">

$$I = \int_0^a J_z\ \class{q1}{2\pi\rho\ d\rho}$$
:::
:::{step} A uniform $J_z = 8\ \text{A/m}^2$, with $a = 3$ mm, comes out of the integral.
<img src="../../viz/img/L27-wire-uniform.svg"
     alt="The cross section filled with current-density markers of equal size, all pointing out of the page.">

$$I = \pi a^2 J_z = 226\ \mu\text{A}$$
:::
:::{step} The current crowds outward: $J_z = J_0\ \rho/a$.
:class: result
<img src="../../viz/img/L27-wire-edge.svg"
     alt="The cross section with current-density markers that grow from nothing at the center to full size at the surface.">

$$I = \tfrac{2\pi J_0}{a}\int_0^a \rho^2\ d\rho = \tfrac{2}{3}\pi a^2 J_0$$
:::
:::{takeaway}
Current is $J$ times the area only for a uniform $\mathbf{J}$.
:::

:::{admonition} Worked example — uniform and nonuniform current in a round wire
:class: tip
A wire of radius $a$ lies along the $z$ axis, and we want the current through
its cross section, with $d\mathbf{s} = \hat{\mathbf{z}}\ \rho\ d\rho\ d\phi$ in
cylindrical coordinates from Lesson 17. The current density points along
$\hat{\mathbf{z}}$, so $\mathbf{J}\cdot d\mathbf{s} = J_z\ \rho\ d\rho\ d\phi$.
When $J_z$ does not depend on $\phi$, the $\phi$ integral gives $2\pi$.

For the uniform case from the Spring 2025 slides, $J_z = 8\ \text{A/m}^2$ and
$a = 3$ mm:

$$I = 2\pi J_z \int_0^a \rho\ d\rho = 2\pi J_z \frac{a^2}{2} = \pi a^2 J_z = \pi \times \left(3 \times 10^{-3}\right)^2 \times 8 = 2.26 \times 10^{-4}\ \text{A} = 226\ \mu\text{A}$$

Now suppose the current crowds toward the surface, as Lessons 3 and 5
described for high frequencies, with $J_z = J_0\ \rho/a$. The integral is

$$I = \frac{2\pi J_0}{a}\int_0^a \rho^2\ d\rho = \frac{2\pi J_0}{a}\frac{a^3}{3} = \frac{2}{3}\pi a^2 J_0$$

With $J_0 = 2\ \text{A/mm}^2 = 2 \times 10^6\ \text{A/m}^2$ and $a = 1$ mm, the
current is $4.19$ A, two thirds of the $6.28$ A that the same peak density
would carry if it filled the wire uniformly, so for a nonuniform $\mathbf{J}$ we
integrate rather than multiply by the area.
:::
::::

::::{frame} Continuity of Steady Current
:class: chain

:::{step} No process creates or destroys charge, so the current out of a closed surface $S$ drains the charge inside it.
$$\oint_S \mathbf{J}\cdot d\mathbf{s} = -\frac{dQ_\text{encl}}{dt}$$
:::
:::{step} A steady current lets no charge pile up, so the enclosed charge is constant.
$$\oint_S \mathbf{J}\cdot d\mathbf{s} = 0$$
:::
:::{step} Lesson 17's divergence theorem turns the flux into an integral over the volume $V$ inside $S$.
$$\int_V \nabla\cdot\mathbf{J}\ dv = 0$$
:::
:::{step} The integral is zero for every volume, so the integrand is zero at every point.
:class: result
$$\nabla\cdot\mathbf{J} = 0$$
:::
:::{takeaway}
This is Kirchhoff's current law for any closed surface. Lesson 29 needs the point form.
:::

No process creates or destroys charge, so the net current flowing out through a closed surface
equals the rate at which the charge inside decreases. For a steady current,
charge cannot pile up anywhere, because a growing pile would change the field
with time; the enclosed charge is constant, and the net current out of every
closed surface is zero. This is Kirchhoff's current law from Lesson 3, applied
to any closed surface instead of a circuit node. The divergence theorem from
Lesson 17 turns the surface integral into a volume integral of
$\nabla\cdot\mathbf{J}$, and an integral that is zero over every volume
requires the integrand to be zero at every point. Lesson 29 needs this point
form, and Lesson 33 removes the steady assumption.
::::

::::{frame} Ohm's Law in Point Form
:class: math-under

:::{present}
<img src="../../viz/img/L27-drift.svg"
     alt="A free electron in a lattice of ions. Its path is a zigzag of short curved segments between collisions with the ions. The field E points to the right, and the net drift u of the electron points to the left, opposite to E."
     style="max-width: 470px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A field $\class{q2}{\mathbf{E}}$ pushes each free electron, of mass $m$, with force $-e\mathbf{E}$. A collision every $\tau$ seconds, on average, erases its directed motion.
:::
:::{step} The electrons **drift** opposite to the field, with **mobility** $\mu_e = e\tau/m$.
$$\class{q1}{\mathbf{u}} = -\frac{e\tau}{m}\class{q2}{\mathbf{E}} = -\mu_e\class{q2}{\mathbf{E}}$$
:::
:::{step} With $n$ free electrons per cubic meter, $\rho_v = -ne$, and the two minus signs cancel.
$$\mathbf{J} = \rho_v\ \class{q1}{\mathbf{u}} = \left(-ne\right)\left(-\mu_e\class{q2}{\mathbf{E}}\right) = \sigma\class{q2}{\mathbf{E}}$$
:::
:::{step} This is **Ohm's law in point form**. The constant is the **conductivity** $\sigma = ne\mu_e$, in S/m.
:class: result
:::
:::{takeaway}
The current density points along the field, whatever the sign of the carriers.
:::

In a metal, each atom releases about one electron that moves freely through
the crystal. A field pushes each free electron, of mass $m$, with the force
$-e\mathbf{E}$, so between collisions its velocity changes at the rate
$-e\mathbf{E}/m$. Each collision with the vibrating lattice scatters the
electron in a random direction, which erases its directed motion. With an
average time $\tau$ between collisions, the directed velocity the field adds
averages to $-e\tau\mathbf{E}/m$, while the random parts average to zero. The
result is a **drift velocity**, purple in the figure, proportional to the
field, teal, and opposite to it,
$\mathbf{u} = -\mu_e\mathbf{E}$, where the **mobility**
$\mu_e = e\tau/m$, in $\text{m}^2/(\text{V}\cdot\text{s})$, measures how
easily the electrons move. The charge density of the free electrons is
$\rho_v = -ne$. The two minus
signs cancel, so the current density points along $\mathbf{E}$ and is
proportional to it. This is **Ohm's law in point form**, and the constant of
proportionality is the **conductivity** $\sigma$, in siemens per meter:

$$\sigma = ne\mu_e = \frac{ne^2\tau}{m}$$
::::

::::{frame} Worked Example: Drift in Copper
:class: chain

:::{step} A copper wire of cross section $A = 1\ \text{mm}^2$ carries $1$ A, spread uniformly.
$$J = \frac{I}{A} = \frac{1}{10^{-6}} = 1.0 \times 10^6\ \text{A/m}^2$$
:::
:::{step} Copper has $\sigma = 5.8 \times 10^7$ S/m, so a small field drives this current.
$$E = \frac{J}{\sigma} = \frac{10^6}{5.8 \times 10^7} = 17.2\ \text{mV/m}$$
:::
:::{step} Copper has $n = 8.5 \times 10^{28}$ free electrons per cubic meter, and each carries $e = 1.602 \times 10^{-19}$ C.
:class: result
$$u = \frac{J}{ne} = 0.073\ \text{mm/s}$$
:::
:::{takeaway}
The electrons drift a quarter of a meter per hour. The signal is the wave of Lesson 4, which crosses a meter of cable in nanoseconds.
:::

:::{admonition} Worked example — the field and the drift speed in a wire
:class: tip
A current of $1$ A flows uniformly through a copper wire of cross section
$A = 1\ \text{mm}^2 = 10^{-6}\ \text{m}^2$. The current density is
$J = I/A = 10^6\ \text{A/m}^2$. Copper has $\sigma = 5.8 \times 10^7$ S/m, so
the field that drives this current is

$$E = \frac{J}{\sigma} = \frac{10^6}{5.8 \times 10^7} = 0.0172\ \text{V/m} = 17.2\ \text{mV/m}$$

A meter of this wire drops only $17.2$ mV at $1$ A, which is why we treat
copper wiring as an ideal conductor in circuits. Copper has
$n = 8.5 \times 10^{28}$ free electrons per cubic meter, so the drift speed is

$$u = \frac{J}{ne} = \frac{10^6}{8.5 \times 10^{28} \times 1.602 \times 10^{-19}} = 7.3 \times 10^{-5}\ \text{m/s}$$

The electrons drift at $0.073$ mm/s, about a quarter of a meter per hour. A
signal still crosses a meter of cable in nanoseconds, because the signal is
the wave of Lesson 4 traveling along the line, not the motion of any one
electron. The same numbers give copper's mobility,
$\mu_e = \sigma/(ne) = 4.3 \times 10^{-3}\ \text{m}^2/(\text{V}\cdot\text{s})$,
and from $\mu_e = e\tau/m$ the average time between collisions is
$\tau = m\mu_e/e = 2.4 \times 10^{-14}$ s.
:::
::::

::::{frame} Conductivity of Common Materials
:class: big-figure

:::{present}
<img src="../../viz/img/L27-conductivity.svg"
     alt="Horizontal bar chart of conductivity on a logarithmic axis. Copper at 5.8 times 10 to the 7, gold at 4.4 times 10 to the 7, aluminum at 3.7 times 10 to the 7, iron at 1.0 times 10 to the 7, and carbon at 1.3 times 10 to the 5 lie above the good-conductor line at 10 to the 5 siemens per meter. Seawater at 4, tap water at 10 to the minus 2, silicon at 4.4 times 10 to the minus 4, dry soil at 10 to the minus 4, and distilled water at 6 times 10 to the minus 6 lie below it. A second line marks a good insulator at 10 to the minus 10, and a marker shows the RG-58 dielectric at 100 megahertz."
     style="max-width: 640px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Conductivity spans more than twenty orders of magnitude, so the axis is logarithmic.
:::
:::{step} A **good conductor** has $\class{q1}{\sigma > 10^5}$ S/m. The metals sit near $10^7$ S/m.
:::
:::{step} A **good insulator** has $\sigma < 10^{-10}$ S/m. Free space has $\sigma = 0$.
:class: result
:::

Conductivity spans more orders of magnitude than almost any other material
property. The metals sit near $10^7$ S/m, with copper the best of the common
ones and aluminum close behind. Carbon conducts well enough to make
resistors. Seawater conducts because its dissolved salt supplies ions that
carry charge, and tap water conducts less because it carries less salt;
distilled water, with almost no ions, conducts very little. Pure silicon
sits below seawater. Good insulators such as glass and polyethylene fall
below $10^{-10}$ S/m, left of the gray dashed line, and free space, with
no charge to move, has $\sigma = 0$. The two thresholds, of which the figure draws the good-conductor one in purple, are conventions, the
ones Ellingson's Chapter 6 uses, not physical boundaries. Lesson 33 compares
the conduction current $\sigma E$ with the displacement current
$\omega\epsilon E$, and the comparison gives the thresholds a meaning: for
copper at 100 MHz, $\sigma/(\omega\epsilon_0) = 5.8 \times 10^7/(5.6 \times 10^{-3}) = 1.0 \times 10^{10}$,
so the conduction current dominates completely. The gray triangle marks the RG-58
dielectric at 100 MHz, which the last frames of this lesson compute. It sits
far to the right of polyethylene's DC value because it is an effective
conductivity that accounts for the dielectric's loss at 100 MHz, not a
current of free charge.
::::

::::{frame} What Makes a Good Conductor
:class: compare

:::{step} Each copper atom frees about one electron: $n = 8.5 \times 10^{28}\ \text{m}^{-3}$, with $\mu_e = 0.0043\ \text{m}^2/(\text{V}\cdot\text{s})$.
<img src="../../viz/img/L27-carriers-copper.svg"
     alt="A block of copper: a lattice of ions with one free electron beside every ion.">

$$\sigma = ne\mu_e = 5.8 \times 10^7\ \text{S/m}$$
:::
:::{step} Pure silicon has few electrons and as many **holes**: $n = p = 1.5 \times 10^{16}\ \text{m}^{-3}$, with $\mu_n = 0.14$ and $\mu_p = 0.045$.
:class: result
<img src="../../viz/img/L27-carriers-silicon.svg"
     alt="A block of silicon: the same lattice with only two free electrons and two holes.">

$$\sigma = e\left(n\mu_n + p\mu_p\right) = 4.4 \times 10^{-4}\ \text{S/m}$$
:::
:::{takeaway}
Silicon's carriers are more mobile, but copper has more than $10^{12}$ times as many. The number of free carriers decides.
:::

A semiconductor carries current with two kinds of carrier: free electrons, of
density $n$ and mobility $\mu_n$, and holes, the vacancies an electron leaves
behind, which move as positive charges, red rings in the figure, with density $p$ and mobility $\mu_p$.
Each kind adds its own term to the conductivity. Pure silicon at room
temperature has $1.5 \times 10^{16}$ of each per cubic meter, so
$\sigma = 1.602 \times 10^{-19} \times 1.5 \times 10^{16} \times (0.14 + 0.045) = 4.4 \times 10^{-4}$
S/m. Silicon's electrons are about 30 times more mobile than copper's, yet
copper conducts $10^{11}$ times better, because it has more than $10^{12}$
times as many carriers. The number of free carriers decides whether
a material is a good conductor; the mobility adjusts the result within each
class.
::::

::::{frame} Resistance of a Wire
:::{present}
<img src="../../viz/img/L27-wire.svg"
     alt="A straight wire of length l along the z axis, held at plus V at the end z equals zero and at zero at the end z equals l. The uniform field E and the current density J equal sigma E point along the axis from the high end to the low end, and a label names the end face as the cross section A."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A uniform wire carries a steady current, so $\class{q2}{\mathbf{E}} = \hat{\mathbf{z}}\ E$ is the same everywhere inside it.
:::
:::{step} Lesson 22's line integral, from the low end to the high end, gives the voltage.
$$V = -\int_{\ell}^{0} \class{q2}{E}\ dz = \class{q2}{E}\ell$$
:::
:::{step} The current is the flux of $\class{q2}{\mathbf{J}} = \sigma\mathbf{E}$ through the cross section $\class{q1}{A}$.
$$I = \int_{\class{q1}{A}} \sigma \class{q2}{E}\ ds = \sigma \class{q2}{E} \class{q1}{A}$$
:::
:::{step} We divide, and the field cancels.
:class: result
$$R = \frac{V}{I} = \frac{E\ell}{\sigma E A} = \frac{\ell}{\sigma A}$$
:::
:::{takeaway}
Resistance grows with length and falls with conductivity and area. The field we assumed does not appear in it.
:::

A wire of length $\ell$ and radius $a$, with conductivity $\sigma$, has its end
at $z = 0$ held at voltage $V$ and its end at $z = \ell$ at zero. The current
density is $\sigma\mathbf{E}$ and points along the wire. With a steady
current, the same current crosses every cross section, because
$\nabla\cdot\mathbf{J} = 0$ allows no charge to collect between them; every
cross section has the same area, so $\mathbf{J}$, and with it $\mathbf{E}$,
has the same magnitude all along the wire. To find how the field varies
across a cross section, we use the potential. The conductivity is uniform, so
$\nabla\cdot\mathbf{J} = 0$ gives $\nabla\cdot\mathbf{E} = 0$, and with
$\mathbf{E} = -\nabla V$ the potential inside the metal satisfies the Laplace
equation of Lesson 23. The potential is $V$ on one end and zero on the other,
and no current crosses the side surface, so the field has no component normal
to it. The potential that falls linearly along the wire,

$$V(z) = V\left(1 - \frac{z}{\ell}\right)$$

satisfies Laplace's equation and all three conditions, and its field is the
uniform axial field $\hat{\mathbf{z}}\ V/\ell$. It is also the only
solution. Lesson 23 proved uniqueness for a boundary held at given potentials
by showing that the surface integral of $W\ \nabla W\cdot d\mathbf{s}$
vanishes, where $W$ is the difference of two solutions. Here $W = 0$ on the
two ends, and $\nabla W$ has no normal component on the side, so the same
integral vanishes and the same proof applies. The field is therefore a
constant $\hat{\mathbf{z}}\ E$ throughout the metal, uniform across each cross
section at DC, and we can find the voltage and the current from it.

The voltage of the $z = 0$ end relative to the $z = \ell$ end is the line
integral from Lesson 22,

$$V_B - V_A = -\int_A^B \mathbf{E}\cdot d\mathbf{l}$$

taken from $A$, the low end at $z = \ell$, to $B$, the high end at $z = 0$,
with $d\mathbf{l} = \hat{\mathbf{z}}\ dz$. Reversing the limits cancels the minus
sign, and the voltage is the field times the length. The current is the flux
of $\mathbf{J} = \sigma E\ \hat{\mathbf{z}}$ through the cross section, purple in the figure, of area
$A = \pi a^2$, and since $\mathbf{J}$ is uniform, the integral is $\sigma E A$.
The ratio of voltage to current is the resistance. The field cancels, which
confirms that the resistance depends only on the material and the geometry: it
grows with length and falls with conductivity and cross-sectional area.
::::

::::{frame} Worked Example: The RG-58 Center Conductor
:class: compare

:::{step} At DC the current fills the copper, $a = 0.405$ mm, so the area is $\class{q2}{\pi a^2}$.
<img src="../../viz/img/L27-skin-dc.svg"
     alt="The round cross section of the center conductor, radius a, shaded all the way across.">

$$R' = \frac{1}{\sigma\ \class{q2}{\pi a^2}} = 33.5\ \text{m}\Omega/\text{m}$$
:::
:::{step} At 100 MHz the current flows within a **skin depth** $\delta = 6.6\ \mu$m of the surface, so the area is $\class{q2}{2\pi a\delta}$.
:class: result
<img src="../../viz/img/L27-skin-rf.svg"
     alt="The same cross section with only a thin layer at the surface shaded, of thickness delta, not to scale.">

$$R' = \frac{1}{\sigma\ \class{q2}{2\pi a\delta}} = 1.03\ \Omega/\text{m}$$
:::
:::{takeaway}
The same $\ell/(\sigma A)$ gives both. The smaller area at 100 MHz raises the resistance $31$ times.
:::

:::{admonition} Worked example — the resistance per meter of the RG-58 center conductor
:class: tip
The center conductor of RG-58 has radius $a = 0.405$ mm, so its cross section
is $A = 5.15 \times 10^{-7}\ \text{m}^2$, and a meter of it has a DC resistance
of $33.5$ m$\Omega$. At high frequency the current crowds toward the surface
of each conductor, as Lessons 3 and 5 described. This is the **skin effect**:
the current density falls off with depth below the surface, and most of the
current flows within a **skin depth**

$$\delta = \frac{1}{\sqrt{\pi f\mu\sigma}} = \frac{1}{\sqrt{\pi \times 10^8 \times 4\pi \times 10^{-7} \times 5.8 \times 10^7}} = 6.6\ \mu\text{m}$$

for copper at 100 MHz. Here $\mu$ is the permeability of Lesson 2, which for
copper is $\mu_0 = 4\pi \times 10^{-7}$ H/m, and not a mobility; the mobilities
in this lesson always carry a subscript. We quote $\delta$ here: it comes from the wave
inside a conductor, which Lesson 36 derives from the time-varying fields of
Module 4. Treating the current as a layer of thickness $\delta$ around the
circumference, the area is $2\pi a\delta$ in place of $\pi a^2$, and
$\ell/(\sigma A)$ gives $R' = 1/(\sigma\ 2\pi a\delta) = 1.03\ \Omega$/m,
$31$ times the DC value. The shield, of inner radius $b = 1.475$ mm, adds
$1/(\sigma\ 2\pi b\delta) = 0.28\ \Omega$/m, and the sum, $1.31\ \Omega$/m,
is the $R'$ that [Lesson 5](../../module01/L05-characteristic-impedance/index.md)
used from the equation sheet.
:::
::::

::::{frame} Leakage Through a Coax Dielectric
:class: math-under

:::{present}
<img src="../../viz/img/L27-coax-leak.svg"
     alt="Cross section of a coaxial line whose dielectric has conductivity sigma and permittivity epsilon. The inner conductor of radius a is at voltage V and the shield of inner radius b is at zero. The leakage current density J points radially outward, and a dashed circle of radius rho marks a cylinder that the current crosses."
     style="max-width: 330px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The dielectric conducts slightly, so $V$ drives a leakage current $\class{q2}{\mathbf{J}} = \sigma\mathbf{E}$ radially through it. Lesson 3 modeled it as $G'$.
:::
:::{step} Lesson 25 found the field and the voltage for a charge $\rho_\ell$ per meter on the inner conductor.
$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\rho}, \qquad V = \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{b}{a}$$
:::
:::{step} The current is the flux of $\class{q2}{\mathbf{J}}$ through a cylinder of radius $\class{q1}{\rho}$ and length $\ell$, where $d\mathbf{s} = \hat{\boldsymbol{\rho}}\ \rho\ d\phi\ dz$.
:class: result
:::

No real insulator has $\sigma = 0$. When the dielectric of a coaxial line
conducts slightly, the voltage between the conductors drives a small current
straight through the dielectric, from the inner conductor of radius $a$ to the
shield of radius $b$. By symmetry the leakage current flows radially. This is
the shunt conductance $G'$ that Lesson 3 placed between the conductors in the
lumped-element model, and we find it with the same steps as the resistance of
the wire: find $\mathbf{E}$, integrate it for the voltage, take the flux of
$\sigma\mathbf{E}$ for the current, and divide. The current now spreads over
cylinders of growing area instead of flowing through a fixed cross section.
::::

::::{frame} The Leakage Conductance
:class: chain

:::{step} We take the flux of $\sigma\mathbf{E}$ through the cylinder. The area's factor of $\rho$ cancels the field's $1/\rho$.
$$I = \int_0^{\ell}\int_0^{2\pi} \sigma\frac{\rho_\ell}{2\pi\epsilon\rho}\ \rho\ d\phi\ dz = \frac{\sigma\rho_\ell\ \ell}{\epsilon}$$
:::
:::{step} We divide the current by the voltage, and $\rho_\ell$ cancels.
$$G = \frac{I}{V} = \frac{2\pi\sigma\ell}{\ln(b/a)}$$
:::
:::{step} Each meter of line adds a leakage path in parallel, so a transmission line uses the conductance per meter.
:class: result
$$G' = \frac{G}{\ell} = \frac{2\pi\sigma}{\ln(b/a)}$$
:::
:::{takeaway}
The same current crosses every cylinder between the conductors, as $\nabla\cdot\mathbf{J} = 0$ requires.
:::

The field and the voltage come directly from Lesson 25: a line charge density
$\rho_\ell$ on the inner conductor gives a radial field that falls as $1/\rho$,
and its line integral from the shield to the inner conductor gives a voltage
proportional to $\ln(b/a)$. With a steady leakage current and a uniform
$\sigma$, $\nabla\cdot\mathbf{J} = 0$ means $\nabla\cdot\mathbf{E} = 0$ in the
dielectric, so the field obeys the same Laplace equation as in Lesson 23 and
keeps the same form. The current crosses a cylinder of radius $\rho$ and
length $\ell$ with $d\mathbf{s} = \hat{\boldsymbol{\rho}}\ \rho\ d\phi\ dz$.
The factor $\rho$ in the area cancels the $1/\rho$ in the field, so the same
current crosses every such cylinder, as $\nabla\cdot\mathbf{J} = 0$ requires.
The conductance is the current over the voltage, and the line charge density
cancels. The conductance grows with length, because each meter of cable is
another leakage path in parallel, so the transmission-line quantity is $G'$.
::::

::::{frame} G′ and C′
:class: compare

:::{step} **Lesson 25**: charge on the conductors and the field $\class{q2}{\mathbf{E}}$ give the capacitance per meter.
<img src="../../viz/img/L27-coax-c.svg"
     alt="Coaxial cross section with positive charge on the inner conductor, negative charge on the shield, and the field E pointing radially outward through a dielectric of permittivity epsilon.">

$$C' = \frac{2\pi\epsilon}{\ln(b/a)}$$
:::
:::{step} **Today**: $\class{q2}{\mathbf{J}} = \sigma\mathbf{E}$ follows the same lines and gives the conductance per meter.
<img src="../../viz/img/L27-coax-g.svg"
     alt="The same coaxial cross section with the leakage current density J pointing radially outward through a dielectric of conductivity sigma.">

$$G' = \frac{2\pi\sigma}{\ln(b/a)}$$
:::
:::{step} The logarithm cancels, so the dielectric alone sets the ratio of Lesson 3's shunt elements.
:class: result
$$\frac{G'}{C'} = \frac{\sigma}{\epsilon}$$
:::
:::{takeaway}
For RG-58 at 100 MHz, Lesson 5's $G' = 1.22 \times 10^{-5}$ S/m gives $\sigma = 2.5\ \mu$S/m.
:::

[Lesson 25](../../module02/L25-capacitance/index.md) derived
$C' = 2\pi\epsilon/\ln(b/a)$ for the same geometry, and Lesson 3 placed $G'$ and
$C'$ side by side as the two shunt elements of the lumped-element model. The
logarithm, which carries all of the geometry, appears in both results, so
their ratio depends only on the dielectric: $G'/C' = \sigma/\epsilon$. Once we
know the capacitance per meter of a line, we know its conductance per meter
for any dielectric conductivity, without a second derivation. For RG-58,
$\epsilon = 2.25\epsilon_0$ and $C' = 96.8$ pF/m, so the $G'$ that
[Lesson 5](../../module01/L05-characteristic-impedance/index.md) used at
100 MHz corresponds to

$$\sigma = \frac{\epsilon\ G'}{C'} = \frac{2.25 \times 8.854 \times 10^{-12} \times 1.22 \times 10^{-5}}{96.8 \times 10^{-12}} = 2.5 \times 10^{-6}\ \text{S/m}$$

That effective conductivity comes from the polyethylene's loss at 100 MHz, not
from a current at DC. Lesson 5 wrote the same loss as
$G' = \omega C'\tan\delta$, and the ratio $G'/C' = \sigma/\epsilon$ turns it
into an effective conductivity directly:

$$\sigma_\text{eff} = \omega\epsilon\tan\delta = 2\pi \times 10^8 \times 2.25 \times 8.854 \times 10^{-12} \times 2 \times 10^{-4} = 2.5 \times 10^{-6}\ \text{S/m}$$

the same value. It lies thirteen orders of magnitude below the conductivity
of the copper around it, which is why the dielectric term in Lesson 5's
attenuation was so small.
::::

::::{frame} Example Problem: A Ground Electrode
:::{present}
A hemispherical metal electrode of radius $a = 0.5$ m sits flush with the surface of dry soil, $\sigma = 10^{-4}$ S/m. A current $I$ flows from it into the soil.

Find the resistance between the electrode and distant ground.

<img src="../../viz/img/L27-electrode.svg"
     alt="A hemispherical electrode of radius a set into the ground, with its flat face flush with the surface. A wire brings the current I down into it. Air lies above the surface and soil of conductivity sigma below."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
A metal conducts more than $10^{11}$ times better than this soil, so we treat
the electrode as a single potential. We put the origin at the center of the
electrode, on the surface of the ground, and use spherical coordinates. No
current crosses into the air, and by symmetry the current spreads radially
through the soil, so $\mathbf{J} = \hat{\mathbf{r}}\ J_r(r)$. With a steady
current, the same $I$ crosses every hemisphere of radius $r > a$ in the soil,
and the area of a hemisphere is $2\pi r^2$. The flux of $\mathbf{J}$ gives the
current density, and Ohm's law in point form gives the field:

$$\begin{aligned} I &= \int_S \mathbf{J}\cdot d\mathbf{s} = J_r\ 2\pi r^2 \\ \mathbf{J} &= \hat{\mathbf{r}}\ \frac{I}{2\pi r^2} \\ \mathbf{E} &= \frac{\mathbf{J}}{\sigma} = \hat{\mathbf{r}}\ \frac{I}{2\pi\sigma r^2} \end{aligned}$$

The voltage of the electrode relative to distant ground is the line integral
from Lesson 22. We take it from far away in to $r = a$, with
$d\mathbf{l} = \hat{\mathbf{r}}\ dr$, and divide by the current:

$$\begin{aligned} V &= -\int_{\infty}^{a} \frac{I}{2\pi\sigma r^2}\ dr = \frac{I}{2\pi\sigma}\left[\frac{1}{r}\right]_{\infty}^{a} = \frac{I}{2\pi\sigma a} \\ R &= \frac{V}{I} = \frac{1}{2\pi\sigma a} = \frac{1}{2\pi \times 10^{-4} \times 0.5} = 3183\ \Omega = 3.18\ \text{k}\Omega \end{aligned}$$

The current cancels in the ratio, as it did for the wire. The resistance
varies as $1/a$, so an electrode of twice the radius has half the resistance.
If we stop the integral at $r = 2a$, it gives $I/(4\pi\sigma a)$, which is half
of $V$, so half of the voltage appears across the first $0.5$ m of soil around
the electrode.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| $\mathbf{J}$ | Current per unit area, along the motion of positive charge | $\mathbf{J} = \rho_v\mathbf{u}$, in A/m² |
| Current through $S$ | Flux of $\mathbf{J}$ | $I = \int_S \mathbf{J}\cdot d\mathbf{s}$ |
| Steady current | No charge piles up | $\oint \mathbf{J}\cdot d\mathbf{s} = 0$, $\nabla\cdot\mathbf{J} = 0$ |
| Ohm's law, point form | Drift of free carriers in a field | $\mathbf{J} = \sigma\mathbf{E}$ |
| $\sigma$ | Carrier density times charge times mobility | $\sigma = e(n\mu_n + p\mu_p)$; copper $5.8 \times 10^7$ S/m |
| Good conductor | Many free carriers | $\sigma > 10^5$ S/m |
| Skin depth | Depth of the current at high frequency (quoted) | $\delta = 1/\sqrt{\pi f\mu\sigma}$; copper at 100 MHz, $6.6\ \mu$m |
| Wire | Uniform $\mathbf{E}$ and $\mathbf{J}$ | $R = \ell/(\sigma A)$ |
| Coax leakage | Radial $\mathbf{J}$ through the dielectric | $G' = \frac{2\pi\sigma}{\ln(b/a)}$, $G'/C' = \sigma/\epsilon$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L27_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L27_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 28**: a steady current produces a magnetic field, which the Biot-Savart law finds as Coulomb's law finds $\mathbf{E}$.
- **Lesson 29**: Ampere's law, the counterpart of Gauss's law, which needs $\nabla\cdot\mathbf{J} = 0$.
- **Lesson 30**: the coaxial $L'$, and with it $Z_0$.
:::

Today we described current at a point and connected it to the field that
drives it. A steady current does more than carry charge: it produces a
magnetic field around it, and Lesson 28 finds that field from the current by
the Biot-Savart law, the magnetic counterpart of Coulomb's law. Lesson 29
derives Ampere's law, whose point form is consistent only because a steady
current has $\nabla\cdot\mathbf{J} = 0$. Lesson 30 applies Ampere's law to
the coaxial line and derives $L'$, the last of the four line constants.

Before Lesson 28, read sections 7.1 through 7.3 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
