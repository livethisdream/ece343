---
frame_view: true
---

# L29 - Ampere's Law

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Ampere's Law</h1>

<div class="title-rule"></div>

Today we find the magnetic field of a symmetric current without integrating the Biot-Savart law.

Module 3: Magnetostatics · Lesson 29

<div class="title-hero"><img src="../../viz/img/L29-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '7'; counter-reset: lo 2">
  <li>I can use Ampere's Law to calculate the magnetic field at an observation point for simple magnetostatic systems.</li>
</ol>

:::{depth}
Lesson 28 found the magnetic field of a current by adding up the Biot-Savart
law over every piece of the current. Like Coulomb's law in Module 2, that
method always works, but even a straight wire requires an integral along its
length.
Today we derive **Ampere's law**, which relates the magnetic field around any
closed path to the current passing through it. It plays the part for magnetic
fields that Gauss's law played for electric fields in Lesson 20: when the
current has enough symmetry, the law gives the field in a few lines. We use it
for a line current and a round wire, then shrink the path to a point to get the
law's **point form**, $\nabla\times\mathbf{H} = \mathbf{J}$. Lesson 30 applies
the law to the coaxial line, the solenoid, and the toroid.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 28:** the Biot-Savart law gives the field of a long straight current $I$ on the $z$ axis:

$$\mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{I}{2\pi\rho}, \qquad \mathbf{B} = \mu\mathbf{H}$$
:::

Lesson 28 integrated the Biot-Savart law along a straight wire carrying a
steady current $I$ along $+\hat{\mathbf{z}}$. Far from the ends, the
**magnetic field intensity** $\mathbf{H}$ circles the wire in the
$\hat{\boldsymbol{\phi}}$ direction, counterclockwise when the current comes
toward us, and its magnitude falls off as $1/\rho$. The
**magnetic flux density** is $\mathbf{B} = \mu\mathbf{H}$, with
$\mu = \mu_r\mu_0$ from Lesson 2. We write Ampere's law in terms of
$\mathbf{H}$ because, for currents surrounded by one uniform material,
$\mathbf{H}$ depends only on the current and not on $\mu$, just as
$\mathbf{D}$ depended only on the charge in Gauss's law. Lesson 31 shows how a
boundary between materials changes $\mathbf{H}$. Today we start from this field and ask what happens when we add
up $\mathbf{H}$ along a closed path around the wire.
::::

::::{frame} Adding Up H Around a Path
:class: math-under

:::{present}
<img src="../../viz/img/L29-path.svg"
     alt="A closed path C traversed counterclockwise, with one short step dl marked on it. The field H leans away from the step, and a dotted line drops from its tip to the line of the step to mark its part along the step. The surface normal n-hat points out of the page."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Moving charge creates a magnetic field that curls around it. We split a closed path $C$ into steps $\class{q1}{d\mathbf{l}}$ in the direction of travel.
:::
:::{step} Only the part of $\class{q2}{\mathbf{H}}$ along the step counts, and the dot product keeps that part.
$$\class{q2}{\mathbf{H}}\cdot\class{q1}{d\mathbf{l}}$$
:::
:::{step} We add the steps around the whole path. $\mathbf{H}$ is in A/m and $dl$ in m, so the sum is in amperes.
$$\oint_C \mathbf{H}\cdot d\mathbf{l}$$
:::
:::{step} The **right-hand rule** sets the normal of the surface inside $C$: the fingers curl along the path, and the thumb gives $\hat{\mathbf{n}}$.
:class: result
:::
:::{takeaway}
Lesson 20 added the flux of $\mathbf{D}$ over a closed surface. Today we add $\mathbf{H}$ along a closed path.
:::

Moving charge creates a magnetic field that curls around it, as Lesson 28
found for a wire. To measure how much field curls around a current, we add up
the component of $\mathbf{H}$ along a closed path $C$. We break the path into short steps $d\mathbf{l}$,
each pointing in the direction of travel, and add $\mathbf{H}\cdot d\mathbf{l}$
over every step. The figure draws $\mathbf{H}$ in teal and the step in purple.
A field that runs along the path contributes $H\ dl$, and a
field perpendicular to it contributes nothing. Since $\mathbf{H}$ is in A/m
and $dl$ in meters, the sum has units of amperes. The circle on the
integral sign marks a closed path, the same notation Lesson 22 used for
$\oint_C \mathbf{E}\cdot d\mathbf{l} = 0$. This sum plays the part today
that flux played in Lesson 20: there we added the part of $\mathbf{D}$ normal
to a closed surface, and here we add the part of $\mathbf{H}$ along a closed
path.

The path is the edge of a surface,
and the **right-hand rule** links the two: curl the fingers of the right hand
in the direction of travel, and the thumb gives the positive normal of the
surface. The path in the figure runs counterclockwise, so its normal
$\hat{\mathbf{n}}$ points out of the page. Lesson 17 used the same convention
for Stokes' theorem. It is the
rule of Lesson 28 seen from the other side: with the right thumb along a
current through the surface, the fingers curl the way $\mathbf{H}$ circles it,
so a current along the normal gives a positive sum.
::::

::::{frame} Only the Angle Matters
:class: big-figure

