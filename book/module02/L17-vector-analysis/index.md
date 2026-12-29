---
frame_view: true
---

# L17 - Vector and Coordinate System Review

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Vector and Coordinate System Review</h1>

<div class="title-rule"></div>

Today we sharpen the vector calculus that every lesson in Module 2 uses.

Module 2: Electrostatics · Lesson 17

<div class="title-hero"><img src="../../viz/img/L17-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '4'">
  <li>I can recognize and apply common vector calculus operations, such as: gradient, divergence, curl, and Laplacian in the three major coordinate systems.</li>
  <li>I can calculate surface and volume integrals in rectangular, cylindrical, and spherical coordinate systems.</li>
  <li>I can differentiate between Stokes' Theorem and the Divergence Theorem and apply them to various problems to simplify integrals.</li>
</ol>

:::{depth}
Module 1 described a transmission line with two scalars, a voltage and a
current, that varied along one coordinate, $z$. Module 2 turns to the fields
themselves. An electric field has a magnitude and a direction at every point in
space, so we need the tools of vector calculus to describe it, to add up its
sources, and to read its behavior. This lesson reviews those tools and derives
each one from a small piece of space, the same way Lesson 3 derived the
telegrapher's equations from a short section of line. Graded Review 1 is due
today.

A **vector field** assigns a vector to every point in a region: the electric
field $\mathbf{E}$, the magnetic field $\mathbf{H}$, the current density
$\mathbf{J}$. A **scalar field** assigns a number to every point: the
electric potential $V$, or the charge density $\rho_v$. Every tool in this
lesson has a job later in the module. Coulomb's law in Lessons 18 and 19 adds
up the field of a charge spread along a line, over a surface, or through a
volume, so we need the length, area, and volume elements of each coordinate
system. Gauss's law in Lessons 20 and 21 counts the field leaving a closed
surface, which is the divergence. The potential in Lessons 22 and 23 gives the
field through the gradient and obeys an equation built on the Laplacian. The
curl and Stokes' theorem wait for Ampère's law in Module 3, but we derive them
today alongside their partners.
:::
::::

::::{frame} Three Coordinate Systems Locate One Point
:class: compare

:::{step} **Cartesian** coordinates $(x, y, z)$ suit flat sheets and boxes.
<img src="../../viz/img/L17-coord-cart.svg"
     alt="A point P reached from the origin by a distance x along the x axis, a distance y parallel to the y axis, and a height z">
:::
:::{step} **Cylindrical** coordinates $(\rho, \phi, z)$ suit a line charge or a coaxial cable.
<img src="../../viz/img/L17-coord-cyl.svg"
     alt="The same point P located by its distance rho from the z axis, the angle phi of that distance from the x axis, and its height z">

$$x = \class{q1}{\rho}\cos\class{q2}{\phi}, \qquad y = \class{q1}{\rho}\sin\class{q2}{\phi}$$
:::
:::{step} **Spherical** coordinates $(r, \theta, \phi)$ suit a point charge or a charged sphere.
<img src="../../viz/img/L17-coord-sph.svg"
     alt="The same point P located by its distance r from the origin, the angle theta of r from the z axis, and the angle phi; the distance rho from the z axis and the height z are the legs of a right triangle whose hypotenuse is r">

$$\class{q1}{\rho} = r\sin\theta, \qquad z = r\cos\theta$$
:::
:::{takeaway}
We choose the system that matches the symmetry of the problem. The angle $\theta$ runs from $0$ to $\pi$, measured down from the $+z$ axis.
:::

We locate a point three ways, and we choose the one that matches the symmetry
of the problem. **Cartesian** coordinates $(x, y, z)$ suit flat sheets and
boxes. **Cylindrical** coordinates $(\rho, \phi, z)$ suit a line charge or a
coaxial cable: $\rho$ is the distance from the $z$ axis, $\phi$ is the angle
measured from the $x$ axis in the $xy$ plane, and $z$ is the height.
**Spherical** coordinates $(r, \theta, \phi)$ suit a point charge or a charged
sphere: $r$ is the distance from the origin, $\theta$ is the angle down from
the $+z$ axis, running from $0$ to $\pi$, and $\phi$ is the same angle as in
cylindrical coordinates.

The conversions follow from the right triangles in the figures, which draw
$\rho$ in purple and $\phi$ in teal. Both appear in the cylindrical and the
spherical figure, because they are the same distance and the same angle in
both systems. Dropping $P$
onto the $xy$ plane gives a point at distance $\rho$ from the origin, with
legs $x = \rho\cos\phi$ and $y = \rho\sin\phi$. In the vertical plane through
$P$ and the $z$ axis, the segment $r$ makes angle $\theta$ with the axis, so
its vertical leg is $z = r\cos\theta$ and its horizontal leg is
$\rho = r\sin\theta$. Going the other way, $\rho = \sqrt{x^2 + y^2}$,
$\phi = \tan^{-1}(y/x)$ in the correct quadrant, $r = \sqrt{x^2 + y^2 + z^2}$,
and $\theta = \cos^{-1}(z/r)$.
::::

::::{frame} Cylindrical Unit Vectors Turn
:::{present}
<img src="../../viz/img/L17-unit-vectors.svg"
     alt="The unit vectors rho-hat and phi-hat drawn at two points at different angles phi; rho-hat points away from the origin and phi-hat points counterclockwise, so both change direction from one point to the other"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The Cartesian unit vectors point the same way everywhere, but $\hat{\boldsymbol{\rho}}$ and $\hat{\boldsymbol{\phi}}$ turn as $\phi$ changes.
:::
:::{step} $\hat{\boldsymbol{\rho}}$ has length one and makes the angle $\phi$ with the $x$ axis.
$$\class{q1}{\hat{\boldsymbol{\rho}}} = \hat{\mathbf{x}}\cos\phi + \hat{\mathbf{y}}\sin\phi$$
:::
:::{step} $\hat{\boldsymbol{\phi}}$ is $\hat{\boldsymbol{\rho}}$ rotated $90^\circ$ counterclockwise.
$$\class{q2}{\hat{\boldsymbol{\phi}}} = -\hat{\mathbf{x}}\sin\phi + \hat{\mathbf{y}}\cos\phi$$
:::
:::{step} A unit vector that turns cannot come out of an integral, so we convert it to Cartesian form first.
:class: result
$$\int_0^{2\pi} \hat{\boldsymbol{\rho}}\  d\phi = \hat{\mathbf{x}}\int_0^{2\pi}\cos\phi\  d\phi + \hat{\mathbf{y}}\int_0^{2\pi}\sin\phi\  d\phi = 0$$
:::
:::{takeaway}
Around a full circle $\hat{\boldsymbol{\rho}}$ integrates to zero, which is why the sideways field of the ring of charge in Lesson 19 cancels.
:::

The Cartesian unit vectors $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$, and
$\hat{\mathbf{z}}$ point the same way everywhere. The cylindrical ones do not.
At each point, $\hat{\boldsymbol{\rho}}$ points directly away from the $z$
axis and $\hat{\boldsymbol{\phi}}$ points in the direction of increasing
$\phi$, counterclockwise seen from above. The figure draws both at two points,
$\hat{\boldsymbol{\rho}}$ in purple and $\hat{\boldsymbol{\phi}}$ in teal, and
they have turned between them.

To write them in Cartesian form, project each one onto the axes.
$\hat{\boldsymbol{\rho}}$ has length one and makes angle $\phi$ with the $x$
axis, so its $x$ component is $\cos\phi$ and its $y$ component is $\sin\phi$.
$\hat{\boldsymbol{\phi}}$ is $\hat{\boldsymbol{\rho}}$ rotated $90^\circ$
counterclockwise, which takes $(\cos\phi, \sin\phi)$ to $(-\sin\phi, \cos\phi)$.

