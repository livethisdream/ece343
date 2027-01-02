---
frame_view: true
---

# L21 - Gauss's Law (Differential Form)

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Gauss's Law (Differential Form)</h1>

<div class="title-rule"></div>

Today we shrink the Gaussian surface to a point and read the charge from the field.

Module 2: Electrostatics · Lesson 21

<div class="title-hero"><img src="../../viz/img/L21-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'; counter-reset: lo 1">
  <li>I can apply the integral and differential forms of Gauss's Law to calculate the electric field due to charge density in various geometries, including rectangular, cylindrical, and spherical coordinate systems.</li>
</ol>

:::{depth}
Lesson 20 derived Gauss's law in its integral form: the flux out of a closed
surface equals the charge inside. That form relates the field on a whole
surface to the charge in a whole volume, which made it a tool for finding the
field from a symmetric charge. Today we turn it around and make it local. We
let the surface shrink around a single point, and the flux per unit volume
becomes the **divergence** of $\mathbf{D}$. The result, $\nabla \cdot \mathbf{D} = \rho_v$,
is the **differential** or **point form** of Gauss's law, the first of
Maxwell's equations from Lesson 1. It reads the charge density at any point
directly from the field there, with no symmetry required.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 20: Gauss's law**, for any closed surface $S$ around a volume $V$

$$\oint_S \mathbf{D} \cdot d\mathbf{s} = Q_\text{encl} = \int_V \rho_v\  dv$$

**Lesson 17: the divergence theorem**

$$\oint_S \mathbf{D} \cdot d\mathbf{s} = \int_V \left(\nabla \cdot \mathbf{D}\right) dv$$
:::

Lesson 20 derived Gauss's law from Coulomb's law: the net electric flux out of
any closed surface $S$ equals the charge enclosed. When the charge is spread
through the volume $V$ inside the surface with a volume charge density
$\rho_v$, in C/m³, the enclosed charge is the integral of $\rho_v$ over that
volume. The law holds for every surface, large or small, and today we use
the small ones.

Lesson 17 gave us the tool for that. It divided a volume into small cells and
added the flux out of each one. The flux through every face that two cells
share cancels, so the sum is the flux through the outer surface $S$, and the
same sum is the volume integral of the divergence. That is the **divergence
theorem**. It assumes that $\mathbf{D}$ is finite and differentiable at every
point of $V$, so that every cell has a divergence to contribute.
::::

::::{frame} Divergence Is Flux per Volume
:::{present}
<img src="../../viz/img/L21-shrink.svg"
     alt="A region of charge with a point in it. Two dashed closed surfaces surround the point, and a third, smaller surface S encloses a small volume delta v around it, with the flux density D pointing out through S"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The flux out of a closed surface $\class{q1}{S}$ depends on how large the surface is.
$$\class{q1}{\oint_S \mathbf{D} \cdot d\mathbf{s}}$$
:::
:::{step} We divide by the enclosed volume $\class{q2}{\Delta v}$ and shrink $S$ onto the point. Lesson 17 named the limit the **divergence**.
$$\nabla \cdot \mathbf{D} = \lim_{\Delta v \to 0} \frac{\class{q1}{\oint_S \mathbf{D} \cdot d\mathbf{s}}}{\class{q2}{\Delta v}}$$
:::
:::{step} For a small box, Lesson 17 turned that limit into derivatives.
:class: result
$$\nabla \cdot \mathbf{D} = \frac{\partial D_x}{\partial x} + \frac{\partial D_y}{\partial y} + \frac{\partial D_z}{\partial z}$$
:::
:::{takeaway}
The divergence is a scalar. It is positive where more flux leaves a small region than enters it, and zero where the two balance.
:::

The flux out of a closed surface depends on how big the surface is. To get a
quantity that describes a single point, we divide the flux by the volume
$\Delta v$ that the surface encloses and let the surface shrink down onto the
point, as the figure shows: the dashed surfaces are earlier, larger choices,
and the purple surface $S$ encloses the small teal volume $\Delta v$. The
limit is the **divergence** of $\mathbf{D}$ at that point. It is a scalar:
positive where more flux leaves a small neighborhood of the point than enters
it, negative where more enters than leaves, and zero where the two balance.

