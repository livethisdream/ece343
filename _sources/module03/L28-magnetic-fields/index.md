---
frame_view: true
---

# L28 - Magnetic Fields and Gauss's Law for Magnetism

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Magnetic Fields and Gauss's Law for Magnetism</h1>

<div class="title-rule"></div>

Today we find the magnetic field of a current, and show that its field lines always close.

Module 3: Magnetostatics · Lesson 28

<div class="title-hero"><img src="../../viz/img/L28-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '7'">
  <li>I can apply the Biot-Savart law to simple magnetostatic systems to find the magnetic field at an observation point.</li>
  <li>I can articulate the meaning of both the integral form and point form of Gauss's Law for magnetism.</li>
</ol>

:::{depth}
Module 2 started from one experimental law, Coulomb's law, and built the
electric field of any arrangement of charge. Module 3 does the same for steady
currents. Today we define the magnetic field by the force it exerts on a moving
charge, write the **Biot-Savart law** for the field of a small piece of
current, and integrate it for a straight wire of finite length and for a
circular loop. The geometry is that of Lessons 18 and 19, with a source point,
a field point, and the vector $\mathbf{R}$ between them, and a cross product
in place of a scalar. Then we look at the lines of the result. Unlike electric
field lines, magnetic field lines have no ends, and **Gauss's law for
magnetism** states that fact as an equation, in integral and point forms.
:::
::::

::::{frame} Magnetic Force on a Moving Charge
:class: math-under

:::{present}
<img src="../../viz/img/L28-force.svg"
     alt="A positive charge moving to the right through a uniform field B that points into the page; the force F on it points up, perpendicular to both v and B, and the dashed circle it follows"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A charge $q$ moving with velocity $\class{q1}{\mathbf{v}}$ feels a force that defines the **magnetic flux density** $\class{q2}{\mathbf{B}}$, in teslas.
$$\mathbf{F} = q\ \class{q1}{\mathbf{v}}\times\class{q2}{\mathbf{B}}$$
:::
:::{step} Right-hand rule: with the fingers along $\mathbf{v}$, curled toward $\mathbf{B}$, the thumb gives $\mathbf{F}$ on a positive charge. Here it points up.
:::
:::{step} The force is always perpendicular to the velocity, so it does no work. It turns the path into the dashed circle.
:::
:::{step} The **permeability** $\mu$ relates $\mathbf{B}$ to the **magnetic field intensity** $\mathbf{H}$, in A/m.
:class: result
$$\class{q2}{\mathbf{B}} = \mu\mathbf{H}, \qquad \mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$$
:::

Lesson 18 defined the electric field by the force on a charge at rest. A charge
that moves feels a second force, and we use that force to define the
**magnetic flux density** $\mathbf{B}$. The force is proportional to the charge
and to its speed, and it points perpendicular to both the velocity and
$\mathbf{B}$, which is what the cross product says. The right-hand rule gives
the direction of any cross product: point the fingers of the right hand along
the first vector, curl them toward the second, and the thumb points along the
product. In the figure, $\mathbf{B}$, in teal, points into the page, and a
positive charge moves to the right with the velocity $\mathbf{v}$, in purple,
so $\hat{\mathbf{x}}\times(-\hat{\mathbf{z}}) = \hat{\mathbf{y}}$ and the force
points up. Because the force is always perpendicular to the velocity, it does
no work on the charge: it turns the charge's path without changing its speed,
and in a uniform field the path is the dashed circle. The **permeability** $\mu$ of the
material relates the **magnetic field intensity** $\mathbf{H}$, in A/m, to
$\mathbf{B}$, in teslas (T),
just as $\mathbf{D} = \epsilon\mathbf{E}$ related the two electric
fields. In free space, and in nearly every material in this module except
iron and its relatives, $\mu = \mu_0$. Lesson 31 treats magnetic materials. For
scale, the Earth's field at the surface is about $50\ \mu$T.
::::

::::{frame} Electrostatics and Magnetostatics
:class: compare

:::{step} In electrostatics the source is charge. Coulomb's law gives the field $\class{q2}{\mathbf{E}}$ of each element $dQ$, and it points away from the charge.
<img src="../../viz/img/L28-source-charge.svg"
     alt="A positive charge element dQ with its electric field E pointing away from it in every direction.">

$$\mathbf{D} = \epsilon\class{q2}{\mathbf{E}}$$
:::
:::{step} In magnetostatics the source is current. The Biot-Savart law gives the field $\class{q2}{\mathbf{H}}$ of each element $\class{q1}{I\ d\mathbf{l}}$, and it circles the element.
:class: result
<img src="../../viz/img/L28-source-current.svg"
     alt="A short current element I dl pointing up, with its magnetic field H running in circles around the line of the element.">

$$\mathbf{B} = \mu\class{q2}{\mathbf{H}}$$
:::
:::{takeaway}
The flux of $\mathbf{D}$ out of a closed surface is $Q_\text{encl}$. The flux of $\mathbf{B}$ out of any closed surface is zero, because no magnetic charge exists.
:::

The two halves of statics run in parallel:

| | Electrostatics | Magnetostatics |
| :-- | :-- | :-- |
| Source | charge $dQ$ | current element $I\ d\mathbf{l}$ |
| Field | $\mathbf{E}$ (V/m) | $\mathbf{H}$ (A/m) |
| Flux density | $\mathbf{D} = \epsilon\mathbf{E}$ | $\mathbf{B} = \mu\mathbf{H}$ |
| Field of a source | Coulomb's law | Biot-Savart law |
| Net flux out of a closed surface | $Q_\text{encl}$ | $0$ |