That dependence on $\phi$ matters every time we integrate. A constant can come
out of an integral, but $\hat{\boldsymbol{\rho}}$ is not constant when $\phi$
varies. The safe method is to convert to Cartesian unit vectors first. For
example, around a full circle,
$\int_0^{2\pi} \hat{\boldsymbol{\rho}}\  d\phi = \hat{\mathbf{x}}\int_0^{2\pi}\cos\phi\  d\phi + \hat{\mathbf{y}}\int_0^{2\pi}\sin\phi\  d\phi = 0$,
which is why the sideways pulls cancel for the ring of charge in Lesson 19.

The spherical unit vectors turn with both angles, and we project them the same
way. $\hat{\mathbf{r}}$ points directly away from the origin, so it is the
position of the point divided by its distance $r$, and the conversions from the
previous frame give its components. $\hat{\boldsymbol{\theta}}$ points in the
direction of increasing $\theta$, down and away from the $+z$ axis; it is
$\hat{\mathbf{r}}$ with $\theta$ advanced by $90^\circ$, which takes
$\sin\theta$ to $\cos\theta$ and $\cos\theta$ to $-\sin\theta$.
$\hat{\boldsymbol{\phi}}$ is the same vector as in cylindrical coordinates.

$$\begin{aligned} \hat{\mathbf{r}} &= \frac{\hat{\mathbf{x}}\ x + \hat{\mathbf{y}}\ y + \hat{\mathbf{z}}\ z}{r} = \hat{\mathbf{x}}\sin\theta\cos\phi + \hat{\mathbf{y}}\sin\theta\sin\phi + \hat{\mathbf{z}}\cos\theta \\ \hat{\boldsymbol{\theta}} &= \hat{\mathbf{x}}\cos\theta\cos\phi + \hat{\mathbf{y}}\cos\theta\sin\phi - \hat{\mathbf{z}}\sin\theta \\ \hat{\boldsymbol{\phi}} &= -\hat{\mathbf{x}}\sin\phi + \hat{\mathbf{y}}\cos\phi \end{aligned}$$

The $z$ component of $\hat{\mathbf{r}}$ is $\cos\theta$, which Lesson 19 needs
for the field of a charged sphere.
::::

::::{frame} The Separation Vector
:class: big-figure