Lesson 17 introduced the divergence for any vector field and computed it for
a small box with edges $\Delta x$, $\Delta y$, and $\Delta z$. The net flux
out of the two faces normal to $x$ is
$\left[D_x(x+\Delta x) - D_x(x)\right]\Delta y\ \Delta z$, and dividing by the
volume leaves a difference quotient that becomes $\partial D_x/\partial x$ as
the box shrinks. The other two pairs of faces give the other two terms. So in
Cartesian coordinates the divergence is the sum of each component's rate of
change along its own direction. Only $D_x$ changing with $x$ counts; $D_x$
changing with $y$ moves flux along the face, not through it.

In cylindrical and spherical coordinates the faces of the small volume grow
with radius, and that growth puts extra factors inside the derivatives.
Lesson 17 derived both forms, and they are on the equation sheet:

$$\begin{aligned} \nabla \cdot \mathbf{D} &= \frac{1}{\rho}\frac{\partial}{\partial\rho}\left(\rho D_\rho\right) + \frac{1}{\rho}\frac{\partial D_\phi}{\partial\phi} + \frac{\partial D_z}{\partial z} \\ \nabla \cdot \mathbf{D} &= \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 D_r\right) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\  D_\theta\right) + \frac{1}{r\sin\theta}\frac{\partial D_\phi}{\partial\phi} \end{aligned}$$

In the cylindrical form, for example, the curved face at $\rho + \Delta\rho$
is larger than the one at $\rho$ by the ratio of the radii, so it is the
product $\rho D_\rho$, not $D_\rho$ alone, whose change counts. Choose the
system that matches the symmetry of the field: a radial field in spherical
coordinates has only one term.
::::

::::{frame} Gauss's Law at a Point
:class: chain

:::{step} We start from Lesson 20's Gauss's law, with the enclosed charge written as a volume integral.
$$\oint_S \mathbf{D} \cdot d\mathbf{s} = \int_V \rho_v\  dv$$
:::
:::{step} Lesson 17's divergence theorem replaces the flux with the volume integral of the divergence.
$$\int_V \left(\nabla \cdot \mathbf{D}\right) dv = \int_V \rho_v\  dv$$
:::
:::{step} We move both integrals to one side. The result holds for every volume $V$, however small.
$$\int_V \left(\nabla \cdot \mathbf{D} - \rho_v\right) dv = 0$$
:::
:::{step} An integral that is zero over every volume has an integrand that is zero at every point.
:class: result
$$\nabla \cdot \mathbf{D} = \rho_v$$
:::
:::{takeaway}
This is the **point form** of Gauss's law. Where the permittivity is constant, it reads $\nabla \cdot \mathbf{E} = \rho_v/\epsilon$.
:::

Now we derive the point form. The first line is Gauss's law from Lesson 20,
with the enclosed charge written as a volume integral. The divergence theorem
replaces the flux on the left with the volume integral of
$\nabla \cdot \mathbf{D}$, so both sides are integrals over the same volume.
Moving them to one side gives the third line. It holds for **every** volume,
however small and wherever it sits. Suppose the integrand were positive at some
point where it is continuous. Then it would stay positive throughout a small
region around that point, and the integral over that region would be positive,
not zero. The same argument rules out a negative value. So the integrand must
be zero everywhere, which is the fourth line: the **differential form** or
**point form** of Gauss's law. In a material with constant permittivity, it
reads $\nabla \cdot \mathbf{E} = \rho_v/\epsilon$.
::::

::::{frame} Divergence Marks the Charge
:class: figure-first

:::{present}
<img src="../../viz/img/L21-sources.svg"
     alt="Three fields, each with a small dashed region. Inside a uniform charge the field grows outward and its divergence is positive. Outside a point charge the field spreads out and weakens, and its divergence is zero. A uniform field also has zero divergence"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Inside a uniform charge the field grows outward, so more flux leaves the dashed region than enters it.
$$\nabla \cdot \mathbf{D} = \rho_v > 0$$
:::
:::{step} Outside a point charge the field spreads but weakens as $1/r^2$, so the flux in equals the flux out.
$$\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\ \frac{Q}{4\pi r^2}\right) = 0$$
:::
:::{step} A uniform field enters and leaves the region equally.
$$\nabla \cdot \mathbf{D} = 0$$
:::
:::{takeaway}
The divergence is nonzero only where there is charge. All of a point charge's flux comes from $r = 0$, where $\mathbf{D}$ is infinite and the formula fails.
:::