:::{present}
<img src="../../viz/img/L29-circulation.svg"
     alt="A line current I coming out of the page inside a lumpy closed path C. A near step and a far step of the path sweep the same angle d phi as seen from the wire. The far step is longer, and the H arrow there is shorter."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The field of a line current, from Lesson 28, circles the wire and falls as $1/\rho$.
$$\class{q2}{\mathbf{H}} = \hat{\boldsymbol{\phi}}\ \frac{I}{2\pi\rho}$$
:::
:::{step} Only the part of the step along $\hat{\boldsymbol{\phi}}$ survives the dot product. Lesson 17 gives that part as $\rho\ d\phi$.
$$\class{q2}{\mathbf{H}}\cdot\class{q1}{d\mathbf{l}} = \frac{I}{2\pi\rho}\ \rho\ d\phi$$
:::
:::{step} The contribution of a step depends on the angle it sweeps alone, not on its distance or its tilt.
:class: result
$$\class{q2}{\mathbf{H}}\cdot\class{q1}{d\mathbf{l}} = \frac{I}{2\pi}\ d\phi$$
:::
:::{takeaway}
A farther step meets a weaker field, but it must be longer to sweep the same angle. The two effects cancel because $\mathbf{H}$ falls as $1/\rho$.
:::

We take any closed path $C$ in a plane perpendicular to the wire and work out
one step $d\mathbf{l}$. Only the part of the step along
$\hat{\boldsymbol{\phi}}$ survives the dot product, and from Lesson 17 that
part is $\rho\ d\phi$, where $d\phi$ is the angle the step sweeps as seen from
the wire. The $\rho$ in the step cancels the $1/\rho$ in the field, so each
step contributes $I/2\pi$ times its angle, however far from the wire it lies
and however the path tilts there. The figure shows a near
step and a far step, in purple, that sweep the same angle $d\phi$. The far
step sees a weaker field, drawn as a shorter teal arrow, but it is longer, and
the two effects cancel exactly because the field falls off as $1/\rho$.
Lesson 20 made the same argument with solid angle, one dimension higher: there
a patch of surface subtended a solid angle $d\Omega$ at a charge, and here a
step of path subtends an angle $d\phi$ at a current.
::::

::::{frame} Ampere's Law
:class: compare

:::{step} With the current inside, the angle seen from the wire grows by $2\pi$ in one trip around the path.
<img src="../../viz/img/L29-ampere-inside.svg"
     alt="A line current coming out of the page inside a closed path. Arrows for H at ten points on the path all point counterclockwise around the wire.">

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = \frac{I}{2\pi}\cdot 2\pi = I$$
:::
:::{step} With the current outside, the path sweeps each angle twice: backward on the near side and forward on the far side.
<img src="../../viz/img/L29-ampere-outside.svg"
     alt="A line current outside a closed path. Two rays from the wire mark a small angle. They cut a short piece from the near side of the path, marked minus d phi, and a longer piece from the far side, marked plus d phi.">

$$\frac{I}{2\pi}\left(\class{q1}{d\phi} - \class{q2}{d\phi}\right) = 0$$
:::
:::{step} Any set of straight currents is a sum, so only the current through the path counts. This is **Ampere's law**.
:class: result
<img src="../../viz/img/L29-ampere-many.svg"
     alt="A closed path C with two currents coming out of the page and one going into it inside the path, and three more currents outside it, drawn faded.">

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$$
:::

Now we go all the way around. If the wire is **inside** $C$, the angle as seen
from the wire grows steadily by $2\pi$, and the sum around the path is exactly $I$. A
lumpy path can double back, so that a ray from the wire crosses it three
times, forward, backward, and forward, and the extra pair cancels. If
the wire is **outside**, as in the second figure, the angle shrinks along
the near side of the path, in teal, and grows by the same amount along the
far side, in purple. The total angle is zero, and so is the sum.

The fields of a collection of straight currents add, so their sums around
the path add too. Currents that pass through the path contribute
their current, and currents outside it contribute nothing. The result is
**Ampere's law**: $\mathbf{H}$ added up around any closed path equals the current
through it, $I_\text{encl}$. Nothing about the shape or size of the path
appears in the result.
::::

::::{frame} Any Surface Will Do
:class: math-under

:::{present}
<img src="../../viz/img/L29-two-caps.svg"
     alt="A closed path C drawn as an ellipse, a flat surface S1 inside it and a dome S2 above it, each with a normal pointing up, and one current I passing up through both"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A current along the thumb of the right-hand rule counts as positive, and one against it counts as negative.
:::
:::{step} For a current density $\mathbf{J}$, the enclosed current is the flux of $\mathbf{J}$ through a surface $S$ whose edge is $\class{q1}{C}$.
$$\oint_{\class{q1}{C}} \mathbf{H}\cdot d\mathbf{l} = I_\text{encl} = \int_S \mathbf{J}\cdot d\mathbf{s}$$
:::
:::{step} $S_1$ and $S_2$ together close a volume. A steady current that enters it must leave, so both surfaces carry the same current.
:class: result
$$\int_{S_1} \mathbf{J}\cdot d\mathbf{s} = \int_{S_2} \mathbf{J}\cdot d\mathbf{s}$$
:::

A current that
passes through the path in the direction of the thumb counts as positive, and
one in the opposite direction counts as negative. When the current is spread
out with a density
$\mathbf{J}$ in A/m², the current enclosed is the flux of $\mathbf{J}$ through
a surface $S$ bounded by the path, with its normal set by the right-hand rule.

