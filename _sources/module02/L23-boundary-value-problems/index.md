---
frame_view: true
---

# L23 - Boundary Value Problems and Electric Potential

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Boundary Value Problems and Electric Potential</h1>

<div class="title-rule"></div>

Today we find the potential from the voltages on the conductors, without knowing where the charge sits.

Module 2: Electrostatics · Lesson 23

<div class="title-hero"><img src="../../viz/img/L23-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'; counter-reset: lo 2">
  <li>I can calculate the electric field from the scalar electric potential in a variety of geometries.</li>
</ol>

:::{depth}
Lesson 22 found the potential by integrating over charges we already knew. In
a capacitor or a cable we know something different: the voltage on each
conductor. The charge on the conductors arranges itself to produce those
voltages, and we do not know in advance where it sits. Today we combine
Gauss's law with $\mathbf{E} = -\nabla V$ to get a single differential
equation for the potential, **Poisson's equation**, and its charge-free form,
**Laplace's equation**. We prove that a solution matching the conductor
voltages is the only one, then solve the equation for the parallel-plate
capacitor and the coaxial line, and find the field from each solution.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 21: Gauss's law in point form.** **Lesson 22: the field from the potential.**

$$\nabla\cdot\mathbf{D} = \rho_v, \qquad \mathbf{D} = \epsilon\mathbf{E}, \qquad \mathbf{E} = -\nabla V$$
:::

Lesson 21 applied the divergence theorem to Gauss's law and found its point
form: the divergence of the electric flux density $\mathbf{D}$ at a point
equals the volume charge density $\rho_v$ there. In a simple material,
Lesson 2's linear, isotropic, homogeneous kind, $\mathbf{D}$ is the
permittivity times the electric field. Lesson 22 showed that the static field
is the negative gradient of the scalar potential $V$. These three statements
are all we need today.
::::

::::{frame} Why a Boundary Value Problem
:::{present}
<img src="../../viz/img/L23-bvp.svg"
     alt="Two conductors of irregular shape, the upper one at V equals V0 and the lower one at V equals 0, with positive charge spread unevenly over the upper one's lower face and negative charge over the lower one's upper face. A question mark stands for the potential between them."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We know the **voltage** on each conductor, because a supply sets it.
:::
:::{step} We do not know where the **charge** sits. It spreads over each surface in whatever pattern the geometry demands.
:::
:::{step} We want an equation that takes the voltages on the **boundaries** and returns $V$ everywhere between them.
:class: result
:::
:::{takeaway}
A problem posed by the values on the boundaries of a region is a **boundary value problem**.
:::

Coulomb's law and the potential integral of Lesson 22 both start from known
charges. Connect a $10$ V supply across a capacitor, though, and what we know
is the voltage. Charge flows onto the plates until the potential difference
between them is $10$ V, and it spreads over each plate in whatever pattern the
geometry demands: in the figure it crowds together where the two conductors
come close. To find the field, we need an equation that takes the voltages on
the conductors, the **boundaries** of the region, and returns the potential
everywhere between them. We call a problem posed this way a **boundary value
problem**.
::::

::::{frame} Poisson's Equation
:class: chain

:::{step} We start from Lesson 21's Gauss's law in point form, with $\mathbf{D} = \epsilon\mathbf{E}$ in a simple material.
$$\nabla\cdot\left(\epsilon\mathbf{E}\right) = \rho_v$$
:::
:::{step} In a homogeneous material $\epsilon$ is the same at every point, so it comes out of the divergence.
$$\epsilon\ \nabla\cdot\mathbf{E} = \rho_v$$
:::
:::{step} Lesson 22 gave the static field as the negative gradient of the potential.
$$\epsilon\ \nabla\cdot\left(-\nabla V\right) = \rho_v$$
:::
:::{step} The divergence of a gradient is Lesson 17's **Laplacian**, and we divide by $-\epsilon$.
:class: result
$$\nabla^2 V = -\frac{\rho_v}{\epsilon}$$
:::
:::{takeaway}
**Poisson's equation** is one second-order differential equation for one scalar unknown, with the charge density as its source.
:::