In electrostatics the source is charge, and Coulomb's law gives the
field of each small piece of it. In magnetostatics the source is current, and
the Biot-Savart law gives the field of each small piece of a current path.
The figures draw both fields in teal: the electric field points away from its
source, and the magnetic field circles the current element, in purple.
Each theory has a field and a flux density, linked by a material constant. The
last row is where they differ. Lesson 20 showed that the flux of $\mathbf{D}$
out of a closed surface equals the charge inside. The flux of $\mathbf{B}$ out
of any closed surface is zero, because no magnetic charge exists to put inside
it.
::::

::::{frame} The Biot-Savart Law
:class: math-under

:::{present}
<img src="../../viz/img/L28-biot-savart.svg"
     alt="A wire carrying current I upward; a short element I dl on the wire, the vector R from the element to a field point at angle theta from the wire, and the field dH at the field point pointing into the page"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **current element** $\class{q1}{I\ d\mathbf{l}}$ is a short length $d\mathbf{l}$ of the path, pointing along the current $I$.
:::
:::{step} $\mathbf{R}$ points from the element to the field point, as it did from the charge in Lesson 18.
:::
:::{step} The **Biot-Savart law** gives the element's field. It falls as $1/R^2$, like Coulomb's law, with a cross product in place of a scalar.
$$\class{q2}{d\mathbf{H}} = \frac{\class{q1}{I\ d\mathbf{l}}\times\hat{\mathbf{R}}}{4\pi R^2} = \frac{\class{q1}{I\ d\mathbf{l}}\times\mathbf{R}}{4\pi R^3}$$
:::
:::{step} Right-hand rule: fingers along $d\mathbf{l}$, curled toward $\mathbf{R}$, put the thumb along $\class{q2}{d\mathbf{H}}$, here into the page. Its size carries $\sin\theta$.
:class: result
$$\vert d\mathbf{H}\vert = \frac{I\ dl\ \sin\theta}{4\pi R^2}$$
:::

A **current element** is a short length $d\mathbf{l}$ of a current path,
pointing along the current $I$. The **Biot-Savart law** gives the field
$d\mathbf{H}$ that the element produces at a field point. Like Coulomb's law,
it is an experimental result, and this course does not derive it. The vector
$\mathbf{R}$ is the one from Lesson 18: it points from the source, the element,
to the field point, and a prime marks source coordinates. The field falls off
as $1/R^2$, as the electric field of a point charge does, but its direction
comes from a cross product. With the fingers of the right hand along
$d\mathbf{l}$, curled toward $\mathbf{R}$, the thumb points along
$d\mathbf{H}$. In the figure the element, in purple, points up and
$\mathbf{R}$ points to the right, so $d\mathbf{H}$, in teal, points into the
page. The same rule in another form: with the right thumb along the current,
the fingers curl in the direction of the field. The magnitude of
the cross product carries a factor $\sin\theta$, where $\theta$ is the angle
between $d\mathbf{l}$ and $\mathbf{R}$, so an element produces no field along
its own line and the most field broadside to it.
::::

::::{frame} Three Current Elements
:class: compare

:::{step} Current in a thin wire is a filament. Its element is a length $d\mathbf{l}$ carrying the current $I$, in A.
<img src="../../viz/img/L28-el-filament.svg"
     alt="A thin curved wire with one short length of it marked as the current element I dl, pointing along the wire.">

$$\class{q1}{I\ d\mathbf{l}}$$
:::
:::{step} Current in a thin sheet has a **surface current density** $\mathbf{J}_s$, in A/m: the current per unit width across the flow.
<img src="../../viz/img/L28-el-sheet.svg"
     alt="A flat conducting sheet with current flowing across it, and one small patch of area ds marked as the current element J s ds.">

$$\class{q1}{\mathbf{J}_s\ ds}$$
:::
:::{step} Current through a volume has the density $\mathbf{J}$ of Lesson 27, in A/m², the current per unit area.
:class: result
<img src="../../viz/img/L28-el-volume.svg"
     alt="A thick conductor with current flowing along it, and one small box of volume dv inside it marked as the current element J dv.">

$$\class{q1}{\mathbf{J}\ dv}$$
:::
:::{takeaway}
Any of the three can replace $I\ d\mathbf{l}$ in the Biot-Savart law. The field of a whole current is the integral over its elements.
:::

Lesson 18 described spread-out charge by densities, and current works the same
way. Current in a thin wire is a filament with current $I$. We describe current
that flows in a thin sheet by the **surface current density** $\mathbf{J}_s$,
the current per unit width measured across the flow, and current through a
volume by the volume current density $\mathbf{J}$ of Lesson 27, the current per
unit area.

| Current flows in | Density | Units | Current element |
| :-- | :-- | :-- | :-- |
| a filament | $I$ | A | $I\ d\mathbf{l}$ |
| a surface | $\mathbf{J}_s$ | A/m | $\mathbf{J}_s\ ds$ |
| a volume | $\mathbf{J}$ | A/m² | $\mathbf{J}\ dv$ |

Each kind gives a current element, drawn in purple in the figures, and any of
the three can replace $I\ d\mathbf{l}$ in the Biot-Savart law. The field of the
whole current is the superposition of the fields of its elements, an integral
over the current path:

$$\mathbf{H} = \oint\frac{I\ d\mathbf{l}\times\mathbf{R}}{4\pi R^3}$$