Any surface with $C$ as its edge gives the same enclosed current, as the
figure shows for a flat surface $S_1$ and a dome $S_2$ on the purple path.
Together the two
surfaces close a volume. Lesson 27 showed that a steady current has
$\oint \mathbf{J}\cdot d\mathbf{s} = 0$ over every closed surface, so the
current that enters the volume through one surface leaves through the other,
and the flux of $\mathbf{J}$ is the same through both.

So far the derivation covers straight currents only. The loops of Lesson 28,
the solenoid and toroid of Lesson 30, and the boundary loop of Lesson 31 are
not straight, so the last derivation frame of this lesson proves the law
for any steady current, starting from the Biot-Savart law. Module 4 adds a
second term for currents that change with time.
::::

::::{frame} Explore: Path Independence
:class: viz-frame

:::{present}
<iframe src="../../viz/ampere-loop.html"
        width="100%" height="475"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A closed path near two straight currents perpendicular to the page, with the enclosed current and the computed sum of H around the path"
        data-autosize>
</iframe>
:::

The widget places a $3$ A current coming out of the page and a $2$ A current
going into it near a closed path traversed counterclockwise. The outline is
purple where $\mathbf{H}$ runs along the direction of travel and teal where it
runs against it, and it is thicker where the component along the path is
larger. The middle readout is the line integral, computed numerically in 2000
steps around the path. Grow the circle,
and its length rises while the sum holds at 3.00 A. Switch to the
lumpy path, and $\mathbf{H}$ varies along every part of it, but the total does
not change. Slide the path until it also encloses the $2$ A current, and the
sum drops to 1.00 A; slide it off both currents, and purple and teal
cancel to zero.
::::

::::{frame} Using Ampere's Law
:class: figure-first

:::{present}
<img src="../../viz/img/L29-paths.svg"
     alt="Three Amperian paths. A circle around a wire, with H running along it. A rectangle around part of a sheet of current, with H along its two long sides in opposite directions. A rectangle through the winding of a solenoid, with H along the side that lies inside the solenoid."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We use **symmetry** to find the direction of $\class{q2}{\mathbf{H}}$ and the coordinates it depends on.
:::
:::{step} We choose an **Amperian path** on which $\class{q2}{\mathbf{H}}$ is tangent and constant, or perpendicular.
:::
:::{step} $H$ then comes outside the integral, and we find the current the path encloses.
$$H \times \text{length} = I_\text{encl}$$
:::
:::{step} We solve for $H$ and multiply by the permeability.
:class: result
$$\mathbf{B} = \mu\mathbf{H}$$
:::
:::{takeaway}
Today's path is the circle. Lesson 30 uses the rectangles for a sheet of current and a solenoid.
:::

Ampere's law holds for every closed path, but it gives the field only when we
can pull $H$ out of the integral. That requires a path built to match the
symmetry of the current. On each piece of a good **Amperian path**, either
$\mathbf{H}$ runs along the path with the same magnitude everywhere on that
piece, so the integral is $H$ times the length, or $\mathbf{H}$ is
perpendicular to the path, so that piece contributes nothing. The path is an
imaginary curve we draw through the point where we want the field. The method
is the one Lesson 20 used for Gauss's law, with an Amperian path in place of a
Gaussian surface and current in place of charge. The figure draws three such
paths in purple, with $\mathbf{H}$ in teal: a circle around a wire, which we
use today, and the rectangles that Lesson 30 uses for a sheet of current and
for a solenoid. On each rectangle, $\mathbf{H}$ runs along the long sides and
is perpendicular to the short ones.
::::

::::{frame} An Infinite Line Current
:class: big-figure

:::{present}
<img src="../../viz/img/L29-line-current.svg"
     alt="A circular Amperian path C of radius rho around a line current I coming out of the page. H is tangent to the circle all the way around, counterclockwise, and the figure marks one step dl of the circle."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} By symmetry and the right-hand rule, $\class{q2}{\mathbf{H}}$ circles the wire and depends on $\rho$ alone.
$$\class{q2}{\mathbf{H}} = \hat{\boldsymbol{\phi}}\ H_\phi(\rho)$$
:::
:::{step} The matching path is a circle of radius $\rho$, with the step of Lesson 17.
$$\class{q1}{d\mathbf{l}} = \hat{\boldsymbol{\phi}}\ \rho\ d\phi$$
:::
:::{step} $H_\phi$ is constant on the circle, so it comes outside the integral.
$$\oint_C \class{q2}{\mathbf{H}}\cdot\class{q1}{d\mathbf{l}} = \int_0^{2\pi} H_\phi\ \rho\ d\phi = 2\pi\rho\ H_\phi$$
:::
:::{step} The circle encloses $I$, which recovers Lesson 28's result.
:class: result
$$2\pi\rho\ H_\phi = I \quad\Rightarrow\quad \mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{I}{2\pi\rho}$$
:::