Start from Gauss's law in point form and write $\mathbf{D}$ as
$\epsilon\mathbf{E}$. In a homogeneous material, $\epsilon$ is the same at
every point, so it does not change with position and comes out of the
divergence. Next replace the field with the negative gradient of the
potential. The divergence of a gradient is the **Laplacian** from Lesson 17,
$\nabla\cdot\nabla V = \nabla^2 V$. Dividing by $-\epsilon$ gives **Poisson's
equation**: one second-order differential equation for one scalar unknown,
with the charge density as its source.
::::

::::{frame} Laplace's Equation
:class: compare

:::{step} Where $\rho_v = 0$, Poisson's equation becomes **Laplace's equation**.
<img src="../../viz/img/L23-free.svg"
     alt="Two conductors with charge on their facing surfaces. A label between them reads rho v equals zero.">

$$\nabla^2 V = 0$$
:::
:::{step} For flat conductors we use the rectangular form.
<img src="../../viz/img/L23-rect.svg"
     alt="Two flat plates seen edge on, each at a constant value of z">

$$\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} + \frac{\partial^2 V}{\partial z^2} = 0$$
:::
:::{step} For round conductors we use the cylindrical form.
:class: result
<img src="../../viz/img/L23-cyl.svg"
     alt="A coaxial cross section, with the radial coordinate rho drawn from the axis to the outer conductor">

$$\begin{aligned} \frac{1}{\rho}\frac{\partial}{\partial\rho}\left(\rho\frac{\partial V}{\partial\rho}\right) &+ \frac{1}{\rho^2}\frac{\partial^2 V}{\partial\phi^2} \\ &+ \frac{\partial^2 V}{\partial z^2} = 0 \end{aligned}$$
:::
:::{takeaway}
We choose coordinates that put each boundary where one coordinate is constant.
:::

The space between the conductors of a capacitor or a cable holds no free
charge: the charge sits on the conductor surfaces, which are the boundaries
of the region. There Poisson's equation loses its source term and becomes
**Laplace's equation**, $\nabla^2 V = 0$. The Laplacian takes a different form
in each coordinate system, and Lesson 17 derived them; the rectangular and
cylindrical forms are shown here. We choose the system that matches the shape
of the conductors, so that each boundary sits where one coordinate is
constant: $z$ for flat plates, $\rho$ for a round cable.
::::

::::{frame} Checking a Potential
:class: math-under

:::{present}
<img src="../../viz/img/L23-saddle.svg"
     alt="The potential V equals 10 times the quantity x squared minus y squared, plotted along the x axis, where it is a parabola that opens upward, and along the y axis, where it is the same parabola opening downward"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 22 claimed that $V = 10\left(x^2 - y^2\right)$ V can exist where there is no charge. Laplace's equation is the test.
:::
:::{step} Along $x$ the potential curves upward. Along $y$ it curves downward by the same amount, and it does not depend on $z$.
$$\class{q1}{\frac{\partial^2 V}{\partial x^2} = 20}, \qquad \class{q2}{\frac{\partial^2 V}{\partial y^2} = -20}$$
:::
:::{step} The sum, $20 - 20$, is zero at every point, so $\nabla^2 V = 0$ and the region holds no charge.
:class: result
:::
:::{takeaway}
$V = 10x^2$ alone fails the test. Its Laplacian is $20$, so Poisson's equation requires a charge density $\rho_v = -20\epsilon$.
:::

Lesson 22 claimed that the potential $V = 10(x^2 - y^2)$ V could exist in a
region with no charge. Laplace's equation is the test. The second derivative
with respect to $x$ is $20$: along the $x$ axis the potential is the purple
parabola in the figure, which curves upward. The second derivative with
respect to $y$ is $-20$: along the $y$ axis the potential is the teal
parabola, which curves downward by the same amount. $V$ does not depend on
$z$. The sum is zero at every point, so the divergence of $\mathbf{D}$ is zero
and no charge sits anywhere in the region. A potential such as $V = 10x^2$
fails the test: its Laplacian is $20$, and Poisson's equation says the region
must hold a uniform charge density $\rho_v = -20\epsilon$.
::::

::::{frame} The Solution Is Unique
:class: chain