The three panels show why the divergence is not the same as the field
"spreading out." On the left, inside a region of uniform positive charge, the
field grows as it moves outward, so more flux leaves the dashed circle than
enters it, and the divergence is positive. In the middle, outside a point
charge, the field lines spread apart, but the field weakens as $1/r^2$ just
fast enough that the flux entering the circle on its near side equals the flux
leaving on its far side, and the divergence is zero. On the right, a uniform
field enters and leaves the circle equally, and the divergence is again zero.
The point form says the same thing in one line: the divergence is the charge
density, so it is zero wherever there is no charge, however the field looks.

We can check the middle panel with the spherical form. The field of a point
charge has only a radial component, $D_r = Q/4\pi r^2$, so the divergence has
a single term:

$$\nabla \cdot \mathbf{D} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 \cdot \frac{Q}{4\pi r^2}\right) = \frac{1}{r^2}\frac{\partial}{\partial r}\left(\frac{Q}{4\pi}\right) = 0, \quad r > 0$$

Multiplying $D_r$ by $r^2$ cancels the $1/r^2$, and the derivative of a
constant is zero. The divergence vanishes at every point except the origin,
where the formula divides by zero.

This looks like a contradiction. A sphere around the charge carries a flux of
$Q$, yet the divergence theorem seems to say the flux is the volume integral of
zero. It is not a contradiction, because the theorem does not apply to that
sphere. The theorem needs $\mathbf{D}$ to be finite and differentiable
throughout the volume, and $\mathbf{D}$ is infinite at $r = 0$. All of the
charge sits at the one point where our formula for the divergence fails, and all
of the flux $Q$ comes from that point. For a volume that leaves the origin out,
the theorem holds, and the flux through its surface is zero, as Lesson 20 found
for a charge outside the surface.
::::

::::{frame} Worked Example: Charge From a Field
:class: chain

:::{step} We want $\rho_v$ at the point $(2, -2, 0)$ for this field in free space, in V/m.
$$\mathbf{E} = \hat{\mathbf{x}}\ 3x^2 + \hat{\mathbf{y}}\ 2z + \hat{\mathbf{z}}\ x^2 z$$
:::
:::{step} In free space $\mathbf{D} = \epsilon_0\mathbf{E}$, so the point form gives $\rho_v$ from the Cartesian divergence of $\mathbf{E}$.
$$\rho_v = \epsilon_0\left[\frac{\partial}{\partial x}\left(3x^2\right) + \frac{\partial}{\partial y}\left(2z\right) + \frac{\partial}{\partial z}\left(x^2 z\right)\right]$$
:::
:::{step} We differentiate each component along its own direction, so $E_y = 2z$ contributes nothing.
$$\rho_v = \epsilon_0\left(6x + 0 + x^2\right)$$
:::
:::{step} At $x = 2$ the bracket is $12 + 4 = 16\ \text{V/m}^2$.
:class: result
$$\rho_v = \left(8.854 \times 10^{-12}\right)\left(16\right) = 142\ \text{pC/m}^3$$
:::
:::{takeaway}
This field has no symmetry, so no Gaussian surface would find its charge. The point form needs only derivatives.
:::

:::{admonition} Worked example — the charge density from a known field
:class: tip
In free space, $\mathbf{E} = \hat{\mathbf{x}}\ 3x^2 + \hat{\mathbf{y}}\ 2z + \hat{\mathbf{z}}\ x^2 z$
V/m, and we want $\rho_v$ at $(2, -2, 0)$. The field has Cartesian
components, so we use the Cartesian divergence and take each component's
derivative along its own direction:

- $E_x = 3x^2$ depends on $x$, and $\partial E_x/\partial x = 6x$.
- $E_y = 2z$ does not depend on $y$, so $\partial E_y/\partial y = 0$, even though $E_y$ is not zero.
- $E_z = x^2 z$ gives $\partial E_z/\partial z = x^2$.

In free space, $\mathbf{D} = \epsilon_0\mathbf{E}$, so

$$\rho_v = \epsilon_0 \nabla \cdot \mathbf{E} = \epsilon_0\left(6x + x^2\right)$$

At $x = 2$ the bracket is $12 + 4 = 16$ V/m², and the point's $y$ and $z$
coordinates do not enter. The charge density is

$$\rho_v = 8.854 \times 10^{-12} \times 16 = 1.42 \times 10^{-10}\ \text{C/m}^3 = 142\ \text{pC/m}^3$$

The integral form could not have done this: the field has no symmetry, and no
Gaussian surface would let us pull it out of the integral.
:::
::::