:::{present}
<img src="../../viz/img/L17-position-vectors.svg"
     alt="A source point with position vector r prime and a field point with position vector r, both drawn from the origin, and the vector R from the source point to the field point"
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **field point** is where we want the field. Its position vector is $\mathbf{r}$.
:::
:::{step} The **source point** is where a charge sits. Its position vector is $\class{q2}{\mathbf{r}'}$, and the prime is a label, not a derivative.
:::
:::{step} The **separation vector** points from the source point to the field point.
$$\class{q1}{\mathbf{R}} = \mathbf{r} - \class{q2}{\mathbf{r}'}$$
:::
:::{step} Its length is the distance between the two points, and dividing by that length leaves only the direction.
:class: result
$$\begin{aligned} R &= \sqrt{(x - x')^2 + (y - y')^2 + (z - z')^2} \\ \hat{\mathbf{R}} &= \frac{\mathbf{R}}{R} \end{aligned}$$
:::

A **position vector** runs from the origin to a point. In Cartesian
coordinates the point $(x, y, z)$ has position vector
$\mathbf{r} = \hat{\mathbf{x}}\ x + \hat{\mathbf{y}}\ y + \hat{\mathbf{z}}\ z$.
Every field problem in this course has two points. The **field point** is where
we want the field, and its position vector is $\mathbf{r}$. The **source
point** is where a charge or a current sits, and we mark its position vector
and its coordinates with a prime: $\mathbf{r}'$, at $(x', y', z')$. The prime
is a label, not a derivative.

The **separation vector** $\mathbf{R} = \mathbf{r} - \mathbf{r}'$ points from
the source point to the field point, as the figure shows: going from the
origin along $\mathbf{r}'$ and then along $\mathbf{R}$ arrives at
$\mathbf{r}$. Its length $R$ is the distance between the two points, and
dividing $\mathbf{R}$ by $R$ gives the unit vector $\hat{\mathbf{R}}$, which
keeps only the direction. For a source at $(0, 3, 0)$ m and a field point at
$(4, 0, 0)$ m, $\mathbf{R} = 4\hat{\mathbf{x}} - 3\hat{\mathbf{y}}$ m,
$R = 5$ m, and $\hat{\mathbf{R}} = 0.8\hat{\mathbf{x}} - 0.6\hat{\mathbf{y}}$.

We subtract position vectors in Cartesian components. In cylindrical
coordinates a position vector is
$\mathbf{r} = \hat{\boldsymbol{\rho}}\ \rho + \hat{\mathbf{z}}\ z$, and in
spherical coordinates it is $\mathbf{r} = \hat{\mathbf{r}}\ r$, but the
$\hat{\boldsymbol{\rho}}$ at the source point and the
$\hat{\boldsymbol{\rho}}$ at the field point are different vectors, so we
convert each to Cartesian form before taking the difference. Lesson 18 writes
Coulomb's law in terms of $\mathbf{R}$.
::::

::::{frame} Metric Factors Give Distance
:class: compare

:::{step} In cylindrical coordinates a change $d\phi$ moves the point along an arc of radius $\rho$.
<img src="../../viz/img/L17-step-cyl.svg"
     alt="Seen from above, a point at distance rho from the origin moves a distance d rho outward when rho changes, and a distance rho d phi along a circle when phi changes by d phi">

$${d\mathbf{l}} = \hat{\boldsymbol{\rho}}\  d\rho + \hat{\boldsymbol{\phi}}\  \class{q1}{\rho\  d\phi} + \hat{\mathbf{z}}\  dz$$
:::
:::{step} In spherical coordinates $d\theta$ sweeps an arc of radius $r$, and $d\phi$ sweeps an arc of radius $r\sin\theta$.
<img src="../../viz/img/L17-step-sph.svg"
     alt="A point at distance r from the origin and angle theta from the z axis moves a distance d r outward, a distance r d theta along a vertical circle of radius r, and a distance r sine theta d phi along a horizontal circle whose radius is r sine theta">

$$\begin{aligned} d\mathbf{l} = {} & \hat{\mathbf{r}}\  dr + \hat{\boldsymbol{\theta}}\  \class{q2}{r\  d\theta} \\ & + \hat{\boldsymbol{\phi}}\  \class{q1}{r\sin\theta\  d\phi} \end{aligned}$$
:::
:::{step} The **metric factor** $h$ multiplies a change in a coordinate to give a distance, and every system has the same form.
:class: result
$$d\mathbf{l} = \sum_{i=1}^{3} \hat{\mathbf{u}}_i\  h_i\  du_i$$

$$\begin{aligned} (h_1, h_2, h_3) &= (1,\ 1,\ 1) \\ &= (1,\ \rho,\ 1) \\ &= (1,\ r,\ r\sin\theta) \end{aligned}$$
:::

An angle is not a length, so a change in an angle moves a point by a distance
that depends on where the point is. In cylindrical coordinates, changing
$\rho$ by $d\rho$ moves the point a distance $d\rho$, and changing $z$ by $dz$
moves it $dz$. Changing $\phi$ by $d\phi$ moves it along a circle of radius
$\rho$, and the arc of a circle is its radius times the angle, so the distance
is $\rho\  d\phi$. In spherical coordinates, changing $r$ moves the point
$dr$. Changing $\theta$ moves it along a circle of radius $r$ centered at the
origin, a distance $r\  d\theta$. Changing $\phi$ moves it along a horizontal
circle whose radius is the distance from the $z$ axis, $r\sin\theta$, a
distance $r\sin\theta\  d\phi$.

The factor that turns a change in a coordinate into a distance is the
**metric factor** $h$. With coordinates $(u_1, u_2, u_3)$ and unit vectors
$(\hat{\mathbf{u}}_1, \hat{\mathbf{u}}_2, \hat{\mathbf{u}}_3)$, every system
has the same form,
$d\mathbf{l} = \hat{\mathbf{u}}_1 h_1\  du_1 + \hat{\mathbf{u}}_2 h_2\  du_2 + \hat{\mathbf{u}}_3 h_3\  du_3$.
The table holds the three sets of metric factors, and we write every formula in
the rest of this lesson once in terms of them.

| System | $h_1$ | $h_2$ | $h_3$ |
| :-- | :-- | :-- | :-- |
| Cartesian $(x, y, z)$ | 1 | 1 | 1 |
| Cylindrical $(\rho, \phi, z)$ | 1 | $\rho$ | 1 |
| Spherical $(r, \theta, \phi)$ | 1 | $r$ | $r\sin\theta$ |

The two figures draw these distances. The arc the point travels when $\phi$
changes is purple, and the arc it travels when $\theta$ changes is teal. The
figures of the next frame keep the same two colors.
::::

::::{frame} Volume and Area Elements
:class: compare

:::{step} The volume of each element is the product of its three edges.
<img src="../../viz/img/L17-element-cyl.svg"
     alt="A small cylindrical volume element with edges d rho, rho d phi, and d z">

$$\begin{aligned} dv &= d\rho \cdot \class{q1}{\rho\  d\phi} \cdot dz \\ &= \rho\  d\rho\  d\phi\  dz \end{aligned}$$
:::
:::{step} Two edges of the spherical element carry a metric factor.
<img src="../../viz/img/L17-element-sph.svg"
     alt="A small spherical volume element with edges d r, r d theta, and r sine theta d phi">

$$\begin{aligned} dv &= dr \cdot \class{q2}{r\  d\theta} \cdot \class{q1}{r\sin\theta\  d\phi} \\ &= r^2\sin\theta\  dr\  d\theta\  d\phi \end{aligned}$$
:::
:::{step} A face is a product of two edges, directed along its normal.
:class: result
$$\begin{aligned} &\text{On a cylinder, } \rho = a: \\ &\quad d\mathbf{s} = \hat{\boldsymbol{\rho}}\  a\  d\phi\  dz \\[0.6em] &\text{On a sphere, } r = a: \\ &\quad d\mathbf{s} = \hat{\mathbf{r}}\  a^2\sin\theta\  d\theta\  d\phi \end{aligned}$$
:::
:::{takeaway}
In every system $dv = h_1 h_2 h_3\  du_1\  du_2\  du_3$. Leaving out a metric factor gives the wrong units.
:::

Each small element in the figures is nearly a box, and its edges are the three
distances from the previous frame. Its volume is the product of the three edges,
$dv = (h_1\  du_1)(h_2\  du_2)(h_3\  du_3)$. In cylindrical coordinates that is
$d\rho \cdot \rho\  d\phi \cdot dz = \rho\  d\rho\  d\phi\  dz$; in spherical
coordinates it is $dr \cdot r\  d\theta \cdot r\sin\theta\  d\phi = r^2\sin\theta\  dr\  d\theta\  d\phi$.

A face of the element is a product of two edges, and its direction is the
unit vector normal to it. On a cylinder of radius $\rho = a$, the surface
element is $d\mathbf{s} = \hat{\boldsymbol{\rho}}\  a\  d\phi\  dz$. On a flat
end cap of a cylinder, $d\mathbf{s} = \hat{\mathbf{z}}\  \rho\  d\rho\  d\phi$.
On a sphere of radius $r = a$, $d\mathbf{s} = \hat{\mathbf{r}}\  a^2\sin\theta\  d\theta\  d\phi$.
Forgetting the $\rho$ or the $r^2\sin\theta$ is the most common mistake in this
module; it gives an area or a volume with the wrong units.
::::

::::{frame} Worked Example: Area and Volume
:class: chain

:::{step} On a sphere of radius $a$ the area element is $a^2\sin\theta\  d\theta\  d\phi$, and the sphere covers every $\theta$ and $\phi$.
$$S = \int_0^{2\pi}\!\!\int_0^{\pi} a^2\sin\theta\  d\theta\  d\phi$$
:::
:::{step} The integrand separates, so the double integral is a product of two single integrals.
$$S = a^2 \left[-\cos\theta\right]_0^{\pi} \left[\phi\right]_0^{2\pi} = a^2 \cdot 2 \cdot 2\pi = 4\pi a^2$$
:::
:::{step} For a cylinder of radius $a$ and height $h$ we integrate the volume element $\rho\  d\rho\  d\phi\  dz$.
$$V = \int_0^{h}\!\!\int_0^{2\pi}\!\!\int_0^{a} \rho\  d\rho\  d\phi\  dz$$
:::
:::{step} This integral separates into three.
:class: result
$$V = \frac{a^2}{2} \cdot 2\pi \cdot h = \pi a^2 h$$
:::
:::{takeaway}
Both answers are formulas we already know, which checks the elements. Without the $\sin\theta$ the area would come out as $2\pi^2 a^2$.
:::

:::{admonition} Worked example — a sphere and a cylinder
:class: tip
**The area of a sphere of radius $a$.** On the sphere $r = a$, the area element
is $a^2\sin\theta\  d\theta\  d\phi$. The sphere runs over
$0 \le \theta \le \pi$ and $0 \le \phi \le 2\pi$. The integrand separates into a
function of $\theta$ times a function of $\phi$, so the double integral is a
product of two single integrals: $\int_0^{\pi}\sin\theta\  d\theta = [-\cos\theta]_0^{\pi} = 1 - (-1) = 2$,
and $\int_0^{2\pi} d\phi = 2\pi$. The area is $a^2 \cdot 2 \cdot 2\pi = 4\pi a^2$.

**The volume of a cylinder of radius $a$ and height $h$.** The volume element
is $\rho\  d\rho\  d\phi\  dz$, over $0 \le \rho \le a$, $0 \le \phi \le 2\pi$,
and $0 \le z \le h$. Again the integral separates:
$\int_0^{a}\rho\  d\rho = a^2/2$, $\int_0^{2\pi} d\phi = 2\pi$, and
$\int_0^{h} dz = h$. The volume is $\pi a^2 h$.

Both answers are formulas you already know, which is the check that the
elements are right. Leaving out the $\sin\theta$ would give $2\pi^2 a^2$, and
leaving out the $\rho$ would give $2\pi a h$, which is not even a volume.
:::
::::

::::{frame} Gradient Means Change
:class: chain

:::{step} By the chain rule, the change in a scalar field $f$ is the sum of the change from each coordinate.
$$df = \frac{\partial f}{\partial u_1}du_1 + \frac{\partial f}{\partial u_2}du_2 + \frac{\partial f}{\partial u_3}du_3$$
:::
:::{step} The unit vectors are perpendicular to one another, so dotting $\hat{\mathbf{u}}_i$ into the step $d\mathbf{l}$ keeps only its own term.
$$\hat{\mathbf{u}}_i \cdot d\mathbf{l} = h_i\  du_i \quad\Longrightarrow\quad du_i = \frac{\hat{\mathbf{u}}_i \cdot d\mathbf{l}}{h_i}$$
:::
:::{step} We substitute each $du_i$ and factor out the step.
$$df = \left(\sum_i \hat{\mathbf{u}}_i \frac{1}{h_i}\frac{\partial f}{\partial u_i}\right) \cdot d\mathbf{l}$$
:::
:::{step} The vector in parentheses is the **gradient**, so $df = \nabla f \cdot d\mathbf{l}$.
:class: result
$$\nabla f = \hat{\mathbf{u}}_1\frac{1}{h_1}\frac{\partial f}{\partial u_1} + \hat{\mathbf{u}}_2\frac{1}{h_2}\frac{\partial f}{\partial u_2} + \hat{\mathbf{u}}_3\frac{1}{h_3}\frac{\partial f}{\partial u_3}$$
:::

The **gradient** answers a practical question: if we take a small step
$d\mathbf{l}$ from a point, how much does a scalar field $f$ change? The chain
rule gives the change as the sum of the change from each coordinate,
$df = \sum_i (\partial f/\partial u_i)\  du_i$. To write that in terms of the
step, notice that the three unit vectors of each system are perpendicular to
one another, so dotting $\hat{\mathbf{u}}_i$ into $d\mathbf{l}$ keeps only its
own term: $\hat{\mathbf{u}}_i \cdot d\mathbf{l} = h_i\  du_i$, so
$du_i = (\hat{\mathbf{u}}_i \cdot d\mathbf{l})/h_i$. Substituting,

$$df = \left(\sum_i \hat{\mathbf{u}}_i \frac{1}{h_i}\frac{\partial f}{\partial u_i}\right) \cdot d\mathbf{l}.$$

The vector in parentheses is the gradient, $\nabla f$, and the change in $f$
along any step is $df = \nabla f \cdot d\mathbf{l}$. With the metric factors
from the table:

$$\begin{aligned} \nabla f &= \hat{\mathbf{x}}\frac{\partial f}{\partial x} + \hat{\mathbf{y}}\frac{\partial f}{\partial y} + \hat{\mathbf{z}}\frac{\partial f}{\partial z} \\ \nabla f &= \hat{\boldsymbol{\rho}}\frac{\partial f}{\partial \rho} + \hat{\boldsymbol{\phi}}\frac{1}{\rho}\frac{\partial f}{\partial \phi} + \hat{\mathbf{z}}\frac{\partial f}{\partial z} \\ \nabla f &= \hat{\mathbf{r}}\frac{\partial f}{\partial r} + \hat{\boldsymbol{\theta}}\frac{1}{r}\frac{\partial f}{\partial \theta} + \hat{\boldsymbol{\phi}}\frac{1}{r\sin\theta}\frac{\partial f}{\partial \phi} \end{aligned}$$

The operator $\nabla$, read "del," is the gradient with $f$ removed. We use it
with a dot for the divergence and with a cross for the curl, but those two are
not simply $\nabla$ dotted or crossed into a field outside Cartesian
coordinates; each one has its own derivation below.
::::

::::{frame} The Gradient Points Uphill
:::{present}
<img src="../../viz/img/L17-gradient.svg"
     alt="Circular level curves of f equals x squared plus y squared, with gradient arrows pointing straight outward, perpendicular to the curves, and longer farther from the origin. Three points on one level curve each carry the gradient and a step d l of the same length: at the first the step runs along the gradient and d f is largest, at the point (1, 1) the step is at the angle alpha from the gradient, and at the third the step runs along the level curve and d f is zero"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The figure shows $f = x^2 + y^2$. Its level curves are circles, and three steps $\class{q1}{d\mathbf{l}}$ of equal length start on one of them.
$$\class{q2}{\nabla f} = \hat{\mathbf{x}}\  2x + \hat{\mathbf{y}}\  2y$$
:::
:::{step} Each step changes $f$ by the gradient dotted with the step, so $df$ depends on the angle $\alpha$ between them.
$$df = \class{q2}{\nabla f} \cdot \class{q1}{d\mathbf{l}} = \vert\nabla f\vert\ \vert d\mathbf{l}\vert\cos\alpha$$
:::
:::{step} The step along the gradient has $\alpha = 0$ and the largest $df$, so $\nabla f$ points the way $f$ increases fastest.
:::
:::{step} The step along the level curve stays on a **level surface**, where $df = 0$. Then $\cos\alpha = 0$, so the gradient is perpendicular to it.
:class: result
:::

:::{takeaway}
In Lesson 22 the electric field is $\mathbf{E} = -\nabla V$, so it points downhill in potential, across the equipotentials.
:::

All three facts come from $df = \nabla f \cdot d\mathbf{l} = |\nabla f|\ |d\mathbf{l}|\cos\alpha$,
where $\alpha$ is the angle between the step and the gradient. For a step of
fixed length, $df$ is largest when $\alpha = 0$, so the gradient points in the
direction of fastest increase, and the rate of increase in that direction is
$|\nabla f|$. Along a **level surface**, where $f$ is constant, $df = 0$ for
every step, so $\cos\alpha = 0$: the gradient is perpendicular to the level
surface.

The figure shows $f = x^2 + y^2$, whose level curves are circles. Three points
on the curve $f = 2$ each carry the gradient, in teal, and a step
$d\mathbf{l}$, in purple. The three steps have the same length and the three
gradients have the same magnitude, so only the angle $\alpha$ differs. The
step along the gradient gives the largest $df$. The step at the point $(1, 1)$
is at an angle $\alpha$ from the gradient, and its $df$ is smaller by
$\cos\alpha$. The step along the level curve gives $df = 0$. In Cartesian
form, $\nabla f = \hat{\mathbf{x}}\  2x + \hat{\mathbf{y}}\  2y$. At the point
$(1, 1)$ that is $2\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$, with magnitude
$2\sqrt{2} = 2.83$. The same function in cylindrical coordinates is
$f = \rho^2$, and $\nabla f = \hat{\boldsymbol{\rho}}\  2\rho$: at $(1, 1)$,
$\rho = \sqrt{2}$, and the magnitude is again $2\sqrt{2}$, pointing straight
outward. The gradient does not depend on the coordinate system, only its
components do. In Lesson 22 the electric field is the negative gradient of the
potential, $\mathbf{E} = -\nabla V$, so the field points downhill in potential
and crosses every equipotential surface at a right angle.
::::

::::{frame} Divergence Is Outward Flux
:::{present}
<img src="../../viz/img/L17-flux-box.svg"
     alt="A small box with edges delta x, delta y, and delta z; the x component of a field enters the face at x and leaves the face at x plus delta x"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **divergence** is the net outward flux per unit volume as the volume shrinks to a point, so it measures the source there.
$$\nabla \cdot \mathbf{F} \equiv \lim_{\Delta v \to 0}\frac{\oint_S \mathbf{F}\cdot d\mathbf{s}}{\Delta v}$$
:::
:::{step} Flux leaves at $x + \Delta x$ and enters at $x$ through faces of area $\Delta y\ \Delta z$. In the limit the difference becomes a derivative.
$$\left[\class{q1}{F_x(x+\Delta x)} - \class{q2}{F_x(x)}\right]\Delta y\ \Delta z \ \longrightarrow\ \frac{\partial F_x}{\partial x}\ \Delta x\ \Delta y\ \Delta z$$
:::
:::{step} The other two pairs of faces add their own terms, and we divide by $\Delta v = \Delta x\ \Delta y\ \Delta z$.
:class: result
$$\nabla \cdot \mathbf{F} = \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}$$
:::

The **flux** of a field through a surface, $\int_S \mathbf{F}\cdot d\mathbf{s}$,
adds up the component of the field normal to the surface over its area. For a
closed surface, with $d\mathbf{s}$ pointing outward, the flux is the net amount
of field leaving. The **divergence** is that net outward flux per unit volume,
for a volume that shrinks to a point. It measures how much a point acts as a
source of the field.

We compute it for the small box in the figure, which draws the field entering
the face at $x$ in teal and the field leaving the face at $x + \Delta x$ in
purple. The two faces normal to $x$ each
have area $\Delta y\ \Delta z$. On the face at $x + \Delta x$ the outward
normal is $+\hat{\mathbf{x}}$, so the flux out is $F_x(x + \Delta x)\ \Delta y\ \Delta z$.
On the face at $x$ the outward normal is $-\hat{\mathbf{x}}$, so the flux out
is $-F_x(x)\ \Delta y\ \Delta z$. Their sum is the difference
$[F_x(x+\Delta x) - F_x(x)]\ \Delta y\ \Delta z$. Multiplying and dividing by
$\Delta x$ turns the difference into a difference quotient, and as
$\Delta x \to 0$ it becomes $(\partial F_x/\partial x)\ \Delta x\ \Delta y\ \Delta z$,
the same step that produced the telegrapher's equations in Lesson 3. The other
two pairs of faces give $\partial F_y/\partial y$ and $\partial F_z/\partial z$
times the same volume. Dividing the total by the volume
$\Delta v = \Delta x\ \Delta y\ \Delta z$ gives the divergence in Cartesian
coordinates.
::::

::::{frame} Divergence in Curvilinear Coordinates
:class: chain

:::{step} The face normal to $\hat{\mathbf{u}}_1$ has edges $h_2\ \Delta u_2$ and $h_3\ \Delta u_3$, so the flux through it is $F_1$ times their product.
$$F_1\ h_2 h_3\ \Delta u_2\ \Delta u_3$$
:::
:::{step} The area changes with $u_1$, so the metric factors stay inside the derivative of the net flux out of that pair of faces.
$$\frac{\partial (h_2h_3F_1)}{\partial u_1}\ \Delta u_1\ \Delta u_2\ \Delta u_3$$
:::
:::{step} We add the other two pairs of faces and divide by the volume $h_1h_2h_3\ \Delta u_1\ \Delta u_2\ \Delta u_3$.
:class: result
$$\begin{aligned} \nabla \cdot \mathbf{F} = \frac{1}{h_1h_2h_3}\bigg[&\frac{\partial (h_2h_3F_1)}{\partial u_1} + \frac{\partial (h_1h_3F_2)}{\partial u_2} \\ &+ \frac{\partial (h_1h_2F_3)}{\partial u_3}\bigg] \end{aligned}$$
:::
:::{step} The cylindrical metric factors $(1, \rho, 1)$ give the form we use around a line charge.
$$= \frac{1}{\rho}\frac{\partial(\rho F_\rho)}{\partial \rho} + \frac{1}{\rho}\frac{\partial F_\phi}{\partial \phi} + \frac{\partial F_z}{\partial z}$$
:::

In curvilinear coordinates the box from the last frame has curved faces, and
the area of a face changes from one side of the box to the other. The face
normal to $\hat{\mathbf{u}}_1$ has edges $h_2\ \Delta u_2$ and $h_3\ \Delta u_3$,
so its area is $h_2h_3\ \Delta u_2\ \Delta u_3$, and the flux through it is
$F_1 h_2 h_3\ \Delta u_2\ \Delta u_3$. The net flux out of the pair of faces at
$u_1$ and $u_1 + \Delta u_1$ is the change in that whole product, which in the
limit is $\left[\partial(h_2h_3F_1)/\partial u_1\right]\Delta u_1\ \Delta u_2\ \Delta u_3$.
The metric factors stay inside the derivative because they change with $u_1$.
Adding the other two pairs and dividing by the volume
$h_1h_2h_3\ \Delta u_1\ \Delta u_2\ \Delta u_3$ gives the general form above.
With the metric factors from the table:

$$\begin{aligned} \nabla \cdot \mathbf{F} &= \frac{1}{\rho}\frac{\partial(\rho F_\rho)}{\partial \rho} + \frac{1}{\rho}\frac{\partial F_\phi}{\partial \phi} + \frac{\partial F_z}{\partial z} \\ \nabla \cdot \mathbf{F} &= \frac{1}{r^2}\frac{\partial(r^2 F_r)}{\partial r} + \frac{1}{r\sin\theta}\frac{\partial(\sin\theta\  F_\theta)}{\partial \theta} + \frac{1}{r\sin\theta}\frac{\partial F_\phi}{\partial \phi} \end{aligned}$$

As an example, take the field $\mathbf{F} = \hat{\mathbf{r}}\  r$, which points
straight outward and grows with distance. Only the first spherical term
survives: $\nabla \cdot \mathbf{F} = (1/r^2)\ \partial(r^3)/\partial r = 3$.
The field has the same positive divergence everywhere. In Lesson 21 the
divergence of the electric flux density at a point equals the charge density
there, $\nabla \cdot \mathbf{D} = \rho_v$.
::::

::::{frame} The Divergence Theorem: Shared Faces Cancel
:::{present}
<img src="../../viz/img/L17-tiling-div.svg"
     alt="A volume divided into six cells. The flux through the face shared by cells 1 and 2 leaves cell 1 and enters cell 2. Arrows point outward through the faces on the outer surface S"
     style="max-width: 480px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We divide a volume $V$ into small cells. By the definition of divergence, the flux out of each cell is $(\nabla \cdot \mathbf{F})\ \Delta v$.
:::
:::{step} We add the flux out of every cell.
$$\sum_{\text{cells}} \left(\nabla \cdot \mathbf{F}\right)\Delta v = \sum_{\text{cells}} \oint \mathbf{F}\cdot d\mathbf{s}$$
:::
:::{step} The outward normals of cells 1 and 2 are opposite on their shared face, so the two fluxes cancel.
$$\class{q2}{\mathbf{F}\cdot d\mathbf{s}_1 = -\mathbf{F}\cdot d\mathbf{s}_2}$$
:::
:::{step} Only the faces on the outer surface $S$ remain, and as the cells shrink the sum on the left becomes an integral.
:class: result
$$\int_V \nabla \cdot \mathbf{F}\  dv = \class{q1}{\oint_S \mathbf{F}\cdot d\mathbf{s}}$$
:::
:::{takeaway}
Lesson 21 uses the **divergence theorem** to turn Gauss's law into its point form.
:::

The divergence describes one tiny box. The **divergence theorem** adds up the
boxes. Divide a volume $V$ into many small cells. For each cell, the definition
of divergence says the flux out of its surface is $(\nabla \cdot \mathbf{F})\ \Delta v$.
Now add the flux out of every cell. A face shared by two neighboring cells, such
as the teal face between cells 1 and 2 in the figure, appears twice in the sum: the flux leaving cell 1
through it is exactly the flux entering cell 2, so the two terms cancel. Every
interior face cancels this way. Only the faces on the outer surface $S$, in purple, have no
neighbor, so the sum of all the cell fluxes is the flux through $S$. As the
cells shrink, the sum on the left becomes a volume integral.

The theorem trades a surface integral for a volume integral, whichever is
easier. For a check, use $\mathbf{F} = \hat{\mathbf{r}}\  r$ on a sphere of
radius $a$. The volume integral is $\int_V 3\  dv = 3 \cdot \tfrac{4}{3}\pi a^3 = 4\pi a^3$.
On the surface, $\mathbf{F}\cdot d\mathbf{s} = a \cdot a^2\sin\theta\  d\theta\  d\phi$,
and the surface integral is $a^3 \cdot 4\pi$. The two sides agree. Lesson 21
uses exactly this theorem to turn the integral form of Gauss's law into its
point form.
::::

::::{frame} Curl Is Circulation
:class: big-figure

:::{present}
<img src="../../viz/img/L17-curl-loop.svg"
     alt="A small rectangular loop in the xy plane traversed counterclockwise, with the x component of the field along the bottom and top edges and the y component along the right and left edges"
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **curl** is the circulation around a closed path, per unit area, as the loop shrinks. The right-hand rule sets $\hat{\mathbf{n}}$.
$$(\nabla \times \mathbf{F})\cdot\hat{\mathbf{n}} \equiv \lim_{\Delta s \to 0}\frac{\oint_C \mathbf{F}\cdot d\mathbf{l}}{\Delta s}$$
:::
:::{step} We go around the loop counterclockwise and group the two $F_y$ edges and the two $F_x$ edges.
$$\begin{aligned} \oint_C \mathbf{F}\cdot d\mathbf{l} = {} & \class{q1}{\left[F_y(x+\Delta x) - F_y(x)\right]\Delta y} \\ & - \class{q2}{\left[F_x(y+\Delta y) - F_x(y)\right]\Delta x} \end{aligned}$$
:::
:::{step} Each bracket becomes a derivative in the limit, and we divide by $\Delta s = \Delta x\ \Delta y$.
:class: result
$$(\nabla \times \mathbf{F})_z = \class{q1}{\frac{\partial F_y}{\partial x}} - \class{q2}{\frac{\partial F_x}{\partial y}}$$
:::

The **circulation** of a field around a closed path, $\oint_C \mathbf{F}\cdot d\mathbf{l}$,
adds up the component of the field along the path. The **curl** is circulation
per unit area, around a loop that shrinks to a point, and its component along
the loop's normal $\hat{\mathbf{n}}$ measures how much the field swirls around
that axis. The direction follows the right-hand rule: curl the fingers along
the path, and the thumb points along $\hat{\mathbf{n}}$.

The figure takes a small loop in the $xy$ plane, traversed counterclockwise, so
its normal is $+\hat{\mathbf{z}}$. Go around it one edge at a time. Along the
bottom, at height $y$, the path runs in $+x$ and contributes $F_x(y)\ \Delta x$.
Up the right side, at $x + \Delta x$, it contributes $F_y(x+\Delta x)\ \Delta y$.
Along the top, at $y + \Delta y$, the path runs in $-x$ and contributes
$-F_x(y+\Delta y)\ \Delta x$. Down the left side, at $x$, it contributes
$-F_y(x)\ \Delta y$. Grouping the two $F_y$ terms, on the purple edges, and the two $F_x$ terms, on
the teal edges, gives two brackets:

$$\oint_C \mathbf{F}\cdot d\mathbf{l} = \left[F_y(x+\Delta x) - F_y(x)\right]\Delta y - \left[F_x(y+\Delta y) - F_x(y)\right]\Delta x$$
 Each bracket is a difference, and in the limit the first
becomes $(\partial F_y/\partial x)\ \Delta x\ \Delta y$ and the second
$(\partial F_x/\partial y)\ \Delta x\ \Delta y$. Dividing by the area
$\Delta s = \Delta x\ \Delta y$ gives the $z$ component of the curl. Loops in
the other two planes give the other two components.
::::

::::{frame} Divergence Finds Sources, Curl Finds Circulation
:class: figure-first

:::{present}
<img src="../../viz/img/L17-div-curl.svg"
     alt="Left: a loop bounded by curved coordinate lines, with edges of length h1 delta u1 and h2 delta u2. Center: a field pointing radially outward, with divergence and no curl. Right: a field circulating around the origin, with curl and no divergence"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} On a curvilinear loop the edges are $h_1\ \Delta u_1$ and $h_2\ \Delta u_2$ long, so the metric factors go inside the derivatives.
$$\begin{aligned} &(\nabla \times \mathbf{F})_3 = {} \\ &\frac{1}{h_1h_2}\left[\frac{\partial(h_2F_2)}{\partial u_1} - \frac{\partial(h_1F_1)}{\partial u_2}\right] \end{aligned}$$
:::
:::{step} The field $\class{q1}{\hat{\boldsymbol{\rho}}\ \rho}$ spreads outward. It has divergence and no curl.
$$\begin{aligned} \nabla \cdot \mathbf{F} &= \frac{1}{\rho}\frac{\partial(\rho^2)}{\partial\rho} = 2 \\ \nabla \times \mathbf{F} &= 0 \end{aligned}$$
:::
:::{step} The field $\class{q2}{\hat{\boldsymbol{\phi}}\ \rho}$ circulates. It has curl and no divergence.
$$\begin{aligned} \nabla \cdot \mathbf{F} &= 0 \\ \nabla \times \mathbf{F} &= \hat{\mathbf{z}}\ \frac{1}{\rho}\frac{\partial(\rho^2)}{\partial\rho} \\ &= 2\hat{\mathbf{z}} \end{aligned}$$
:::
:::{takeaway}
Cycling the indices $1 \to 2 \to 3 \to 1$ gives the other two components of the curl in any coordinate system.
:::

On a curvilinear loop the edges have lengths $h_1\ \Delta u_1$ and
$h_2\ \Delta u_2$, and both can change across the loop. Repeating the
four-edge sum with those lengths, the contribution of the two edges along
$\hat{\mathbf{u}}_2$ is the change in $h_2F_2\ \Delta u_2$ from one side to
the other, and likewise for $h_1F_1$. Dividing by the area
$h_1h_2\ \Delta u_1\ \Delta u_2$ gives the component along $\hat{\mathbf{u}}_3$,

$$(\nabla \times \mathbf{F})_3 = \frac{1}{h_1h_2}\left[\frac{\partial(h_2F_2)}{\partial u_1} - \frac{\partial(h_1F_1)}{\partial u_2}\right],$$

and the other two components follow by cycling $1 \to 2 \to 3 \to 1$. A
determinant packs all three into one expression:

$$\nabla \times \mathbf{F} = \frac{1}{h_1h_2h_3}\begin{vmatrix} h_1\hat{\mathbf{u}}_1 & h_2\hat{\mathbf{u}}_2 & h_3\hat{\mathbf{u}}_3 \\ \dfrac{\partial}{\partial u_1} & \dfrac{\partial}{\partial u_2} & \dfrac{\partial}{\partial u_3} \\ h_1F_1 & h_2F_2 & h_3F_3 \end{vmatrix}$$

With the metric factors from the table, the curl in cylindrical coordinates is

$$\nabla \times \mathbf{F} = \hat{\boldsymbol{\rho}}\left[\frac{1}{\rho}\frac{\partial F_z}{\partial \phi} - \frac{\partial F_\phi}{\partial z}\right] + \hat{\boldsymbol{\phi}}\left[\frac{\partial F_\rho}{\partial z} - \frac{\partial F_z}{\partial \rho}\right] + \hat{\mathbf{z}}\ \frac{1}{\rho}\left[\frac{\partial(\rho F_\phi)}{\partial \rho} - \frac{\partial F_\rho}{\partial \phi}\right]$$

and in spherical coordinates it is

$$\begin{aligned} \nabla \times \mathbf{F} = {} & \hat{\mathbf{r}}\ \frac{1}{r\sin\theta}\left[\frac{\partial(\sin\theta\  F_\phi)}{\partial \theta} - \frac{\partial F_\theta}{\partial \phi}\right] + \hat{\boldsymbol{\theta}}\ \frac{1}{r}\left[\frac{1}{\sin\theta}\frac{\partial F_r}{\partial \phi} - \frac{\partial(r F_\phi)}{\partial r}\right] \\ & + \hat{\boldsymbol{\phi}}\ \frac{1}{r}\left[\frac{\partial(r F_\theta)}{\partial r} - \frac{\partial F_r}{\partial \theta}\right] \end{aligned}$$

The figure draws such a loop on the left and then contrasts the two
derivatives. The field $\hat{\boldsymbol{\rho}}\ \rho$ in the center, in purple,
spreads outward: its divergence is
$(1/\rho)\ \partial(\rho^2)/\partial\rho = 2$ and its curl is zero. The field
$\hat{\boldsymbol{\phi}}\ \rho$ on the right, in teal, circulates: its divergence is
$(1/\rho)\ \partial(\rho)/\partial\phi = 0$ and its curl is
$\hat{\mathbf{z}}\ (1/\rho)\ \partial(\rho^2)/\partial\rho = 2\hat{\mathbf{z}}$.
Divergence detects sources; curl detects circulation.

:::{admonition} Worked example — divergence and curl of one field
:class: tip
Take $\mathbf{H} = \hat{\mathbf{x}}\left(3y + z^2/2\right) + \hat{\mathbf{y}}\ (2x - z) + \hat{\mathbf{z}}\  3xy$.

**Divergence.** Each component is differentiated by its own coordinate:
$\partial(3y + z^2/2)/\partial x = 0$, $\partial(2x - z)/\partial y = 0$, and
$\partial(3xy)/\partial z = 0$, so $\nabla \cdot \mathbf{H} = 0$.

**Curl.** With all $h = 1$, expanding the determinant gives

$$\begin{aligned} (\nabla\times\mathbf{H})_x &= \frac{\partial H_z}{\partial y} - \frac{\partial H_y}{\partial z} = 3x - (-1) = 3x + 1 \\ (\nabla\times\mathbf{H})_y &= \frac{\partial H_x}{\partial z} - \frac{\partial H_z}{\partial x} = z - 3y \\ (\nabla\times\mathbf{H})_z &= \frac{\partial H_y}{\partial x} - \frac{\partial H_x}{\partial y} = 2 - 3 = -1 \end{aligned}$$

so $\nabla\times\mathbf{H} = \hat{\mathbf{x}}(3x + 1) + \hat{\mathbf{y}}(z - 3y) - \hat{\mathbf{z}}$.
This field has no sources anywhere but circulates everywhere, which is how a
magnetic field behaves in Module 3.
:::
::::

::::{frame} Stokes' Theorem: Shared Edges Cancel
:::{present}
<img src="../../viz/img/L17-tiling-stokes.svg"
     alt="Four small loops tile a square surface S, all traversed counterclockwise. Along each shared edge the two loops run in opposite directions, which leaves only the outer boundary C"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We tile a surface $S$ with small loops, all traveled the same way. The circulation around each is $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\ \Delta s$.
:::
:::{step} We add the circulation around every loop.
$$\sum_{\text{loops}} \left(\nabla \times \mathbf{F}\right)\cdot\hat{\mathbf{n}}\ \Delta s = \sum_{\text{loops}} \oint \mathbf{F}\cdot d\mathbf{l}$$
:::
:::{step} Two neighboring loops travel their shared edge in opposite directions, so its two terms cancel.
$$\class{q2}{\mathbf{F}\cdot d\mathbf{l}_1 = -\mathbf{F}\cdot d\mathbf{l}_2}$$
:::
:::{step} Only the boundary $C$ remains. The right-hand rule ties its direction of travel to the direction of $d\mathbf{s}$.
:class: result
$$\int_S \left(\nabla \times \mathbf{F}\right)\cdot d\mathbf{s} = \class{q1}{\oint_C \mathbf{F}\cdot d\mathbf{l}}$$
:::
:::{takeaway}
The divergence theorem ties a volume to its **closed surface**. **Stokes' theorem** ties an open surface to its **closed path**.
:::

**Stokes' theorem** does for curl what the divergence theorem does for
divergence. Tile a surface $S$ with small loops, all traversed in the same
sense, as in the figure. For each loop, the
definition of curl says its circulation is $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\ \Delta s$.
Now add the circulation of every loop. An edge shared by two neighboring loops
is traversed once in each direction, so its two contributions cancel. Only the
edges on the boundary $C$ of the surface, in purple, have no neighbor, and the sum of all
the circulations is the circulation around $C$. As the loops shrink, the sum on
the left becomes a surface integral.

The two theorems are easy to confuse, so compare them. The **divergence
theorem** relates a volume to the **closed surface** around it, and uses the
divergence. **Stokes' theorem** relates an open surface to the **closed path**
around its edge, and uses the curl. The direction of $d\mathbf{s}$ in Stokes'
theorem is tied to the direction of travel around $C$ by the right-hand rule.
::::

::::{frame} Worked Example: Stokes' Theorem
:class: big-figure

:::{present}
<img src="../../viz/img/L17-stokes-example.svg"
     alt="A quarter disk of radius 2 in the first quadrant, bounded by path 1 along the x axis, path 2 along the arc, and path 3 down the y axis, traversed counterclockwise"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We check Stokes' theorem on a quarter disk of radius 2, traveled counterclockwise.
$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \rho\sin\phi + \hat{\boldsymbol{\phi}}\ \rho^2$$
:::
:::{step} Along path 1, where $\phi = 0$, the field has no $\rho$ component. Path 2 has $E_\phi = 4$, and path 3 has $E_\rho = \rho$ with travel inward.
$$\oint_C \mathbf{E}\cdot d\mathbf{l} = \class{q1}{\int_0^{\pi/2} 4 \cdot 2\  d\phi} + \class{q2}{\int_2^0 \rho\  d\rho} = \class{q1}{4\pi} \class{q2}{{} - 2}$$
:::
:::{step} The surface faces $+\hat{\mathbf{z}}$, so we integrate $(\nabla\times\mathbf{E})_z = 3\rho - \cos\phi$ over the quarter disk, and the two sides agree.
:class: result
$$\int_0^{\pi/2}\!\!\int_0^{2}(3\rho - \cos\phi)\ \rho\  d\rho\  d\phi = 4\pi - 2 = 10.57$$
:::

:::{admonition} Worked example — both sides of Stokes' theorem
:class: tip
Verify Stokes' theorem for $\mathbf{E} = \hat{\boldsymbol{\rho}}\ \rho\sin\phi + \hat{\boldsymbol{\phi}}\ \rho^2$
on the quarter disk of radius 2 in the figure, traversed counterclockwise.

**The line integral, one path at a time.**

- *Path 1*, along $\phi = 0$ from $\rho = 0$ to 2: $d\mathbf{l} = \hat{\boldsymbol{\rho}}\  d\rho$, and $E_\rho = \rho\sin 0 = 0$. The integral is 0.
- *Path 2*, along $\rho = 2$ from $\phi = 0$ to $\pi/2$: $d\mathbf{l} = \hat{\boldsymbol{\phi}}\  2\  d\phi$, and $E_\phi = 4$. The integral is $\int_0^{\pi/2} 8\  d\phi = 4\pi$.
- *Path 3*, along $\phi = \pi/2$ from $\rho = 2$ back to 0: $d\mathbf{l} = \hat{\boldsymbol{\rho}}\  d\rho$, and $E_\rho = \rho$. The integral is $\int_2^0 \rho\  d\rho = -2$.

The circulation is $4\pi - 2 = 10.57$.

**The surface integral.** Counterclockwise travel seen from above gives
$d\mathbf{s} = \hat{\mathbf{z}}\ \rho\  d\rho\  d\phi$, so we need the $z$
component of the curl:

$$(\nabla\times\mathbf{E})_z = \frac{1}{\rho}\left[\frac{\partial(\rho \cdot \rho^2)}{\partial \rho} - \frac{\partial(\rho\sin\phi)}{\partial \phi}\right] = \frac{1}{\rho}\left[3\rho^2 - \rho\cos\phi\right] = 3\rho - \cos\phi$$

$$\int_0^{\pi/2}\!\!\int_0^{2}(3\rho - \cos\phi)\ \rho\  d\rho\  d\phi = \int_0^{\pi/2}\left(8 - 2\cos\phi\right)d\phi = 4\pi - 2$$

The two sides agree. Here the line integral was the easier side; in Ampère's
law in Module 3, the theorem is used in the other direction.
:::
::::

::::{frame} Laplacian: Divergence of the Gradient
:class: chain

:::{step} The **Laplacian** of a scalar field is the divergence of its gradient.
$$\nabla^2 f \equiv \nabla \cdot \nabla f$$
:::
:::{step} The components of the gradient go into the general divergence as $F_i$.
$$F_i = \frac{1}{h_i}\frac{\partial f}{\partial u_i}$$
:::
:::{step} The first term holds $h_2h_3/h_1$, which equals $h_1h_2h_3/h_1^2$, and the other two terms follow the same pattern.
:class: result
$$\nabla^2 f = \frac{1}{h_1h_2h_3}\sum_i \frac{\partial}{\partial u_i}\left(\frac{h_1h_2h_3}{h_i^2}\frac{\partial f}{\partial u_i}\right)$$
:::
:::{step} With the cylindrical metric factors $(1, \rho, 1)$ the sum has these three terms.
$$= \frac{1}{\rho}\frac{\partial}{\partial \rho}\left(\rho\frac{\partial f}{\partial \rho}\right) + \frac{1}{\rho^2}\frac{\partial^2 f}{\partial \phi^2} + \frac{\partial^2 f}{\partial z^2}$$
:::
:::{takeaway}
In Lesson 23 the potential in any region without charge obeys **Laplace's equation**, $\nabla^2 V = 0$.
:::

The **Laplacian** of a scalar field is the divergence of its gradient. To
derive it in any coordinate system, put the gradient's components,
$F_i = (1/h_i)\ \partial f/\partial u_i$, into the general divergence. The
first term becomes $\partial(h_2h_3F_1)/\partial u_1 = \partial\left[(h_2h_3/h_1)\ \partial f/\partial u_1\right]/\partial u_1$,
and $h_2h_3/h_1 = h_1h_2h_3/h_1^2$, which gives the sum above. With the metric
factors from the table:

$$\begin{aligned} \nabla^2 f &= \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2} \\ \nabla^2 f &= \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial f}{\partial \theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial \phi^2} \end{aligned}$$