:::{step} Suppose $V_1$ and $V_2$ both solve Laplace's equation with the same boundary values. We study their difference $W = V_1 - V_2$.
$$\nabla^2 W = 0 \ \text{inside}, \qquad W = 0 \ \text{on the boundary}$$
:::
:::{step} The product rule for a divergence, with $\nabla^2 W = 0$, leaves a square.
$$\nabla\cdot\left(W\nabla W\right) = \vert\nabla W\vert^2 + W\nabla^2 W = \vert\nabla W\vert^2$$
:::
:::{step} We integrate over the region. Lesson 17's divergence theorem moves the integral to the boundary, where $W = 0$.
$$\int_V \vert\nabla W\vert^2\ dv = \oint_S W\ \nabla W\cdot d\mathbf{s} = 0$$
:::
:::{step} A square is never negative, so $\nabla W = 0$ everywhere. Then $W$ is constant, and it is zero on the boundary.
:class: result
$$V_1 = V_2$$
:::
:::{takeaway}
Any potential that satisfies Laplace's equation and the boundary values is the answer, however we found it, even by guessing.
:::

Suppose two different potentials both satisfy Laplace's equation and both
take the given values on the conductors. Their difference $W$ also satisfies
Laplace's equation, because the Laplacian of a difference is the difference of
the Laplacians, and $W$ is zero on every boundary. The second step needs the
product rule for the divergence of a scalar $f$ times a vector $\mathbf{F}$.
We expand the divergence in rectangular coordinates and apply the ordinary
product rule to each term:

$$\begin{aligned} \nabla\cdot\left(f\mathbf{F}\right) &= \frac{\partial\left(f F_x\right)}{\partial x} + \frac{\partial\left(f F_y\right)}{\partial y} + \frac{\partial\left(f F_z\right)}{\partial z} \\ &= \left(\frac{\partial f}{\partial x}F_x + \frac{\partial f}{\partial y}F_y + \frac{\partial f}{\partial z}F_z\right) + f\left(\frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}\right) \\ &= \nabla f\cdot\mathbf{F} + f\ \nabla\cdot\mathbf{F} \end{aligned}$$

Setting $f = W$ and $\mathbf{F} = \nabla W$ gives
$\nabla W\cdot\nabla W + W\ \nabla\cdot\nabla W$, which is
$\vert\nabla W\vert^2 + W\nabla^2 W$, and the last term vanishes because
$\nabla^2 W = 0$. Integrate over the region and apply the divergence theorem
from Lesson 17: the volume integral equals a surface integral over the
boundary, where $W = 0$, so both are zero. An integral of a square that is
never negative can be zero only if $\nabla W = 0$ everywhere, so $W$ is
constant, and since it is zero on the boundary, it is zero everywhere: the
two solutions are the same. The result is useful in practice: **any**
potential that satisfies Laplace's equation and the boundary values is the
answer, no matter how we found it, even by guessing.
::::

::::{frame} The Parallel-Plate Capacitor
:class: math-under

:::{present}
<img src="../../viz/img/L23-plates.svg"
     alt="Two parallel plates seen edge on, the lower at z equals 0 and V equals 0, the upper at z equals d and V equals V0. A question mark stands for the potential between them."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We hold the lower plate, at $z = 0$, at zero and the upper plate, at $z = d$, at $V_0$.
$$\class{q1}{V(0) = 0}, \qquad \class{q1}{V(d) = V_0}$$
:::
:::{step} The plates are much wider than $d$, so every point at one height looks the same. We ignore the **fringing** field at the edges.
:::
:::{step} Then $V$ depends on $z$ alone, and Laplace's equation in rectangular coordinates keeps one term.
:class: result
$$\frac{d^2 V}{dz^2} = 0$$
:::

Two conducting plates sit parallel to each other, the lower one at $z = 0$
held at $V = 0$ and the upper one at $z = d$ held at $V = V_0$. The figure
marks these two boundary values in purple. When the plates are much wider
than their separation, the field near the middle does not know where the
edges are, and the potential cannot change in the $x$ or $y$ direction: every
point at the same height looks the same. We ignore the **fringing** field
near the edges. Then the potential depends on $z$ alone, and Laplace's
equation in rectangular coordinates keeps one term.
::::