We write the integral around a closed path because a steady current has to
flow in a closed circuit. When we compute the field of one straight segment,
we are computing that segment's share of the field, and the rest of the circuit
adds its own.
::::

::::{frame} A Straight Wire
:class: big-figure

:::{present}
<img src="../../viz/img/L28-finite-wire.svg"
     alt="A straight wire on the z axis from minus L/2 to L/2 carrying current I upward; an element dl at height z prime and its mirror image at minus z prime, the vectors R from each to a field point at distance rho on the bisecting plane, and the field dH there pointing into the page"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The element at height $z'$ points along the current.
$$d\mathbf{l} = \hat{\mathbf{z}}\ dz'$$
:::
:::{step} $\class{q1}{\mathbf{R}}$ runs from the element, at $z'\ \hat{\mathbf{z}}$, to the field point, at $\rho\ \hat{\boldsymbol{\rho}}$.
$$\class{q1}{\mathbf{R}} = \rho\ \hat{\boldsymbol{\rho}} - z'\ \hat{\mathbf{z}}, \qquad R = \sqrt{\rho^2 + z'^2}$$
:::
:::{step} In the cross product, $\hat{\mathbf{z}}\times\hat{\boldsymbol{\rho}} = \hat{\boldsymbol{\phi}}$ and $\hat{\mathbf{z}}\times\hat{\mathbf{z}} = 0$.
$$d\mathbf{l}\times\class{q1}{\mathbf{R}} = \hat{\boldsymbol{\phi}}\ \rho\ dz'$$
:::
:::{step} Right-hand rule: fingers along $d\mathbf{l}$, curled toward $\mathbf{R}$, put $\class{q2}{d\mathbf{H}}$ into the page. The element at $-z'$ does the same, so the fields add.
:class: result
:::

A straight wire on the $z$ axis carries current $I$ in the $+z$ direction from
$z = -L/2$ to $z = L/2$. We want $\mathbf{H}$ at a distance $\rho$ from the
wire, in the plane $z = 0$ that bisects it. This is the geometry of Lesson 18's
finite line charge, and we reuse its coordinates. The element at height $z'$
is $d\mathbf{l} = \hat{\mathbf{z}}\ dz'$, and the vector from it to the field
point, in purple in the figure, is
$\mathbf{R} = \rho\ \hat{\boldsymbol{\rho}} - z'\ \hat{\mathbf{z}}$,
with $R = \sqrt{\rho^2 + z'^2}$. The cross product is

$$d\mathbf{l}\times\mathbf{R} = \hat{\mathbf{z}}\ dz'\times\left(\rho\ \hat{\boldsymbol{\rho}} - z'\ \hat{\mathbf{z}}\right) = \hat{\boldsymbol{\phi}}\ \rho\ dz'$$

because
$\hat{\mathbf{z}}\times\hat{\boldsymbol{\rho}} = \hat{\boldsymbol{\phi}}$ and
$\hat{\mathbf{z}}\times\hat{\mathbf{z}} = 0$. Every element therefore produces
a field along $\hat{\boldsymbol{\phi}}$, circling the wire. The right-hand
rule agrees: with the fingers along $d\mathbf{l}$, curled toward $\mathbf{R}$,
the thumb points into the page at the field point, which is the direction of
$\hat{\boldsymbol{\phi}}$ there. For the line
charge, the $z$ components of the fields from $z'$ and $-z'$ canceled in
pairs. Here no element produces a $z$ component at all, and the fields from
$z'$ and $-z'$ both point into the page at the field point and add. The
figure draws the element at $-z'$ and its $\mathbf{R}$ dashed.
::::

::::{frame} The Field of the Wire
:class: chain

:::{step} We start from the Biot-Savart integral and substitute the cross product and $R^3$.
$$\begin{aligned} \mathbf{H} &= \int\frac{I\ d\mathbf{l}\times\mathbf{R}}{4\pi R^3} \\ &= \int_{-L/2}^{L/2}\frac{I\ \hat{\boldsymbol{\phi}}\ \rho\ dz'}{4\pi\left(\rho^2 + z'^2\right)^{3/2}} \end{aligned}$$
:::
:::{step} The field point stays put, so $\hat{\boldsymbol{\phi}}$ and $\rho$ come outside. Lesson 18 evaluated the integral that remains for the line charge.
$$= \hat{\boldsymbol{\phi}}\ \frac{I\rho}{4\pi}\left[\frac{z'}{\rho^2\sqrt{\rho^2 + z'^2}}\right]_{-L/2}^{L/2}$$
:::
:::{step} The two limits give equal and opposite values, and one factor of $\rho$ cancels.
:class: result
$$= \hat{\boldsymbol{\phi}}\ \frac{I L}{4\pi\rho\sqrt{\rho^2 + L^2/4}}$$
:::
:::{takeaway}
The line charge's field has this form with $\rho_\ell/\epsilon$ in place of $I$, but this field circles the wire.
:::

We substitute the cross product and $R^3 = (\rho^2 + z'^2)^{3/2}$ into the
Biot-Savart integral. The field point stays fixed while $z'$ varies, so
$\hat{\boldsymbol{\phi}}$ and $\rho$ come outside the integral. The integral
that remains is the one Lesson 18 evaluated for the line charge. The
substitution $z' = \rho\tan\alpha$ gives $dz' = \rho\sec^2\alpha\ d\alpha$ and
$\rho^2 + z'^2 = \rho^2\sec^2\alpha$, so the integrand becomes
$\cos\alpha/\rho^2$, whose antiderivative is $\sin\alpha/\rho^2$. The right
triangle with legs $\rho$ and $z'$ gives
$\sin\alpha = z'/\sqrt{\rho^2 + z'^2}$, which is the bracket. The two limits
give equal and opposite values, so the bracket is twice its value at $L/2$,
and one factor of $\rho$ cancels. The result has the same form as the line
charge's field, with $I$ in place of $\rho_\ell/\epsilon$, and a direction that
circles the wire instead of pointing away from it.
::::