The Laplacian measures how a function at a point compares with its average
nearby: it is positive at the bottom of a bowl and negative at the top of a
hill. For $f = x^2 + y^2$, the Cartesian form gives $2 + 2 = 4$, and the
cylindrical form of $f = \rho^2$ gives $(1/\rho)\ \partial(2\rho^2)/\partial\rho = 4$,
the same answer. For $f = 1/r$ the spherical form gives
$(1/r^2)\ \partial(r^2 \cdot (-1/r^2))/\partial r = 0$ everywhere except the
origin. That function is the potential of a point charge, and in Lesson 23 the
potential in any region without charge obeys **Laplace's equation**,
$\nabla^2 V = 0$.
::::

::::{frame} Example Problem: A Hemisphere
:::{present}
The field $\mathbf{F} = \hat{\mathbf{r}}\  r^2$ fills the solid hemisphere $r \le 2$, $0 \le \theta \le \pi/2$.

- Find $\int_V \nabla \cdot \mathbf{F}\  dv$.
- Find the flux of $\mathbf{F}$ out of the dome and out of the flat base, and compare.
:::

:::{admonition} Example problem — solution
:class: tip
The field has only an $r$ component, $F_r = r^2$, so only the first term of the
spherical divergence remains:

$$\nabla \cdot \mathbf{F} = \frac{1}{r^2}\frac{\partial(r^2 F_r)}{\partial r} = \frac{1}{r^2}\frac{\partial(r^4)}{\partial r} = 4r$$