::::{frame} Solving Between the Plates
:class: chain

:::{step} A function whose second derivative is zero has a constant first derivative.
$$\frac{dV}{dz} = A$$
:::
:::{step} We integrate once more, which adds a second constant. The potential is a straight line.
$$V = Az + B$$
:::
:::{step} We find $B$ from the boundary value on the lower plate.
$$V(0) = B = 0$$
:::
:::{step} We find $A$ from the boundary value on the upper plate.
$$V(d) = Ad = V_0 \quad\Longrightarrow\quad A = \frac{V_0}{d}$$
:::
:::{step} The potential climbs linearly from one plate to the other.
:class: result
$$V(z) = V_0\ \frac{z}{d}$$
:::

A function whose second derivative is zero has a constant first derivative,
$dV/dz = A$, and integrating once more adds a second constant: $V$ is a
straight line. The two boundary values fix the two constants. At the lower
plate, $V(0) = B = 0$, and at the upper plate, $V(d) = Ad = V_0$. The
potential climbs linearly from one plate to the other.
::::

::::{frame} The Field Between the Plates
:class: math-under

:::{present}
<img src="../../viz/img/L23-parallel-plate.svg"
     alt="Two parallel plates, the lower at z equals 0 and V equals 0, the upper at z equals d and V equals V0, with evenly spaced equipotentials and the field pointing down between them, beside a plot of V rising linearly from 0 at z equals 0 to V0 at z equals d"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The potential climbs along a straight line, so the equipotentials are evenly spaced planes.
$$\class{q1}{V(z)} = V_0\ \frac{z}{d}$$
:::
:::{step} The field is the negative gradient, and only the $z$ derivative is nonzero.
$$\class{q2}{\mathbf{E}} = -\hat{\mathbf{z}}\ \frac{dV}{dz} = -\hat{\mathbf{z}}\ \frac{V_0}{d}$$
:::
:::{step} The field is uniform. It points from the plate at high potential to the plate at low potential.
:class: result
:::
:::{takeaway}
A $10$ V supply across plates $1$ mm apart produces $10$ kV/m. By uniqueness, this is the only answer.
:::

The figure shows the solution. The potential, in purple, climbs linearly from
the lower plate to the upper one, so the equipotentials are planes spaced
evenly between the plates. The field, in teal, is the negative gradient of
the potential. Only the $z$ derivative is nonzero, so the field is uniform,
pointing from the high plate to the low one, with magnitude $V_0/d$. A $10$ V
supply across plates $1$ mm apart produces $10$ kV/m. By uniqueness, this is
the only answer.
::::

::::{frame} The Coaxial Line
:class: big-figure

:::{present}
<img src="../../viz/img/L23-coax-setup.svg"
     alt="A coaxial cross section. The inner conductor, of radius a, is at V0. The outer conductor, of inner radius b, is at V equals 0. A point between them sits a distance rho from the axis."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We hold the inner conductor, of radius $a$, at $V_0$ and the outer conductor, of radius $b$, at zero.
:::
:::{step} The line is long and round, so $V$ cannot depend on $\phi$ or $z$. Only $\class{q1}{\rho}$ remains.
:::
:::{step} Laplace's equation in cylindrical coordinates keeps its first term.
:class: result
$$\frac{1}{\rho}\frac{d}{d\rho}\left(\rho\frac{dV}{d\rho}\right) = 0$$
:::

Now hold the inner conductor of a coaxial line at $V_0$ and the outer
conductor at zero. The line is long and round, so the potential between the
conductors cannot depend on the angle $\phi$ or on the position $z$ along the
line: only the distance $\rho$ from the axis, purple in the figure, remains in
Laplace's equation.
::::

::::{frame} Solving Between the Conductors
:class: chain