::::{frame} Worked Example: The Cylinder of Charge
:::{present}
<img src="../../viz/img/L21-cylinder.svg"
     alt="A cylinder of uniform charge of radius a, seen end on. Inside it the flux density points outward and grows with distance from the axis. Outside it the flux density points outward and weakens with distance"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 20 found $D_\rho$ for a long cylinder of uniform charge $\rho_v$ and radius $a$, inside and outside.
$$D_\rho = \class{q1}{\frac{\rho_v\ \rho}{2}} \quad \text{and} \quad D_\rho = \class{q2}{\frac{\rho_v\ a^2}{2\rho}}$$
:::
:::{step} The field is radial, so Lesson 17's cylindrical divergence has one term. Inside, it returns the charge density we started with.
$$\frac{1}{\rho}\frac{\partial}{\partial\rho}\left(\rho \cdot \class{q1}{\frac{\rho_v\ \rho}{2}}\right) = \frac{1}{\rho} \cdot \rho_v\ \rho = \rho_v$$
:::
:::{step} Outside, the product $\rho D_\rho$ is constant, so the divergence is zero.
:class: result
$$\frac{1}{\rho}\frac{\partial}{\partial\rho}\left(\rho \cdot \class{q2}{\frac{\rho_v\ a^2}{2\rho}}\right) = 0$$
:::
:::{takeaway}
The point form returns $\rho_v$ inside the charge and zero outside it, so the two forms of Gauss's law agree.
:::

Lesson 20 used the integral form to find the flux density of an infinitely
long cylinder of uniform charge: $D_\rho = \rho_v\rho/2$ inside and
$D_\rho = \rho_v a^2/(2\rho)$ outside. The figure shows the cylinder end on,
with the field inside it in purple and the field outside it in teal. The
point form lets us check that result. The field is radial and depends only on
$\rho$, so the cylindrical divergence has a single term. Inside,
$\rho D_\rho = \rho_v\rho^2/2$, whose derivative is $\rho_v\rho$, and dividing
by $\rho$ returns exactly the charge density we started with. Outside,
$\rho D_\rho = \rho_v a^2/2$ is constant, its derivative is zero, and the
charge density is zero, as it should be outside the charge. The two forms
agree.
::::

::::{frame} Worked Example: Two Counts of Charge
:class: compare

:::{step} Inside a ball of radius $a$, $D_r = D_0 r^2/a^2$.
<img src="../../viz/img/L21-ball-density.svg"
     alt="A ball of radius a whose charge density is zero at the center and grows toward the surface, with a radial field that also grows outward">

$$\rho_v = \frac{1}{r^2}\frac{\partial}{\partial r}\left(\frac{D_0 r^4}{a^2}\right) = \frac{4 D_0 r}{a^2}$$
:::
:::{step} Each shell $\class{q1}{dv} = 4\pi r^2\ dr$ holds a charge $\rho_v\ \class{q1}{dv}$.
<img src="../../viz/img/L21-ball-volume.svg"
     alt="The same ball with one thin spherical shell of volume dv marked">

$$Q = \int_0^a \frac{4D_0 r}{a^2}\ \class{q1}{dv} = 4\pi a^2 D_0$$
:::
:::{step} On the surface $r = a$ the flux density is $\class{q2}{D_0}$.
:class: result
<img src="../../viz/img/L21-ball-surface.svg"
     alt="The surface of the ball at r equals a, with the flux density D zero pointing outward all around it">

$$Q = \oint_{r=a} \mathbf{D} \cdot d\mathbf{s} = \class{q2}{D_0} \cdot 4\pi a^2$$
:::
:::{takeaway}
Both counts agree, as the divergence theorem requires.
:::

Suppose a ball of radius $a$ has the radial flux density
$D_r = D_0 r^2/a^2$ inside it. The point form gives the charge density: the
spherical divergence of $D_r$ is $(1/r^2)\ \partial(D_0 r^4/a^2)/\partial r = 4D_0 r^3/(a^2 r^2)$,
so $\rho_v = 4D_0 r/a^2$, a density that grows from zero at the center.

We can count the total charge two ways. Integrating the density over the ball,
with the volume element $r^2\sin\theta\ dr\ d\theta\ d\phi$,

$$Q = \int_0^{2\pi}\!\!\int_0^\pi\!\!\int_0^a \frac{4D_0 r}{a^2}\  r^2 \sin\theta\  dr\  d\theta\  d\phi = 4\pi a^2 D_0$$