We integrate it over the hemisphere with the spherical volume element. The
upper half of a sphere covers $0 \le \theta \le \pi/2$ and every $\phi$, and the
integral separates into three:

$$\begin{aligned} \int_V \nabla \cdot \mathbf{F}\  dv &= \int_0^{2\pi}\!\!\int_0^{\pi/2}\!\!\int_0^{2} 4r \cdot r^2\sin\theta\  dr\  d\theta\  d\phi \\ &= \left[r^4\right]_0^{2} \left[-\cos\theta\right]_0^{\pi/2} \left[\phi\right]_0^{2\pi} \\ &= 16 \cdot 1 \cdot 2\pi = 32\pi = 100.5 \end{aligned}$$

The closed surface of the hemisphere has two pieces. On the dome, $r = 2$, the
outward normal is $\hat{\mathbf{r}}$, so $d\mathbf{s} = \hat{\mathbf{r}}\  2^2\sin\theta\  d\theta\  d\phi$,
and the field there is $F_r = 2^2 = 4$:

$$\int_{\text{dome}} \mathbf{F}\cdot d\mathbf{s} = \int_0^{2\pi}\!\!\int_0^{\pi/2} 4 \cdot 4\sin\theta\  d\theta\  d\phi = 16 \cdot 1 \cdot 2\pi = 32\pi$$