We test the method on the case Lesson 28 already solved. An infinite straight
current on the $z$ axis looks the same when we slide it along $z$ or rotate it
about the axis, so $\mathbf{H}$ can depend only on $\rho$. Each current element
points along $\hat{\mathbf{z}}$, and the Biot-Savart law makes its field
perpendicular to the element, so $\mathbf{H}$ has no $z$ component. It has no
$\rho$ component either: Gauss's law for magnetism from Lesson 28 says the net
flux of $\mathbf{B}$ out of a closed cylinder around the wire is zero, and a
radial $\mathbf{B}$ would give a flux of $2\pi\rho L\ \mu H_\rho$ through the
side. That leaves $\mathbf{H} = \hat{\boldsymbol{\phi}}\ H_\phi(\rho)$. The
right-hand rule gives its sense: with the right thumb along the current, the
fingers curl the way $\mathbf{H}$ circles the wire. In the figure the current
comes out of the page, so $\mathbf{H}$, in teal, runs counterclockwise.

The matching path is a circle of radius $\rho$ centered on the wire, drawn in
purple with one step $d\mathbf{l}$ marked. On it,
$\mathbf{H}$ is tangent and constant, and the step from Lesson 17 is
$\rho\ d\phi$ along $\hat{\boldsymbol{\phi}}$. The sum around it is $H_\phi$ times
the circumference $2\pi\rho$, and the circle encloses the whole current $I$.
Dividing recovers the Biot-Savart result of Lesson 28 without an integral
along the wire. Lesson 20 recovered the field of a line charge the same way,
with a closed cylinder in place of the circle.
::::

::::{frame} Worked Example: The Field Near a Wire
:class: math-under

:::{present}
<img src="../../viz/img/L29-near-wire.svg"
     alt="The flux density in air against distance from a wire carrying 10 amperes. It falls as one over rho, is 200 microtesla at 1 centimeter, and crosses the Earth's field of 50 microtesla at 4 centimeters."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A long straight wire in air carries a steady $10$ A. We want the field $1$ cm from its axis.
:::
:::{step} Ampere's law gives $H$ from the current and the distance alone.
$$H = \frac{I}{2\pi\rho} = \frac{10}{2\pi (0.01)} = 159\ \text{A/m}$$
:::
:::{step} In air $\mu = \mu_0$, and the flux density follows.
:class: result
$$\class{q2}{B} = \mu_0 H = (4\pi\times10^{-7})(159) = \class{q2}{200\ \mu\text{T}}$$
:::
:::{takeaway}
That is four times the Earth's field of about $50\ \mu\text{T}$. The two fields match at 4 cm.
:::

:::{admonition} Worked example — the field 1 cm from a wire
:class: tip
A long straight wire carries a steady $10$ A. At $\rho = 1$ cm from its axis,
in air,

$$H = \frac{I}{2\pi\rho} = \frac{10}{2\pi \times 0.01} = 159\ \text{A/m}$$

and the flux density is

$$B = \mu_0 H = 4\pi\times10^{-7} \times 159 = 2.00\times10^{-4}\ \text{T} = 200\ \mu\text{T}$$

The Earth's field at the surface is about $50\ \mu\text{T}$, so this wire
produces four times the Earth's field at 1 cm, and a compass held there points
around the wire rather than north. The field falls as $1/\rho$, so it matches
the Earth's field at 4 cm and is a tenth of it at 40 cm. That is why a compass
near a wire carrying a few amperes misreads by a large angle. The figure plots
$B$ against distance, with the value at 1 cm in teal.
:::
::::

::::{frame} Inside a Round Wire
:::{present}
<img src="../../viz/img/L29-wire-path.svg"
     alt="Cross section of a round wire of radius a that carries a uniform current out of the page. A circular Amperian path C of radius rho lies inside the wire. Darker shading marks the current the path encloses, and H runs counterclockwise along the path."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The symmetry is the line current's, so we use the same circle, and the sum around it is $H_\phi$ times its circumference.
$$\oint_C \mathbf{H}\cdot d\mathbf{l} = \class{q1}{2\pi\rho}\ H_\phi$$
:::
:::{step} The current density is $J = I/(\pi a^2)$. For $\rho < a$ the circle encloses the flux of $\mathbf{J}$ through the disk inside it.
$$\begin{aligned} I_\text{encl} &= \int_0^{2\pi}\!\!\int_0^{\rho} J\ \rho'\ d\rho'\ d\phi \\ &= J\pi\rho^2 = I\ \frac{\rho^2}{a^2} \end{aligned}$$
:::
:::{step} The enclosed current grows as $\rho^2$ and the circumference as $\rho$, so the field grows in proportion to $\rho$.
:class: result
$$\class{q1}{2\pi\rho}\ H_\phi = I\ \frac{\rho^2}{a^2} \quad\Rightarrow\quad \mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{I\rho}{2\pi a^2}$$
:::

A real wire has a radius $a$, and at DC the current $I$ spreads uniformly over
its cross section with density $J = I/(\pi a^2)$ along $\hat{\mathbf{z}}$. The
symmetry is the same as the line current's, so the path is the same circle
and the left side is again $2\pi\rho\ H_\phi$. The figure draws the circle in
purple and $\mathbf{H}$ in teal, and shades the current the circle encloses.
All that changes is the current
enclosed. For a circle inside the wire, $\rho < a$, the enclosed current is the
flux of $\mathbf{J}$ through the disk of radius $\rho$, using $\rho'$ for the
integration variable:

$$I_\text{encl} = \int_0^{2\pi}\!\!\int_0^{\rho} J\ \rho'\ d\rho'\ d\phi = J \cdot \frac{\rho^2}{2} \cdot 2\pi = J\pi\rho^2 = I\frac{\rho^2}{a^2}$$

Inside the wire, the enclosed current grows as $\rho^2$ while the
circumference grows as $\rho$, so the field grows in proportion to $\rho$ and
is zero on the axis. Lesson 20 found the same growth for the electric field
inside a cylinder of volume charge.
::::

::::{frame} Inside and Outside the Wire
:class: figure-first

:::{present}
<img src="../../viz/img/L29-solid-wire.svg"
     alt="H against radius for a round wire carrying a uniform current: rising linearly inside radius a to its largest value at the surface, and falling as one over rho outside"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Inside the wire, $\rho < a$, the field rises from zero on the axis.
$$\class{q1}{\mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{I\rho}{2\pi a^2}}$$
:::
:::{step} Outside, $\rho > a$, the radial integral stops at $a$, and the circle encloses all of $I$.
$$2\pi\rho\ H_\phi = I$$
:::
:::{step} The field outside is that of a line current on the axis.
:class: result
$$\class{q2}{\mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{I}{2\pi\rho}}$$
:::
:::{takeaway}
Both expressions give $I/(2\pi a)$ at $\rho = a$, so the field is continuous, and it is largest at the surface of the wire.
:::

For a circle outside the wire, $\rho > a$, the radial integral stops at $a$,
where the current ends, and the circle
encloses all of $I$. The left side is still $2\pi\rho\ H_\phi$, so the field
outside is that of a line current. The figure plots both results, with the
field inside in purple and the field outside in teal. The two
expressions agree at $\rho = a$, where the field is largest, $I/(2\pi a)$.
::::

::::{frame} Example Problem: A Hollow Conductor
:::{present}
A long copper tube with inner radius $a = 2$ mm and outer radius $b = 4$ mm carries $I = 6$ A, uniform over its wall. Find $H_\phi(\rho)$ in all three regions, and evaluate it at $\rho = 3$ mm and at $\rho = b$.

<img src="../../viz/img/L29-tube-problem.svg"
     alt="Cross section of a tube with inner radius a and outer radius b. The wall carries a uniform current of 6 amperes out of the page, and the bore is empty."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
The tube has the symmetry of the round wire, so
$\mathbf{H} = \hat{\boldsymbol{\phi}}\ H_\phi(\rho)$. We take the path to be a
circle of radius $\rho$ centered on the axis, and the left side of Ampere's
law is $2\pi\rho\ H_\phi$ in every region. The current fills the wall,
$a < \rho < b$, whose area is $\pi\left(b^2 - a^2\right)$, so the current
density is

$$J = \frac{I}{\pi\left(b^2 - a^2\right)} = \frac{6}{\pi\left(16 - 4\right) \times 10^{-6}} = 1.59 \times 10^5\ \text{A/m}^2$$

In the bore, $\rho < a$, the circle encloses no current, so
$2\pi\rho\ H_\phi = 0$ and $H_\phi = 0$. In the wall, $a < \rho < b$, the
enclosed current is the flux of $\mathbf{J}$ through the part of the disk that
lies in the copper, and Ampere's law gives the field:

$$\begin{aligned} I_\text{encl} &= \int_0^{2\pi}\!\!\int_a^{\rho} J\ \rho'\ d\rho'\ d\phi = J\pi\left(\rho^2 - a^2\right) = I\ \frac{\rho^2 - a^2}{b^2 - a^2} \\ 2\pi\rho\ H_\phi &= I\ \frac{\rho^2 - a^2}{b^2 - a^2} \\ H_\phi &= \frac{I}{2\pi\rho}\ \frac{\rho^2 - a^2}{b^2 - a^2} \end{aligned}$$

Outside, $\rho > b$, the circle encloses all of $I$, and the field is that of
a line current:

$$H_\phi = \frac{I}{2\pi\rho}$$

At $\rho = 3$ mm, the circle encloses part of the current:

$$\begin{aligned} I_\text{encl} &= 6 \times \frac{9 - 4}{16 - 4} = 2.5\ \text{A} \\ H_\phi &= \frac{2.5}{2\pi \times 3 \times 10^{-3}} = 133\ \text{A/m} \end{aligned}$$

At the outer surface, $\rho = b$, the wall and the outside expressions give
the same value:

$$H_\phi = \frac{6}{2\pi \times 4 \times 10^{-3}} = 239\ \text{A/m}$$

This is the largest field anywhere, because the field rises through the wall
and falls as $1/\rho$ outside. The field in the wall is zero at $\rho = a$,
where it meets the field in the bore, so $H_\phi$ is continuous across both
surfaces. Outside the tube, the field is the same as that of a solid wire or
a line current that carries the same $6$ A.
:::
::::

::::{frame} The Point Form
:class: chain