:::{step} We multiply by $\rho$. A derivative equal to zero means the quantity inside it is a constant.
$$\rho\frac{dV}{d\rho} = A$$
:::
:::{step} We divide by $\rho$ and integrate, which gives a logarithm and a second constant.
$$V = A\ln\rho + B$$
:::
:::{step} We find $B$ from the boundary value on the outer conductor, and the two logarithms combine.
$$V(b) = 0:\quad B = -A\ln b \quad\Longrightarrow\quad V = -A\ln\frac{b}{\rho}$$
:::
:::{step} We find $A$ from the boundary value on the inner conductor.
$$V(a) = V_0:\quad A = -\frac{V_0}{\ln(b/a)}$$
:::
:::{step} The potential falls from $V_0$ at $\rho = a$ to zero at $\rho = b$ along a logarithm.
:class: result
$$V(\rho) = V_0\ \frac{\ln(b/\rho)}{\ln(b/a)}$$
:::

Multiplying Laplace's equation by $\rho$ leaves a derivative equal to zero, so
the quantity inside it is a constant $A$. Dividing by $\rho$ gives
$dV/d\rho = A/\rho$, and integrating gives a logarithm plus a second constant
$B$. This is the same logarithm Lesson 22 found around an infinite line of
charge.

The outer boundary value fixes $B$: substituting it back and combining the
logarithms leaves $V = A\ln\rho - A\ln b = -A\ln(b/\rho)$. The inner boundary
value then fixes $A$. The result starts at $V_0$ on the inner conductor,
where $\rho = a$, and falls to zero at the outer one, where $\ln(b/b) = 0$.
It falls along a logarithm, not a straight line: most of the potential drop
happens close to the inner conductor. Check the result in Laplace's equation:
$\rho\ dV/d\rho = -V_0/\ln(b/a)$ is a constant, so its derivative is zero.
::::

::::{frame} The Field in the Coax
:class: math-under

:::{present}
<img src="../../viz/img/L23-coax.svg"
     alt="A coax cross section with dashed equipotential circles around the inner conductor, closer together near it, and field arrows pointing radially outward from the inner conductor to the outer one"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The negative gradient keeps only its $\rho$ term, and the derivative of $\ln(b/\rho)$ is $-1/\rho$.
$$\class{q2}{\mathbf{E}} = -\hat{\boldsymbol{\rho}}\ \frac{d\class{q1}{V}}{d\rho} = \hat{\boldsymbol{\rho}}\ \frac{V_0}{\rho\ln(b/a)}$$
:::
:::{step} The field points radially outward, from the inner conductor to ground, and crosses the circular equipotentials squarely.
:::
:::{step} The field falls as $1/\rho$, so it is strongest at the inner conductor, where the equipotentials crowd together.
:class: result
:::
:::{takeaway}
Dielectric breakdown starts at the surface of the inner conductor when we drive a cable too hard.
:::

The negative gradient in cylindrical coordinates keeps only its $\rho$ term.
The derivative of $\ln(b/\rho) = \ln b - \ln\rho$ is $-1/\rho$, which gives
the field, drawn in teal. It points radially outward, from the inner
conductor at high potential to the outer one at ground, and the
equipotentials, in purple, are circles around the axis. The figure draws them
a quarter of $V_0$ apart, and they crowd together near the inner conductor.
The field's magnitude falls as $1/\rho$, so the strongest field in the cable sits right at the surface of
the inner conductor, which is where dielectric breakdown starts when we drive
a cable too hard. Lesson 20 found the same $1/\rho$ field from Gauss's law,
written in terms of the charge per unit length $\rho_\ell$ on the inner
conductor instead of the voltage.
::::

::::{frame} Charge per Volt
:class: chain

:::{step} Laplace's equation gave the field in terms of the voltage $V_0$.
$$\vert\mathbf{E}\vert = \frac{V_0}{\rho\ln(b/a)}$$
:::
:::{step} Lesson 20's Gauss's law gave it in terms of the charge per unit length $\rho_\ell$ on the inner conductor.
$$\vert\mathbf{E}\vert = \frac{\rho_\ell}{2\pi\epsilon\rho}$$
:::
:::{step} Both describe the same field, so we set them equal.
$$\frac{V_0}{\rho\ln(b/a)} = \frac{\rho_\ell}{2\pi\epsilon\rho}$$
:::
:::{step} The factor $1/\rho$ cancels from both sides, and we solve for the charge per volt.
:class: result
$$\frac{\rho_\ell}{V_0} = \frac{2\pi\epsilon}{\ln(b/a)}$$
:::
:::{takeaway}
The charge per meter, per volt, depends only on the permittivity and the ratio $b/a$. Lesson 25 names it the capacitance per unit length $C'$.
:::