The angles give $4\pi$, which is why the slide writes the element as the
shell $4\pi r^2\ dr$, and the radial integral gives
$(4D_0/a^2)(a^4/4) = D_0 a^2$, for a total of $4\pi a^2 D_0$. Integrating the
flux over the surface $r = a$, where $D_r = D_0$, gives $D_0$ times the area
$4\pi a^2$: the same charge. That agreement is the divergence theorem at
work, and either count is a check on the other.
::::

::::{frame} Worked Example: A Slab of Charge
:::{present}
<img src="../../viz/img/L21-slab.svg"
     alt="A slab of uniform charge between x equals minus d and x equals d. Inside it the flux density points away from the center plane and grows with distance from it. Outside it the flux density is constant. Below, a plot of D x against x rises in a straight line from minus rho v d at minus d to rho v d at d, and is flat outside"
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A slab of uniform charge $\rho_v$ fills $-d < x < d$. It looks the same after any shift in $y$ or $z$, so $\mathbf{D} = \hat{\mathbf{x}}\ D_x(x)$.
$$\frac{dD_x}{dx} = \rho_v$$
:::
:::{step} We integrate once inside the slab.
$$D_x = \rho_v\ x + C$$
:::
:::{step} A mirror through $x = 0$ leaves the slab unchanged, so $D_x(-x) = -D_x(x)$, which makes $C = 0$.
$$\class{q1}{D_x = \rho_v\ x}, \quad \vert x\vert < d$$
:::
:::{step} Outside, $\rho_v = 0$, so $D_x$ is constant, and it cannot jump at the edge.
:class: result
$$\class{q2}{D_x = \pm\rho_v\ d}, \quad \vert x\vert > d$$
:::
:::{takeaway}
From outside, the slab is a sheet with $\rho_s = 2d\ \rho_v$, and Lesson 20's sheet gives the same $D = \rho_s/2 = \rho_v\ d$.
:::

The point form also runs from the charge to the field. We integrate it, and a
symmetry or a boundary condition fixes the constant of integration. Take a slab
of uniform charge density $\rho_v$ that fills the region $-d < x < d$ and
extends without limit in $y$ and $z$. Sliding the slab in $y$ or $z$ leaves it
unchanged, so $\mathbf{D} = \hat{\mathbf{x}}\ D_x(x)$, and the Cartesian
divergence has one term.

Inside the slab, $dD_x/dx = \rho_v$, and integrating once gives
$D_x = \rho_v x + C$. Reflecting the slab through the plane $x = 0$ leaves it
unchanged, so the field on one side mirrors the field on the other:
$D_x(-x) = -D_x(x)$. At $x = 0$ that requires $D_x = 0$, so $C = 0$ and
$D_x = \rho_v x$. The field grows linearly from zero at the center, which is
the purple line in the figure.

Outside, $\rho_v = 0$, so $dD_x/dx = 0$ and $D_x$ is a constant, in teal. The
charge density is finite everywhere, so the derivative of $D_x$ is finite and
$D_x$ cannot jump at the edge. Matching at $x = d$ gives $D_x = \rho_v d$ for
$x > d$, and by the mirror symmetry $D_x = -\rho_v d$ for $x < -d$.

We check this against Lesson 20. From outside, the slab holds a charge
$\rho_s = 2d\ \rho_v$ on each square meter of its face, and Lesson 20's infinite
sheet gives $D = \rho_s/2 = \rho_v d$ on each side, pointing away from it. The
two forms agree. Divide by $\epsilon$ for $\mathbf{E}$.
::::

::::{frame} Example Problem: Charge Near the Edge
:::{present}
A long cylinder of radius $a = 2\ \text{cm}$ in free space carries $\rho_v = \rho_0\ \rho/a$, with $\rho_0 = 6\ \mu\text{C/m}^3$.

Integrate the point form to find $\mathbf{E}$ at $\rho = 1\ \text{cm}$ and at $\rho = 4\ \text{cm}$.

<img src="../../viz/img/L21-ep.svg"
     alt="The cylinder seen end on, with a charge density that grows from zero on the axis to its largest value at the radius a of 2 centimeters. One field point is 1 centimeter from the axis, inside the cylinder, and the other is 4 centimeters from the axis, outside it."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