:::{step} **Stokes' theorem**, from Lesson 17, turns the sum of $\mathbf{H}$ around $C$ into the flux of the curl through $S$.
$$\oint_C \mathbf{H}\cdot d\mathbf{l} = \int_S \left(\nabla\times\mathbf{H}\right)\cdot d\mathbf{s}$$
:::
:::{step} Ampere's law says the same sum is the flux of $\mathbf{J}$ through $S$, so the two surface integrals are equal.
$$\int_S \left(\nabla\times\mathbf{H}\right)\cdot d\mathbf{s} = \int_S \mathbf{J}\cdot d\mathbf{s}$$
:::
:::{step} That holds for every surface, however small, so the integrands are equal at every point. This is the **point form**.
:class: result
$$\nabla\times\mathbf{H} = \mathbf{J}$$
:::
:::{takeaway}
Where current flows, $\mathbf{H}$ curls. The curl of $\mathbf{H}$ at a point equals the current density there.
:::

The integral form relates the field on a path to the current through a whole
surface. To get a statement about a single point, we use **Stokes' theorem**
from Lesson 17, which turns the sum of $\mathbf{H}$ around $C$ into the flux of the
curl through any surface $S$ bounded by $C$. Ampere's law says the same
sum equals the flux of $\mathbf{J}$ through the same surface, so the
two surface integrals are equal. That is true for every surface, however
small, and wherever we put it. If $\nabla\times\mathbf{H}$ and $\mathbf{J}$
differed at some point, a small surface around that point would make the two
integrals differ, so the integrands must be equal everywhere. The result is
the **point form** of Ampere's law: the curl of $\mathbf{H}$ at a point equals
the current density at that point. Lesson 17 defined the curl as the
sum around a small loop, per unit area, and the point form is
Ampere's law for that loop. Where there is no current,
$\nabla\times\mathbf{H} = 0$, even if $\mathbf{H}$ itself is large.

The point form agrees with Lesson 27. The divergence of any curl is zero:
in Cartesian components, $\nabla\cdot\left(\nabla\times\mathbf{H}\right)$
is a sum of mixed second derivatives such as
$\partial^2 H_z/\partial x\ \partial y - \partial^2 H_z/\partial y\ \partial x$,
which cancel in pairs. Taking the divergence of both sides of
$\nabla\times\mathbf{H} = \mathbf{J}$ therefore gives
$\nabla\cdot\mathbf{J} = 0$, the condition Lesson 27 found for a steady
current. A current that piled charge up somewhere would contradict Ampere's
law in this form; Module 4 repairs the law for that case.
::::

::::{frame} Checking the Point Form
:::{present}
<img src="../../viz/img/L29-curl-check.svg"
     alt="Two plots against radius for the round wire. The upper plot is H, rising linearly inside the wire and falling as one over rho outside. The lower plot is the z component of the curl of H, equal to the current density J inside the wire and zero outside."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For $\mathbf{H} = \hat{\boldsymbol{\phi}}\ H_\phi(\rho)$, only the $z$ component of Lesson 17's cylindrical curl survives.
$$\left(\nabla\times\mathbf{H}\right)_z = \frac{1}{\rho}\frac{d}{d\rho}\left(\rho H_\phi\right)$$
:::
:::{step} Inside the wire, $\rho H_\phi$ grows as $\rho^2$, and the curl is the current density.
$$\class{q1}{\frac{1}{\rho}\frac{d}{d\rho}\left(\frac{I\rho^2}{2\pi a^2}\right) = \frac{I}{\pi a^2} = J}$$
:::
:::{step} Outside, $\rho H_\phi$ is constant, and the curl is zero.
:class: result
$$\class{q2}{\frac{1}{\rho}\frac{d}{d\rho}\left(\frac{I}{2\pi}\right) = 0}$$
:::
:::{takeaway}
Outside the wire the field lines still curve, but $\mathbf{H}$ adds up to zero around a small loop there, so the curl is zero.
:::

We check the point form against the round wire. Lesson 17 gives the curl in
cylindrical coordinates. With only a $\phi$ component that depends only on
$\rho$, every derivative with respect to $\phi$ or $z$ is zero, and the
$\rho$ and $\phi$ components of the curl vanish. The $z$ component is
$(1/\rho)\ d(\rho H_\phi)/d\rho$. Inside the wire, $\rho H_\phi$ grows as
$\rho^2$, and the curl is the current density $I/(\pi a^2)$, exactly as the
point form requires. Outside, $\rho H_\phi = I/2\pi$ is a constant, and the
curl is zero, as it must be where there is no current. The figure plots
$H_\phi$ above its curl, with the wire's interior in purple and the outside in
teal. Curved field lines do
not by themselves mean a nonzero curl: the curl measures the sum around
a small loop at the point, and outside the wire that sum is zero.
::::

::::{frame} Any Steady Current
:class: chain