Laplace's equation gave the field in terms of the voltage $V_0$, and Gauss's
law gave it in terms of the charge $\rho_\ell$ on each meter of the inner
conductor. Both describe the same field, so they must be equal, and the
factor of $1/\rho$ cancels from both sides. The result says how much charge
the inner conductor holds for each volt across the line. It depends only on
the permittivity of the dielectric and the ratio $b/a$, not on the voltage.
Lesson 25 gives this ratio its name: it is the capacitance per unit length
$C'$ that Lesson 6 quoted without derivation.
::::

::::{frame} Worked Example: RG-58 at 10 V
:::{present}
<img src="../../viz/img/L23-rg58.svg"
     alt="Two plots against rho across RG-58, from a equals 0.405 millimeters to b equals 1.475 millimeters. The potential falls from 10 volts to zero and is 3.49 volts at 0.94 millimeters. The field magnitude falls from 19.1 kilovolts per meter to 5.24 kilovolts per meter."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} RG-58 has $a = 0.405$ mm, $b = 1.475$ mm, and $\epsilon_r = 2.25$, so $\ln(b/a) = 1.293$. We put $10$ V on the inner conductor.
:::
:::{step} The field is largest at the inner conductor, and smaller at the shield by the ratio $a/b$.
$$\class{q2}{\vert\mathbf{E}(a)\vert} = \frac{10}{0.405\times10^{-3}\times1.293} = 19.1\ \text{kV/m}$$
:::
:::{step} Halfway across the dielectric, at $\rho = 0.94$ mm, the potential is already below half.
$$\class{q1}{V} = 10\times\frac{\ln(1.475/0.94)}{1.293} = 3.49\ \text{V}$$
:::
:::{step} The charge per volt gives the charge on each meter of the inner conductor.
:class: result
$$\rho_\ell = \frac{2\pi\times2.25\times8.854\times10^{-12}}{1.293}\times10 = 0.968\ \text{nC/m}$$
:::

:::{admonition} Worked example — the fields inside RG-58
:class: tip
Put $10$ V on the inner conductor of RG-58 with the shield grounded. The
figure plots the potential, in purple, and the field magnitude, in teal,
across the dielectric. The field at the surface of the inner conductor is

$$\vert\mathbf{E}(a)\vert = \frac{10}{0.405\times10^{-3}\times1.293} = 19.1\ \text{kV/m}$$

and at the shield, $\rho = b$, it is smaller by the ratio $a/b$:
$19.1 \times 0.405/1.475 = 5.24$ kV/m. Halfway across the dielectric, at
$\rho = 0.94$ mm, the potential is

$$V = 10\times\frac{\ln(1.475/0.94)}{1.293} = 10\times\frac{0.451}{1.293} = 3.49\ \text{V}$$

so two thirds of the voltage drop happens in the inner half of the gap. The
charge on each meter of the inner conductor is

$$\rho_\ell = \frac{2\pi\times2.25\times8.854\times10^{-12}}{1.293}\times10 = 0.968\ \text{nC/m}$$

which is $96.8$ pF/m times $10$ V: the RG-58 $C'$ from Lesson 6.
:::
::::

::::{frame} Example Problem: Plates at an Angle
:::{present}
Two large flat plates in air lie in the half planes $\phi = 0$ and $\phi = 30^\circ$, insulated along the $z$ axis. The first is at $0\ \text{V}$; the second is at $60\ \text{V}$.

Find $V$ between the plates, and $\mathbf{E}$ at $\rho = 5\ \text{cm}$.

<img src="../../viz/img/L23-wedge.svg"
     alt="Two plates seen along the z axis. One lies along phi equals zero and is at 0 volts. The other lies along phi equals 30 degrees and is at 60 volts. They do not touch at the axis."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
The plates are surfaces of constant $\phi$, so we use cylindrical coordinates.
The plates are large, so nothing changes along $z$, and the boundary values
are the same at every distance $\rho$ along each plate, so we try a potential
that depends on $\phi$ alone. If such a potential satisfies Laplace's equation
and both boundary values, the uniqueness theorem makes it the solution.