::::{frame} The Long Wire
:class: math-under

:::{present}
<img src="../../viz/img/L28-long-wire.svg"
     alt="A long vertical wire carrying current I upward, with three circular field lines of H around it at distances rho, running counterclockwise seen from above"
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For $L \gg \rho$ the square root becomes $L/2$, and the length cancels. This is the field of an **infinite wire**.
$$\class{q2}{\mathbf{H}} = \hat{\boldsymbol{\phi}}\ \frac{I}{2\pi\rho}$$
:::
:::{step} The field lines are circles around the wire. With the right thumb along the current, the fingers curl along $\class{q2}{\mathbf{H}}$.
:::
:::{step} The field falls as $1/\rho$. A current of $1$ A gives $15.9$ A/m at $\rho = 1$ cm.
:class: result
$$B = \mu_0 H = 20.0\ \mu\text{T}$$
:::
:::{takeaway}
A centered wire 20 times longer than $\rho$ gives a field 0.5% below the infinite wire's.
:::

Close to a long wire, $\rho^2$ is negligible beside $L^2/4$, the square root
becomes $L/2$, and the length cancels. This limit checks the result, and it is
the field we will use most. The field of an **infinite wire**
circles it, with field lines that are circles centered on the wire, drawn in
teal, and it
falls off as $1/\rho$. The function of $L/\rho$ is the same one as for the
line charge, so Lesson 18's rule applies: a centered wire 20 times longer than
$\rho$ gives a field 0.5% below this result. A $1$ A current makes $20.0\ \mu$T at $1$ cm, comparable to the Earth's
field, so a compass held a centimeter from the wire turns noticeably. Lesson 29
finds this same field without an integral, with Ampere's law.
::::

::::{frame} Explore: A Wire and a Loop
:class: viz-frame

:::{present}
<iframe src="../../viz/biot-savart.html"
        width="100%" height="490"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="The magnetic field of a finite wire or a circular loop, seen in a plane through it, with a probe that reads the field"
        data-autosize>
</iframe>
:::

The widget shows the plane that contains the current. With **Finite wire**
selected, the field points into or out of the page, and each symbol's size
shows $\vert\mathbf{H}\vert$ on a logarithmic scale. Drag the purple probe to
read the field, and compare it with the long-wire formula $I/2\pi\rho$ in the
last readout. At the start, a $20$ cm wire carrying $1$ A gives $2.85$ A/m at
$\rho = 5$ cm, 89% of the long-wire value. Lengthen the wire, or move the
probe toward it, and the two readouts converge. With **Circular loop**
selected, the loop crosses the page twice, and the lines are field lines of
$\mathbf{H}$. Every line passes through the loop and returns around the
outside. With the probe on the axis, the last readout gives the on-axis result
we derive next, and the two agree.
::::

::::{frame} A Loop of Current
:class: big-figure

:::{present}
<img src="../../viz/img/L28-loop.svg"
     alt="A circular loop of radius a in the xy plane carrying current I counterclockwise; an element dl at angle phi prime and the element opposite it, the vectors R from each to a point at height z on the axis, and the two fields dH there, which lean toward the axis from opposite sides"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The element at angle $\phi'$ has length $a\ d\phi'$ and points along the current.
$$d\mathbf{l} = \hat{\boldsymbol{\phi}}'\ a\ d\phi'$$
:::
:::{step} $\class{q1}{\mathbf{R}}$ runs from the element, at $a\ \hat{\boldsymbol{\rho}}'$, to the field point, at $z\ \hat{\mathbf{z}}$. Its length is the same for every element.
$$\class{q1}{\mathbf{R}} = z\ \hat{\mathbf{z}} - a\ \hat{\boldsymbol{\rho}}', \qquad R = \sqrt{a^2 + z^2}$$
:::
:::{step} In the cross product, $\hat{\boldsymbol{\phi}}\times\hat{\mathbf{z}} = \hat{\boldsymbol{\rho}}$ and $\hat{\boldsymbol{\phi}}\times\hat{\boldsymbol{\rho}} = -\hat{\mathbf{z}}$.
$$d\mathbf{l}\times\class{q1}{\mathbf{R}} = a\ d\phi'\left(z\ \hat{\boldsymbol{\rho}}' + a\ \hat{\mathbf{z}}\right)$$
:::
:::{step} $\class{q2}{d\mathbf{H}}$ is perpendicular to $\mathbf{R}$ and leans away from the element. The opposite element cancels its radial part, and the $z$ parts add.
:class: result
:::

A circular loop of radius $a$ lies in the plane $z = 0$, centered on the $z$
axis, and carries current $I$ counterclockwise seen from above. We want the
field at height $z$ on the axis. This is the geometry of Lesson 19's ring of
charge, with a current element in place of the charge $dQ$ and a cross product
in place of a scalar. The element at angle $\phi'$ is
$d\mathbf{l} = \hat{\boldsymbol{\phi}}'\ a\ d\phi'$, using Lesson 17's
differential length along $\hat{\boldsymbol{\phi}}$, and the primes on the
unit vectors are a reminder that they belong to the element and turn as
$\phi'$ changes. The element sits at $a\ \hat{\boldsymbol{\rho}}'$ and the
field point at $z\ \hat{\mathbf{z}}$, so
$\mathbf{R} = z\ \hat{\mathbf{z}} - a\ \hat{\boldsymbol{\rho}}'$, with
$R = \sqrt{a^2 + z^2}$ for every element. The cross product is