:::{step} We start from the Biot-Savart law of Lesson 28 for a volume current, with $\mathbf{R} = \mathbf{r} - \mathbf{r}'$.
$$\mathbf{H}(\mathbf{r}) = \int \frac{\mathbf{J}(\mathbf{r}')\times\mathbf{R}}{4\pi R^3}\ dv'$$
:::
:::{step} Since $\mathbf{R}/R^3 = -\nabla(1/R)$, the field is the curl of a **vector potential** $\mathbf{A}$.
$$\mathbf{H} = \nabla\times\mathbf{A}, \qquad \mathbf{A}(\mathbf{r}) = \int\frac{\mathbf{J}(\mathbf{r}')}{4\pi R}\ dv'$$
:::
:::{step} We take the curl of both sides and expand the curl of a curl.
$$\nabla\times\mathbf{H} = \nabla\left(\nabla\cdot\mathbf{A}\right) - \nabla^2\mathbf{A}$$
:::
:::{step} Each component of $\mathbf{A}$ obeys Lesson 23's Poisson equation, and a steady current, from Lesson 27, makes the divergence zero.
$$\nabla^2\mathbf{A} = -\mathbf{J}, \qquad \nabla\cdot\mathbf{A} = 0$$
:::
:::{step} The point form holds for any steady current, and Stokes' theorem returns the integral form for every closed path.
:class: result
$$\nabla\times\mathbf{H} = \mathbf{J} \quad\Rightarrow\quad \oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$$
:::

Now we prove Ampere's law for any steady current, starting from the
Biot-Savart law of Lesson 28 for a volume element, $\mathbf{J}\ dv'$ in place
of $I\ d\mathbf{l}$. As in Lessons 17 and 18, the vector
$\mathbf{R} = \mathbf{r} - \mathbf{r}'$ runs
from the source point $\mathbf{r}'$ to the field point $\mathbf{r}$, and
$\nabla$ acts on the field point only. The first half of the proof writes the
field as a curl:

$$\begin{aligned} \mathbf{H}(\mathbf{r}) &= \int \frac{\mathbf{J}(\mathbf{r}')\times\mathbf{R}}{4\pi R^3}\ dv' \\ \frac{\mathbf{R}}{R^3} &= -\nabla\frac{1}{R} \\ \mathbf{J}\times\frac{\mathbf{R}}{R^3} &= \nabla\frac{1}{R}\times\mathbf{J} = \nabla\times\frac{\mathbf{J}}{R} \\ \mathbf{H} &= \nabla\times\mathbf{A} \\ \mathbf{A}(\mathbf{r}) &= \int\frac{\mathbf{J}(\mathbf{r}')}{4\pi R}\ dv' \end{aligned}$$

The second line comes from
differentiating $1/R$ with respect to the field point. With
$R = \sqrt{(x - x')^2 + (y - y')^2 + (z - z')^2}$,

$$\frac{\partial}{\partial x}\frac{1}{R} = -\frac{1}{R^2}\frac{\partial R}{\partial x} = -\frac{x - x'}{R^3}$$

and the $y$ and $z$ derivatives have the same form, so the gradient of $1/R$
is $-\mathbf{R}/R^3$. Swapping the order of a cross product
changes its sign, which gives the first step of the third line. For the
second step, $\mathbf{J}(\mathbf{r}')$ does not depend on $\mathbf{r}$, so it
acts as a constant vector, and the curl of a scalar $f$ times a constant
vector $\mathbf{c}$ is $\nabla f\times\mathbf{c}$. The $x$ component shows it:
$\partial(f c_z)/\partial y - \partial(f c_y)/\partial z = c_z\ \partial f/\partial y - c_y\ \partial f/\partial z$,
which is $\left(\nabla f\times\mathbf{c}\right)_x$. The curl acts on
$\mathbf{r}$ and the integral runs over $\mathbf{r}'$, so the curl comes
outside the integral. The field is the curl of the **vector potential**
$\mathbf{A}$. We use $\mathbf{A}$ only as a step in this proof; each of its
components has the same form as the potential $V$ of Lesson 22. Most
textbooks define the vector potential with a factor of $\mu$, so that
$\mathbf{B} = \nabla\times\mathbf{A}$; the $\mathbf{A}$ on this page is that
one divided by $\mu$.

The second half takes the curl of the field:

$$\begin{aligned} \nabla\times\mathbf{H} &= \nabla\times\left(\nabla\times\mathbf{A}\right) \\ &= \nabla\left(\nabla\cdot\mathbf{A}\right) - \nabla^2\mathbf{A} \\ \nabla^2\mathbf{A} &= -\mathbf{J} \quad \text{(Lesson 23)} \\ \nabla\cdot\mathbf{A} &= 0 \quad \text{(Lesson 27)} \\ \nabla\times\mathbf{H} &= \mathbf{J} \\ \oint_C \mathbf{H}\cdot d\mathbf{l} &= I_\text{encl} \end{aligned}$$

We take the curl of $\mathbf{H} = \nabla\times\mathbf{A}$ and expand the curl
of a curl. Writing out the $x$ component,

$$\left(\nabla\times\nabla\times\mathbf{A}\right)_x = \frac{\partial}{\partial y}\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right) - \frac{\partial}{\partial z}\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right) = \frac{\partial}{\partial x}\left(\nabla\cdot\mathbf{A}\right) - \nabla^2 A_x$$

after adding and subtracting $\partial^2 A_x/\partial x^2$; the $y$ and $z$
components follow the same pattern. Two facts finish the proof, one for each
term.

For the Laplacian term, we compare the component of $\mathbf{A}$ with Lesson
22's potential:

$$A_x = \int \frac{J_x}{4\pi R}\ dv', \qquad V = \int \frac{\rho_v}{4\pi\epsilon R}\ dv'$$

The two have the same form, with $J_x$ in place of $\rho_v/\epsilon$. That $V$ produces the electric field of the charges, which
obeys Gauss's law, so it satisfies Lesson 23's Poisson equation,
$\nabla^2 V = -\rho_v/\epsilon$. The mathematics is the same whatever the
integrand stands for, so $\nabla^2 A_x = -J_x$, and likewise for $y$ and $z$:
$-\nabla^2\mathbf{A} = \mathbf{J}$.

For the divergence term, the divergence acts on the field point and moves
inside the integral. The product rule for the divergence of a scalar times a
vector is
$\nabla\cdot(f\mathbf{c}) = \mathbf{c}\cdot\nabla f + f\ \nabla\cdot\mathbf{c}$.
For the field point, $\mathbf{J}(\mathbf{r}')$ is a constant vector with zero
divergence, so $\nabla\cdot(\mathbf{J}/R) = \mathbf{J}\cdot\nabla(1/R)$, which
is the first line below. Because $\mathbf{R} = \mathbf{r} - \mathbf{r}'$, the
gradient of $1/R$ with respect to the field point is minus its gradient with
respect to the source point, $\nabla(1/R) = -\nabla'(1/R)$, which gives the
second line. The third line applies the same product rule to the source
point, where $\mathbf{J}$ does vary:

$$\begin{aligned} \nabla\cdot\mathbf{A} &= \int \frac{\mathbf{J}\cdot\nabla(1/R)}{4\pi}\ dv' \\ &= -\int \frac{\mathbf{J}\cdot\nabla'(1/R)}{4\pi}\ dv' \\ &= -\int \frac{1}{4\pi}\left[\nabla'\cdot\frac{\mathbf{J}}{R} - \frac{\nabla'\cdot\mathbf{J}}{R}\right]dv' \end{aligned}$$

A steady
current has $\nabla'\cdot\mathbf{J} = 0$, the result of Lesson 27, so the
second term vanishes. The divergence theorem of Lesson 17 turns the first
term into the flux of $\mathbf{J}/R$ through a surface that encloses all of
the current, and $\mathbf{J}$ is zero on that surface, so the flux is zero.
Therefore $\nabla\cdot\mathbf{A} = 0$.

With both terms in hand, $\nabla\times\mathbf{H} = \mathbf{J}$ at every point,
for any steady current. Stokes' theorem, run in the direction opposite to the
earlier point-form frame, then gives the integral form for every closed path.
This is where the steady-current condition of Lesson 27 enters: without
$\nabla'\cdot\mathbf{J} = 0$, the divergence term would survive and Ampere's
law would fail.
::::

::::{frame} Gauss's Law and Ampere's Law
:::{present}
| Feature | Gauss's law (Lessons 20–21) | Ampere's law (today) |
| :-- | :-- | :-- |
| Integral form | $\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{encl}$ | $\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$ |
| Encloses | a volume | a surface |
| Point form | $\nabla\cdot\mathbf{D} = \rho_v$ | $\nabla\times\mathbf{H} = \mathbf{J}$ |
:::

The two laws are built the same way. Gauss's law adds up the flux of
$\mathbf{D}$ over a closed surface and counts the charge in the volume inside
it; Ampere's law adds up $\mathbf{H}$ around a closed path
and counts the current through the surface it bounds. Each turns into a point
form through one of the two theorems of Lesson 17: the divergence theorem for
Gauss's law and Stokes' theorem for Ampere's law. The point forms differ in
which derivative carries the source. Divergence measures field leaving a point, so
charge appears in the divergence of $\mathbf{D}$; curl measures how a field curls
around a point, so current appears in the curl of $\mathbf{H}$.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| $\mathbf{H}$ added up around a path | $\oint_C \mathbf{H}\cdot d\mathbf{l}$, direction set by the right-hand rule | amperes |
| Ampere's law | $\mathbf{H}$ added up around a closed path equals the current through it | $\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$ |
| Why it holds | A line current gives $I/2\pi$ per radian swept | $2\pi$ inside, 0 outside |
| Line current | Circle; $\mathbf{H}$ along $\hat{\boldsymbol{\phi}}$ | $H = \frac{I}{2\pi\rho}$ |
| Round wire, radius $a$ | Grows inside, line-current field outside | $\frac{I\rho}{2\pi a^2}$, then $\frac{I}{2\pi\rho}$ |
| Point form | From Stokes' theorem | $\nabla\times\mathbf{H} = \mathbf{J}$ |
| Any steady current | Curl of the Biot-Savart field, with $\nabla'\cdot\mathbf{J} = 0$ | $\nabla\times\mathbf{H} = \mathbf{J}$ for every path |
| 10 A at 1 cm | In air | $159$ A/m, $200\ \mu$T |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L29_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L29_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 30**: Ampere's law for the coax, the current sheet, the solenoid, and the toroid. The coax field gives the inductance per meter, $L'$, and completes $Z_0$.
:::

Today Ampere's law came out of the field of a line current and the geometry of
the angle a path sweeps around it, and then out of the Biot-Savart law for any
steady current. Symmetry turned it into a quick way to find the field. Lesson 30 uses the same method on the shapes that matter in
practice: the coaxial line, a sheet of current, the solenoid, and the toroid.
It then integrates the coaxial field to find the inductance per meter, $L'$,
that Lesson 6 quoted for RG-58. With the capacitance per meter $C'$ from
Lesson 25, that completes the derivation of the characteristic impedance
$Z_0 = 51.7\ \Omega$.

Before Lesson 30, read sections 7.6 through 7.8 of Ellingson,
*Electromagnetics*, Vol. 1, and review the curl in cylindrical coordinates from
Lesson 17.
::::