The cylinder is long and its charge depends only on $\rho$, so
$\mathbf{D} = \hat{\boldsymbol{\rho}}\ D_\rho(\rho)$, and only the first term
of Lesson 17's cylindrical divergence remains.

Inside the cylinder, $\rho < a$, we multiply the point form by $\rho$ and
integrate once:

$$\begin{aligned} \frac{1}{\rho}\frac{d}{d\rho}\left(\rho D_\rho\right) &= \frac{\rho_0\ \rho}{a} \\ \frac{d}{d\rho}\left(\rho D_\rho\right) &= \frac{\rho_0\ \rho^2}{a} \\ \rho D_\rho &= \frac{\rho_0\ \rho^3}{3a} + C \end{aligned}$$

On the axis, $\rho = 0$, the left side is zero provided $D_\rho$ is finite
there. It is finite because the axis carries no line charge, so $C = 0$ and

$$D_\rho = \frac{\rho_0\ \rho^2}{3a}, \quad \rho < a$$

Outside the cylinder, $\rho > a$, the charge density is zero, so

$$\begin{aligned} \frac{1}{\rho}\frac{d}{d\rho}\left(\rho D_\rho\right) &= 0 \\ \rho D_\rho &= C_2 \end{aligned}$$

The charge density is finite everywhere, so $D_\rho$ cannot jump at the
surface, which is the argument we used for the slab. We match the two
solutions at $\rho = a$:

$$\begin{aligned} C_2 &= a\ \frac{\rho_0\ a^2}{3a} = \frac{\rho_0\ a^2}{3} \\ D_\rho &= \frac{\rho_0\ a^2}{3\rho}, \quad \rho > a \end{aligned}$$

At $\rho = 1\ \text{cm}$ we are inside the cylinder:

$$\begin{aligned} D_\rho &= \frac{(6 \times 10^{-6})(0.01)^2}{3(0.02)} = 10\ \text{nC/m}^2 \\ \mathbf{E} &= \hat{\boldsymbol{\rho}}\ \frac{10 \times 10^{-9}}{8.854 \times 10^{-12}} = 1.13\ \hat{\boldsymbol{\rho}}\ \text{kV/m} \end{aligned}$$

At $\rho = 4\ \text{cm}$ we are outside it:

$$\begin{aligned} D_\rho &= \frac{(6 \times 10^{-6})(0.02)^2}{3(0.04)} = 20\ \text{nC/m}^2 \\ \mathbf{E} &= \hat{\boldsymbol{\rho}}\ \frac{20 \times 10^{-9}}{8.854 \times 10^{-12}} = 2.26\ \hat{\boldsymbol{\rho}}\ \text{kV/m} \end{aligned}$$

We can check the outside field against the integral form. The charge on one
meter of the cylinder is

$$\frac{Q}{L} = \int_0^{2\pi}\!\!\int_0^a \frac{\rho_0\ \rho}{a}\ \rho\ d\rho\ d\phi = \frac{2\pi\rho_0 a^2}{3} = 5.03\ \text{nC/m}$$

and Lesson 20's line-charge result, with $\rho_\ell = Q/L$, returns the same
field:

$$D_\rho = \frac{\rho_\ell}{2\pi\rho} = \frac{\rho_0\ a^2}{3\rho}$$

Inside, the field grows as $\rho^2$, faster than the uniform cylinder's
$\rho$, because more of the charge lies toward the edge.
:::
::::

::::{frame} Flux Begins on Charge
:::{present}
<img src="../../viz/img/L21-lines.svg"
     alt="A positive charge on the left and a negative charge on the right. Flux lines leave the positive charge in every direction and curve around to end on the negative charge"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The point form is the first of the four Maxwell's equations from Lesson 1.
$$\nabla \cdot \mathbf{D} = \rho_v$$
:::
:::{step} Flux lines begin on positive charge, where the divergence is positive, and end on negative charge, where it is negative.
:::
:::{step} In a charge-free region, such as the dielectric of a coaxial cable, as much flux enters each point as leaves it.
:class: result
$$\nabla \cdot \mathbf{D} = 0$$
:::
:::{takeaway}
We derived the point form for static charge, but it also holds for fields that change in time.
:::

The point form of Gauss's law is the first of the four Maxwell's equations
listed in Lesson 1. We derived it for static charges, but it holds for fields
that change in time as well, and it is one of the equations Module 4 combines
to produce electromagnetic waves. In words, it says that electric flux begins on
positive charge and ends on negative charge, and nowhere else, as the lines
between the two charges in the figure do. In a region with
no charge, such as the dielectric of a coaxial cable or the air around an
antenna, the divergence of $\mathbf{D}$ is zero. Lesson 23 combines that fact
with the electric potential of Lesson 22 to get Laplace's equation.
::::