$$\begin{aligned} d\mathbf{l}\times\mathbf{R} &= a\ d\phi'\ \hat{\boldsymbol{\phi}}'\times\left(z\ \hat{\mathbf{z}} - a\ \hat{\boldsymbol{\rho}}'\right) \\ &= a\ d\phi'\left(z\ \hat{\boldsymbol{\rho}}' + a\ \hat{\mathbf{z}}\right) \end{aligned}$$

The cyclic order
$\hat{\boldsymbol{\rho}}, \hat{\boldsymbol{\phi}}, \hat{\mathbf{z}}$ gives
$\hat{\boldsymbol{\phi}}\times\hat{\mathbf{z}} = \hat{\boldsymbol{\rho}}$ and
$\hat{\boldsymbol{\phi}}\times\hat{\boldsymbol{\rho}} = -\hat{\mathbf{z}}$,
which produce the two terms. The figure draws $\mathbf{R}$ in purple and the
field $d\mathbf{H}$ in teal, with the element opposite and its field dashed.
With the fingers along $d\mathbf{l}$, curled toward $\mathbf{R}$, the thumb
points up and away from the element, perpendicular to $\mathbf{R}$. The field
of the opposite element leans the other way, so the radial parts of the two
fields cancel and their $z$ parts add.
::::

::::{frame} The Field on the Axis
:class: chain

:::{step} $R$ is the same for every element, so $R^3$ comes outside the Biot-Savart integral with $I$ and $a$.
$$\begin{aligned} \mathbf{H} &= \oint\frac{I\ d\mathbf{l}\times\mathbf{R}}{4\pi R^3} \\ &= \frac{I a}{4\pi\left(a^2 + z^2\right)^{3/2}}\int_0^{2\pi}\left(z\ \hat{\boldsymbol{\rho}}' + a\ \hat{\mathbf{z}}\right)d\phi' \end{aligned}$$
:::
:::{step} $\hat{\boldsymbol{\rho}}'$ turns with $\phi'$ and integrates to zero over a full turn, as Lesson 19 showed. The $\hat{\mathbf{z}}$ term is constant.
$$= \frac{I a}{4\pi\left(a^2 + z^2\right)^{3/2}}\left(0 + 2\pi a\ \hat{\mathbf{z}}\right)$$
:::
:::{step} The $2\pi$ cancels against the $4\pi$, and the field points along the axis.
:class: result
$$= \hat{\mathbf{z}}\ \frac{I a^2}{2\left(a^2 + z^2\right)^{3/2}}$$
:::
:::{takeaway}
At the center, $z = 0$, the field is $H = I/2a$. A loop of radius $5$ cm carrying $1$ A gives $10.0$ A/m there.
:::

Every element is the same distance from the field point, so $R^3$ comes
outside the integral with $I$ and $a$. Two terms remain. The radial term
contains $\hat{\boldsymbol{\rho}}'$, which turns with $\phi'$, and Lesson 19
showed, for the ring of charge, that its integral around a full circle is
zero. The figure of the previous frame shows why:
the element opposite any element produces a field whose radial part is equal
and opposite, so the radial parts cancel in pairs and the axial parts add. The
axial term is constant, and its integral is $2\pi a$. For a loop of radius
$a = 5$ cm carrying $1$ A, the field at the center is $10.0$ A/m, or
$12.6\ \mu$T. One radius above the center, at $z = a$, the factor
$(a^2/(a^2 + z^2))^{3/2}$ is $2^{-3/2} = 0.354$, and the field drops to
$3.54$ A/m.
::::

::::{frame} Far from the Loop
:class: figure-first

:::{present}
<img src="../../viz/img/L28-loop-far.svg"
     alt="The field on the axis of a current loop, divided by its value at the center, against height over radius. It starts at 1 at the center and falls toward the field of a magnetic dipole with the same moment, which it matches within 6 percent beyond five radii."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Far from the loop, $z \gg a$, we drop $a^2$ beside $z^2$.
$$\class{q2}{\mathbf{H}} \approx \hat{\mathbf{z}}\ \frac{I a^2}{2 z^3}$$
:::
:::{step} We multiply top and bottom by $\pi$. The current times the loop's area is the **magnetic dipole moment** $m$, in A·m².
$$m = I\pi a^2$$
:::
:::{step} A small loop is a **magnetic dipole**. Its field falls as $1/z^3$ and depends only on $m$.
:class: result
$$\mathbf{H} \approx \hat{\mathbf{z}}\ \class{q1}{\frac{m}{2\pi z^3}}$$
:::
:::{takeaway}
The dipole form is 17% above the loop's field at $z = 3a$, 6% above at $5a$, and 1.5% above at $10a$.
:::

Far from the loop, $a^2 + z^2 \approx z^2$, and the denominator becomes
$2z^3$. This limit checks the result against a field we know from Module 2.
Multiplying top and bottom by $\pi$ collects the current and the area
of the loop into the **magnetic dipole moment** $m = I\pi a^2$, in A·m². The
far field depends only on $m$, so a loop with half the area and twice the
current produces the same far field. The result has the same form as the
on-axis field of the electric dipole in the Lesson 18 practice set,
$p/2\pi\epsilon z^3$, and the same $1/z^3$ falloff. The figure plots the
loop's field in teal and the dipole form in purple, both divided by the field
at the center, $I/2a$. The dipole form is 17% above the loop's field at
$z = 3a$, 6% above at $5a$, and 1.5% above at $10a$. For the $5$ cm loop at
$z = 50$ cm, ten radii away, the exact result gives $9.85$ mA/m and the
dipole approximation gives $10.0$ mA/m. A bar magnet,
and the Earth itself, have this same dipole field far away.
::::

::::{frame} Worked Example: A Square Loop
:::{present}
<img src="../../viz/img/L28-square-loop.svg"
     alt="A square loop of side s carrying current I counterclockwise, with one side highlighted; the distance s/2 from the center to that side, the distance s over root 2 to a corner, the dashed inscribed circle, and the field H at the center pointing out of the page"
     style="max-width: 380px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A square loop of side $s = 10$ cm carries $I = 1$ A. Each side is a finite wire with $L = s$ and $\rho = s/2$.
:::
:::{step} The square root is $\sqrt{s^2/4 + s^2/4} = s/\sqrt{2}$, so one side gives
$$H_\text{side} = \frac{I s}{4\pi\ (s/2)(s/\sqrt{2})} = \frac{\sqrt{2}\ I}{2\pi s} = 2.25\ \text{A/m}$$
:::
:::{step} By the right-hand rule every side puts $\class{q2}{\mathbf{H}}$ out of the page at the center, so the four fields add.
:class: result
$$\class{q2}{H} = \frac{2\sqrt{2}\ I}{\pi s} = 9.00\ \text{A/m}$$
:::
:::{takeaway}
The circular loop that fits inside the square, with $a = s/2$, gives $I/2a = 10.0$ A/m. The square's corners are farther from the center.
:::

:::{admonition} Worked example — the field at the center of a square loop
:class: tip
The center of the square lies on the bisecting plane of every side, a distance
$s/2$ from each, so the finite-wire result applies to each side with $L = s$
and $\rho = s/2$. The figure draws one side in purple. The square root is
$\sqrt{s^2/4 + s^2/4} = s/\sqrt{2}$, so one side contributes

$$H_\text{side} = \frac{I s}{4\pi\ (s/2)(s/\sqrt{2})} = \frac{\sqrt{2}\ I}{2\pi s} = 2.25\ \text{A/m}$$

By the right-hand rule, every side produces a field in the same direction at
the center: out of the page for a current that runs counterclockwise. The four
contributions add to $2\sqrt{2}\ I/\pi s = 9.00$ A/m, or $11.3\ \mu$T. A
circular loop that fits inside the square, with $a = s/2 = 5$ cm, gives
$I/2a = 10.0$ A/m. The square has more wire and encloses more area, but its
field at the center is 10% smaller, because the wire near the corners is
farther from the center, up to $s/\sqrt{2} = 7.07$ cm, and those elements see
the center at a smaller $\sin\theta$.
:::
::::

::::{frame} Example Problem: A Half-Circle Detour
:::{present}
A long wire on the $x$ axis carries $I = 3$ A toward $+x$. Between $x = -a$ and $x = a$ it follows a half circle of radius $a = 4$ cm through $y > 0$. Find $\mathbf{H}$ and $B$ at the origin.

<img src="../../viz/img/L28-detour.svg"
     alt="A wire along the x axis carrying current I toward plus x, which leaves the axis at x equals minus a, follows a half circle of radius a above the origin, and rejoins the axis at x equals a"
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
The path has three pieces, two straight and one curved, and the field at the
origin is the sum of their Biot-Savart integrals. On the two straight pieces
the element is $d\mathbf{l} = \hat{\mathbf{x}}\ dx'$, and the vector from it to
the origin is $\mathbf{R} = -x'\ \hat{\mathbf{x}}$. The two are parallel, so
$d\mathbf{l}\times\mathbf{R} = 0$, and the straight pieces contribute nothing
at the origin.

On the half circle, the current enters at $(-a, 0)$, where $\phi' = \pi$,
passes through $(0, a)$, and leaves at $(a, 0)$, where $\phi' = 0$, so
$\phi'$ runs from $\pi$ down to $0$. The element is
$d\mathbf{l} = \hat{\boldsymbol{\phi}}'\ a\ d\phi'$, and the limits carry the
direction of travel. The element sits at $a\ \hat{\boldsymbol{\rho}}'$ and the
field point is the origin, so $\mathbf{R} = -a\ \hat{\boldsymbol{\rho}}'$ and
$R = a$. We use
$\hat{\boldsymbol{\phi}}\times\hat{\boldsymbol{\rho}} = -\hat{\mathbf{z}}$,
which gives the cross product of this lesson's loop at $z = 0$, and integrate
over half of the circle:

$$\begin{aligned} d\mathbf{l}\times\mathbf{R} &= a\ d\phi'\ \hat{\boldsymbol{\phi}}'\times\left(-a\ \hat{\boldsymbol{\rho}}'\right) = \hat{\mathbf{z}}\ a^2\ d\phi' \\ \mathbf{H} &= \int_{\pi}^{0}\frac{I\ \hat{\mathbf{z}}\ a^2\ d\phi'}{4\pi a^3} = \hat{\mathbf{z}}\ \frac{I}{4\pi a}\left(0 - \pi\right) = -\hat{\mathbf{z}}\ \frac{I}{4a} \\ &= -\hat{\mathbf{z}}\ \frac{3}{4 \times 0.04} = -\hat{\mathbf{z}}\ 18.75\ \text{A/m} \end{aligned}$$

The magnitude is half of the full loop's $I/2a$, because half of the loop is
present. The current runs clockwise seen from $+z$, so the right-hand rule
also gives a field along $-\hat{\mathbf{z}}$. The flux density is

$$B = \mu_0 H = 4\pi \times 10^{-7} \times 18.75 = 23.6\ \mu\text{T}$$
:::
::::

::::{frame} Magnetic Field Lines Close
:class: figure-first

:::{present}
<img src="../../viz/img/L28-field-lines.svg"
     alt="Left, the field lines of an electric dipole, which start on the positive charge and end on the negative charge. Right, the field lines of a current loop in cross section, which pass through the loop and close around the outside"
     style="max-width: 1040px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Every electric field line starts on the positive charge and ends on the negative charge.
:::
:::{step} Every magnetic field line passes through the loop and returns around the outside. None of them ends.
:::
:::{step} No experiment has found a magnetic charge to end a line. A magnet cut in half becomes two magnets, each with both poles.
:class: result
:::

The figure draws the field lines of an electric dipole beside those of a small
current loop. Far away, the two patterns match, since both are dipole fields.
Near the sources they differ. Every electric field line starts on the positive
charge and ends on the negative one. Every magnetic field line passes through
the loop and returns around the outside, closing on itself, and none of them
ends anywhere. No experiment has found an isolated magnetic charge, a magnetic
monopole, that could start or end a line. Cutting a bar magnet in half
produces two smaller magnets, each with both poles.
::::

::::{frame} Every Element Has Zero Divergence
:class: chain

:::{step} We put one element at the origin, along $\hat{\mathbf{z}}$, with $\mathbf{R} = (x, y, z)$. Its field has no $z$ component.
$$d\mathbf{H} \propto \frac{\hat{\mathbf{z}}\times\mathbf{R}}{R^3} = \frac{(-y,\ x,\ 0)}{R^3}$$
:::
:::{step} The divergence has two terms. With $\partial R/\partial x = x/R$ and $\partial R/\partial y = y/R$, they cancel at every point away from the element.
$$\begin{aligned} \nabla\cdot d\mathbf{H} &\propto \frac{\partial}{\partial x}\left(\frac{-y}{R^3}\right) + \frac{\partial}{\partial y}\left(\frac{x}{R^3}\right) \\ &= \frac{3xy}{R^5} - \frac{3xy}{R^5} = 0 \end{aligned}$$
:::
:::{step} We can place any element on the $z$ axis this way, and divergence adds, so the field of any current has zero divergence.
:class: result
$$\nabla\cdot\mathbf{H} = 0$$
:::
:::{takeaway}
A field with zero divergence everywhere has no point where a field line starts or ends.
:::

The Biot-Savart law explains why the lines close, and we can show it for one
element. Choose coordinates with the element at the origin, pointing along
$\hat{\mathbf{z}}$. With $\mathbf{R} = (x, y, z)$ and
$R = \sqrt{x^2 + y^2 + z^2}$, the cross product is
$\hat{\mathbf{z}}\times\mathbf{R} = (-y, x, 0)$, so $d\mathbf{H}$ has no $z$
component and circles the element's own line. Its divergence has two terms. The
quotient rule with $\partial R/\partial x = x/R$ gives
$\partial(-y/R^3)/\partial x = 3xy/R^5$, and with $\partial R/\partial y = y/R$
it gives $\partial(x/R^3)/\partial y = -3xy/R^5$. The terms cancel at every
point away from the element. We can place any element on the $z$ axis this
way, so the field of every element has zero divergence, and so does their sum,
the field of any current in a uniform material. Lesson 17 showed that the
divergence of a field measures its sources. A field with zero divergence
everywhere has no point where lines start or end.
::::

::::{frame} Gauss's Law for Magnetism
:class: compare

:::{step} The **magnetic flux** through a surface counts the lines of $\class{q2}{\mathbf{B}}$ that cross it. Each line that enters the closed surface $\class{q1}{S}$ also leaves.
<img src="../../viz/img/L28-gauss-closed.svg"
     alt="Closed field lines of B crossing a dashed closed surface S, entering on one side and leaving on the other.">

$$\oint_{\class{q1}{S}} \class{q2}{\mathbf{B}}\cdot d\mathbf{s} = 0$$
:::
:::{step} The caps $\class{q1}{S_1}$ and $\class{q1}{S_2}$ share the edge $C$ and together close a surface, so the same flux crosses both.
:class: result
<img src="../../viz/img/L28-gauss-caps.svg"
     alt="A closed curve C with a flat cap S1 and a domed cap S2, both crossed by the same vertical field lines of B.">

$$\int_{\class{q1}{S_1}} \class{q2}{\mathbf{B}}\cdot d\mathbf{s} = \int_{\class{q1}{S_2}} \class{q2}{\mathbf{B}}\cdot d\mathbf{s}$$
:::
:::{takeaway}
Lesson 20's law has $Q_\text{encl}$ on the right. **Gauss's law for magnetism** has zero: no magnetic charge exists.
:::

The **magnetic flux** through a surface is $\int \mathbf{B}\cdot d\mathbf{s}$,
in webers (Wb), so that $1\ \text{T} = 1\ \text{Wb/m}^2$, and it counts the
field lines that cross the surface. Because
magnetic field lines close on themselves, a line that enters a closed surface
has to leave it somewhere, and the net flux out of the surface is zero. That is
**Gauss's law for magnetism**. Lesson 20's Gauss's law,
$\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{encl}$, has the
enclosed charge on the right side. Here the right side is zero for every
closed surface, because there is no magnetic charge to enclose. In the first
figure, each teal line that enters the purple surface $S$ leaves it again. One
consequence matters in
Module 4. Take two open surfaces that share the same boundary curve, the flat
cap $S_1$ and the dome $S_2$ on the curve $C$ in the second figure. Together they
form a closed surface, so the flux that enters through one
equals the flux that leaves through the other. With both normals chosen along
the field, the two integrals are equal. The flux through a circuit
therefore depends only on the circuit, not on which surface we draw across it.
::::

::::{frame} The Point Form
:class: chain

:::{step} The divergence theorem of Lesson 17 turns the flux out of a closed surface into a volume integral.
$$\oint_S \mathbf{B}\cdot d\mathbf{s} = \int_V \nabla\cdot\mathbf{B}\ dv = 0$$
:::
:::{step} The integral is zero over every volume, however small, so the integrand is zero everywhere. Lesson 21 used this argument for $\nabla\cdot\mathbf{D} = \rho_v$.
$$\nabla\cdot\mathbf{B} = 0$$
:::
:::{step} We check the infinite wire, $\mathbf{B} = \hat{\boldsymbol{\phi}}\ \mu I/2\pi\rho$. It has only a $\phi$ component, which depends only on $\rho$.
:class: result
$$\begin{aligned} \nabla\cdot\mathbf{B} &= \frac{1}{\rho}\frac{\partial\left(\rho B_\rho\right)}{\partial\rho} + \frac{1}{\rho}\frac{\partial B_\phi}{\partial\phi} + \frac{\partial B_z}{\partial z} \\ &= 0 + 0 + 0 \end{aligned}$$
:::
:::{takeaway}
$\nabla\cdot\mathbf{B} = 0$ is the **point form** of Gauss's law for magnetism: at no point does the magnetic field have a source or a sink.
:::

The divergence theorem of Lesson 17 turns the flux out of a closed surface into
the volume integral of the divergence over the region inside it. The flux is
zero for every closed surface, so the volume integral of $\nabla\cdot\mathbf{B}$
is zero over every volume, however small and wherever it sits. The only way an
integral can vanish over every volume is for the integrand to be zero
everywhere, which is the argument Lesson 21 used to reach
$\nabla\cdot\mathbf{D} = \rho_v$. The result, $\nabla\cdot\mathbf{B} = 0$, is
the **point form** of Gauss's law for magnetism: at no point does the magnetic
field have a source or a sink. In a uniform material $\mu$ is constant, so
$\nabla\cdot\mathbf{H} = 0$ as well, which is what the Biot-Savart law gave
for each element. The infinite wire's field passes the check:
it has only a $\phi$ component, and that component depends only on $\rho$, so
each of the three terms of the cylindrical divergence is zero.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Magnetic force | Force on a charge moving through $\mathbf{B}$ | $\mathbf{F} = q\ \mathbf{v}\times\mathbf{B}$ |
| $\mathbf{B}$, $\mathbf{H}$, $\mu$ | Flux density (T), field intensity (A/m), permeability | $\mathbf{B} = \mu\mathbf{H}$; $\mu_0 = 4\pi \times 10^{-7}$ H/m |
| Biot-Savart law | Field of a current element | $d\mathbf{H} = \dfrac{I\ d\mathbf{l}\times\mathbf{R}}{4\pi R^3}$ |
| Current elements | Filament, sheet, volume | $I\ d\mathbf{l}$, $\mathbf{J}_s\ ds$, $\mathbf{J}\ dv$ |
| Finite wire, bisecting plane | Length $L$, distance $\rho$ | $\dfrac{I L}{4\pi\rho\sqrt{\rho^2 + L^2/4}}\ \hat{\boldsymbol{\phi}}$ |
| Infinite wire | $L \gg \rho$ | $\dfrac{I}{2\pi\rho}\ \hat{\boldsymbol{\phi}}$ |
| Loop, on the axis | Radius $a$, height $z$ | $\dfrac{I a^2}{2(a^2 + z^2)^{3/2}}\ \hat{\mathbf{z}}$; $I/2a$ at the center |
| Magnetic dipole | Moment $m = I\pi a^2$ | far field on the axis $m/2\pi z^3$ |
| Gauss's law for magnetism | No magnetic charge; field lines close | $\oint \mathbf{B}\cdot d\mathbf{s} = 0$, $\nabla\cdot\mathbf{B} = 0$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L28_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L28_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 29**: Ampere's law finds the infinite wire's field with no integral.
- **Lesson 30**: Ampere's law for the coax, the solenoid, and the toroid, and the coax's $L'$.
:::

Today the Biot-Savart law gave the field of a wire and a loop, one current
element at a time. That method always works, but even a straight wire needs an
integral along its length, and for the most symmetric currents there is a
shortcut, as there was in Module 2. Lesson 29
introduces Ampere's law, the magnetic counterpart of Gauss's law, which finds
the infinite wire's field without an integral. Lesson 30 applies it to the coaxial
cable, the solenoid, and the toroid, and derives the inductance per unit
length $L'$ of the coax that Lesson 6 quoted.

Before Lesson 29, read sections 7.4, 7.5, and 7.9 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