With $V = V(\phi)$, only the middle term of the cylindrical Laplacian remains:

$$\begin{aligned} \frac{1}{\rho^2}\frac{d^2 V}{d\phi^2} &= 0 \\ \frac{d^2 V}{d\phi^2} &= 0 \\ V &= A\phi + B \end{aligned}$$

We apply the boundary values with the angle in radians,
$\phi_0 = 30^\circ = \pi/6 = 0.5236\ \text{rad}$:

$$\begin{aligned} V(0) = 0:\quad B &= 0 \\ V(\phi_0) = V_0:\quad A &= \frac{V_0}{\phi_0} = \frac{60}{0.5236} = 114.6\ \text{V/rad} \\ V(\phi) &= V_0\ \frac{\phi}{\phi_0} = 114.6\ \phi\ \ \text{V}, \quad 0 \le \phi \le \phi_0 \end{aligned}$$

The potential rises linearly with angle: at $\phi = 10^\circ$, a third of the
way across, it is $20\ \text{V}$. The field is the negative gradient, and
Lesson 17's cylindrical gradient puts a factor $1/\rho$ on the $\phi$
derivative. At $\rho = 5\ \text{cm}$,

$$\begin{aligned} \mathbf{E} &= -\hat{\boldsymbol{\phi}}\ \frac{1}{\rho}\frac{dV}{d\phi} \\ &= -\hat{\boldsymbol{\phi}}\ \frac{V_0}{\phi_0\ \rho} \\ &= -\hat{\boldsymbol{\phi}}\ \frac{114.6}{0.05} = -2.29\ \hat{\boldsymbol{\phi}}\ \text{kV/m} \end{aligned}$$

The field points along $-\hat{\boldsymbol{\phi}}$, from the plate at 60 V
toward the plate at 0 V. Its magnitude is the same at every angle between the
plates, but it depends on $\rho$. The 60 V appears across an arc of length
$\rho\phi_0 = 2.62\ \text{cm}$, and

$$\frac{60\ \text{V}}{0.0262\ \text{m}} = 2.29\ \text{kV/m}$$

which is the parallel-plate result $V_0/d$ with the arc length as the gap.
Closer to the $z$ axis the arc is shorter, so the field is stronger.
:::
::::

::::{frame} Laplace Means Average
:class: math-under

:::{present}
<img src="../../viz/img/L23-grid.svg"
     alt="A square grid of spacing h. Lines join one grid point, with potential V of x and y, to its four nearest neighbors, whose potentials are V E to the east, V W to the west, V N to the north, and V S to the south."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} On a grid of spacing $h$, the second derivative in $x$ is a difference of two difference quotients, as in Lesson 3.
$$\frac{\partial^2 V}{\partial x^2} \approx \frac{V(x + h) - 2V(x) + V(x - h)}{h^2}$$
:::
:::{step} We do the same in $y$, add the two, and set the sum to zero.
:::
:::{step} Solving for $V(x, y)$ leaves the average of its four neighbors: east, west, north, and south.
:class: result
$$V(x, y) \approx \tfrac{1}{4}\left[\class{q1}{V_E + V_W + V_N + V_S}\right]$$
:::
:::{takeaway}
A charge-free region has no peak and no valley in its potential. The largest and smallest values sit on the boundaries.
:::

Laplace's equation has a simple meaning that also gives a way to solve it on a
computer. The first derivative halfway between grid points is a difference
quotient, as in Lesson 3: $\left[V(x + h) - V(x)\right]/h$ on one side and
$\left[V(x) - V(x - h)\right]/h$ on the other. The second derivative is the
difference of those two, divided by $h$ again, which gives the first step. In
the figure, $V(x + h)$ is the potential $V_E$ at the neighbor to the east and
$V(x - h)$ is $V_W$, to the west. Do the same in $y$, with the neighbors
$V_N$ and $V_S$, add, and set the sum to zero:

$$\frac{V_E - 2V + V_W}{h^2} + \frac{V_N - 2V + V_S}{h^2} = 0$$