::::{frame} Integral Form or Point Form
:class: compare

:::{step} The integral form relates the flux through a surface $\class{q1}{S}$ to the charge inside it. It finds $\mathbf{D}$ when the charge is symmetric.
<img src="../../viz/img/L21-form-integral.svg"
     alt="A closed surface S around a charge Q enclosed, with flux pointing out through the surface all around">

$$\class{q1}{\oint_S \mathbf{D} \cdot d\mathbf{s}} = Q_\text{encl}$$
:::
:::{step} The point form relates the field near one point to the charge density $\class{q2}{\rho_v}$ there. It finds $\rho_v$ from any $\mathbf{D}$.
:class: result
<img src="../../viz/img/L21-form-point.svg"
     alt="A field that grows from left to right across a region of charge, with one small box marked at a point where the charge density is rho v">

$$\nabla \cdot \mathbf{D} = \class{q2}{\rho_v}$$
:::
:::{takeaway}
The point form also finds $\mathbf{D}$ from $\rho_v$. We integrate it, and a symmetry or a boundary condition fixes the constant.
:::

The two forms are the same law, connected by the divergence theorem, and each
answers a different question. The integral form finds the field when we know
the charge and the charge is symmetric, as in Lesson 20. The point form most
often goes the other way: given any field, it gives the charge density at every
point by differentiation, with no symmetry needed. It can also find the field
from the charge, as the slab showed. Then it is a differential equation for
$\mathbf{D}$, and we need a symmetry or a boundary condition to fix the constant
of integration. Lesson 23 solves a boundary-value problem of that kind for the
potential.

| | Integral form | Point form |
| :-- | :-- | :-- |
| Equation | $\oint_S \mathbf{D} \cdot d\mathbf{s} = Q_\text{encl}$ | $\nabla \cdot \mathbf{D} = \rho_v$ |
| Relates | flux on a surface to charge inside | field near a point to charge there |
| Use it to | find $\mathbf{D}$ from symmetric charge | find $\rho_v$ from $\mathbf{D}$, or integrate for $\mathbf{D}$ |
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Divergence | Net outward flux per unit volume, as the volume shrinks | $\lim_{\Delta v \to 0} \oint_S \mathbf{D}\cdot d\mathbf{s}/\Delta v$ |
| Cartesian divergence | Each component's rate of change along its own axis | $\frac{\partial D_x}{\partial x} + \frac{\partial D_y}{\partial y} + \frac{\partial D_z}{\partial z}$ |
| Divergence theorem | Flux out of $S$ equals the divergence summed through $V$ | $\oint_S \mathbf{D}\cdot d\mathbf{s} = \int_V \nabla\cdot\mathbf{D}\  dv$ |
| Point form of Gauss's law | Divergence of $\mathbf{D}$ equals the charge density | $\nabla \cdot \mathbf{D} = \rho_v$ |
| Charge-free region | No divergence, however the field looks | $\nabla \cdot \mathbf{D} = 0$ |
| Point charge, $r > 0$ | Field spreads, but its divergence is zero | $\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 \frac{Q}{4\pi r^2}\right) = 0$ |
| Field from charge | Integrate the point form; symmetry fixes the constant | slab: $D_x = \rho_v x$ inside, $\pm\rho_v d$ outside |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L21_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L21_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 22**: the work to move a charge through the field defines the electric potential $V$, and $\mathbf{E} = -\nabla V$.
- **Lesson 23**: $\nabla \cdot \mathbf{D} = 0$ with $\mathbf{E} = -\nabla V$ gives Laplace's equation.
:::

Lessons 18 through 21 described the electric field by its sources: Coulomb's
law and the two forms of Gauss's law. Lesson 22 describes it a second way, by
the work needed to move a charge through it. That work defines the **electric
potential** $V$, a scalar, and the field turns out to be its negative
gradient. Lesson 23 then puts the two descriptions together: substituting
$\mathbf{E} = -\nabla V$ into today's $\nabla \cdot \mathbf{D} = 0$ gives
**Laplace's equation**, which finds the potential between conductors from their
voltages alone.

Before Lesson 22, read sections 5.9, 5.10, and 5.15 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