On the flat base, $\theta = \pi/2$, the outward normal is $-\hat{\mathbf{z}}$. The $z$
component of $\hat{\mathbf{r}}$ is $\cos\theta$, which is zero on the base, so the field
is parallel to the base and no flux crosses it:

$$\int_{\text{base}} \mathbf{F}\cdot d\mathbf{s} = 0$$

The total flux out of the closed surface is $32\pi + 0 = 32\pi$, which equals
the volume integral of the divergence, as the divergence theorem requires. The
base cannot be left out of the argument: the theorem holds for a closed
surface, and the base contributes nothing here only because this field is
radial.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Form to remember |
| :-- | :-- | :-- |
| Metric factors | Turn a change in a coordinate into a distance | cyl $(1, \rho, 1)$; sph $(1, r, r\sin\theta)$ |
| Volume element | Product of the three edges | $\rho\  d\rho\  d\phi\  dz$; $r^2\sin\theta\  dr\  d\theta\  d\phi$ |
| Unit vectors | $\hat{\boldsymbol{\rho}}$, $\hat{\boldsymbol{\phi}}$, $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$ turn with position | convert to Cartesian before integrating |
| Separation vector | From the source point $\mathbf{r}'$ to the field point $\mathbf{r}$ | $\mathbf{R} = \mathbf{r} - \mathbf{r}'$, $\hat{\mathbf{R}} = \mathbf{R}/R$ |
| Gradient | Direction and rate of fastest increase | $df = \nabla f \cdot d\mathbf{l}$ |
| Divergence | Net outward flux per unit volume | $\nabla\cdot\mathbf{F} = \lim \oint \mathbf{F}\cdot d\mathbf{s}/\Delta v$ |
| Curl | Circulation per unit area | $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}} = \lim \oint \mathbf{F}\cdot d\mathbf{l}/\Delta s$ |
| Divergence theorem | Volume and its closed surface | $\int_V \nabla\cdot\mathbf{F}\  dv = \oint_S \mathbf{F}\cdot d\mathbf{s}$ |
| Stokes' theorem | Open surface and its boundary path | $\int_S (\nabla\times\mathbf{F})\cdot d\mathbf{s} = \oint_C \mathbf{F}\cdot d\mathbf{l}$ |
| Laplacian | Divergence of the gradient | $\nabla^2 f = \nabla\cdot\nabla f$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L17_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L17_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 18**: Coulomb's law gives the field of point charges.
- **Lesson 19**: line, surface, and volume charge, integrated with today's elements.
:::

Today we built every tool Module 2 needs from a small piece of space: the
elements of length, area, and volume, then the gradient, divergence, curl, and
Laplacian, and the two theorems that connect a region to its boundary. Lesson
18 starts the physics with Coulomb's law, the force between two point charges,
and the electric field it implies. Lesson 19 spreads the charge along a line,
over a surface, and through a volume, and adds up the field with the integrals
from today, watching for unit vectors that turn.

Before Lesson 18, read sections 5.1 through 5.4 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