We take a structure that is long in $z$, so $V$ does not depend on $z$ and the
Laplacian has only these two terms; with a $z$ dependence the average would
run over six neighbors. Solving for $V(x, y)$ says the potential at each point
is the **average** of its four neighbors, purple in the figure: east, west,
north, and south. So a charge-free region can have no peak and no valley in
its potential; the largest and smallest values sit on the boundaries.
::::

::::{frame} Solving by Averaging
:class: figure-first

:::{present}
<img src="../../viz/img/L23-relaxation.svg"
     alt="A square trough with three walls at zero and the lid at V0, shown three times: as a grid of points with zero inside, after 100 sweeps with the equipotentials still crowded under the lid, and converged, with the equipotentials filling the trough and the 0.25 contour passing through the center"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We set the boundary values on a grid: the lid at $\class{q1}{V_0}$, the three walls at zero, and a guess of zero inside.
:::
:::{step} A short Python loop replaces every interior point with the average of its four neighbors, sweep after sweep.
:::
:::{step} When nothing changes, the grid holds the solution. Its center sits at $V_0/4$, as symmetry requires.
:class: result
:::
:::{takeaway}
The method needs no formula, and uniqueness guarantees its answer. Commercial field solvers work on the same principle, with finer grids and smarter sweeps.
:::

The figure solves a problem with no simple formula: a long square trough with
three walls grounded and an insulated lid, in purple, held at $V_0$. A short
Python loop sets every interior grid point to the average of its neighbors
and sweeps the grid again and again until nothing changes:

```python
import numpy as np

V = np.zeros((41, 41))        # 41 by 41 grid points, all at zero
V[-1, 1:-1] = 1.0             # the lid, at V0 = 1; the three walls stay at 0
for sweep in range(6000):
    V[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
```

The middle panel shows the potential after 100 sweeps, when the lid's
voltage has only begun to spread into the trough, and the right panel shows
it once the sweeps no longer change it. The contours are equipotentials, a
tenth of $V_0$ apart, with one more through the center at $0.25\ V_0$. The result needs no formula, and uniqueness
guarantees it is the answer. One check is easy. Laplace's equation is linear:
the Laplacian of a sum is the sum of the Laplacians, so the sum of two
solutions is a solution, and its boundary values are the sums of theirs. Put
$V_0$ on all four sides instead of one, and the potential is $V_0$ everywhere
inside. That case is the sum of four copies of this one, rotated, so each copy
contributes $V_0/4$ at the center, and the computed contours pass through
$0.25$ there. Commercial field solvers work on the same principle, with finer
grids and smarter sweeps.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Poisson's equation | Gauss's law with $\mathbf{E} = -\nabla V$ | $\nabla^2 V = -\rho_v/\epsilon$ |
| Laplace's equation | Charge-free region | $\nabla^2 V = 0$ |
| Uniqueness | One solution fits the boundary values | Any method that fits is right |
| Parallel plates | Linear potential, uniform field | $V = V_0 z/d$, $\vert\mathbf{E}\vert = V_0/d$ |
| Coaxial line | Logarithmic potential | $V = V_0\ln(b/\rho)/\ln(b/a)$ |
| Coax field | Strongest at the inner conductor | $\mathbf{E} = \hat{\boldsymbol{\rho}}\ V_0/(\rho\ln(b/a))$ |
| Charge per volt | Coax, from Gauss and Laplace | $\rho_\ell/V_0 = 2\pi\epsilon/\ln(b/a)$ |
| Averaging | Discrete Laplace | $V$ is the mean of its neighbors |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L23_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L23_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 24**: what the field does at the surface of a conductor and at a boundary between two dielectrics.
- **Lesson 25**: charge per volt is capacitance.
:::

Today every boundary was a conductor held at a known voltage. Lesson 24 asks
what happens to the field right at a boundary: at the surface of a conductor,
where the charge we could not locate today actually sits, and at the boundary
between two different dielectrics. Lesson 25 puts today's solutions to work.
The charge per volt we found for the coax is its capacitance per unit length,
and the same steps give the capacitance of the parallel-plate capacitor.

Before Lesson 24, read sections 5.18 through 5.22 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
