---
frame_view: true
---

# L22 - Electric Potential

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Electric Potential</h1>

<div class="title-rule"></div>

Today we trade the electric field, a vector, for the potential, a scalar, and learn to get the field back.

Module 2: Electrostatics · Lesson 22

<div class="title-hero"><img src="../../viz/img/L22-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'; counter-reset: lo 2">
  <li>I can calculate the electric field from the scalar electric potential in a variety of geometries.</li>
</ol>

:::{depth}
Lessons 18 through 21 found the electric field directly, by adding up
Coulomb's law or by drawing a Gaussian surface. Both methods work with a
vector, three components at every point, and Coulomb's law needs a separate
integral for each component. Today we define the **electric potential**, the
work per unit charge to move a charge against the field. It is a scalar, one
number at every point, so it adds without components. We derive it from the
work integral, prove that the static electric field does no net work around a
closed path, find the potential of a point charge and of a line of charge, and
derive the rule that recovers the field from the potential:
$\mathbf{E} = -\nabla V$.
:::
::::

::::{frame} Where We Were
:::{present}
**Lessons 18 to 20: the field of a point charge and of an infinite line.**

$$\mathbf{E} = \hat{\mathbf{r}}\ \frac{Q}{4\pi\epsilon r^2}, \qquad \mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\rho}$$

- A charge $q$ in the field feels $\mathbf{F} = q\mathbf{E}$.
:::
:::{present}
<img src="../../viz/img/L18-field.svg"
     alt="A positive point charge Q with field arrows pointing away from it at three distances, shorter at each larger distance. At one field point, where a small test charge q sits, the separation vector R runs from Q to the point and the field E continues along it."
     style="max-width: 320px; width: 100%; display: block; margin: 0 auto;">
:::

The first result is Coulomb's law for a point charge $Q$ at the origin, in a
material of permittivity $\epsilon$; the field points radially outward and
falls as $1/r^2$, as the figure from Lesson 18 shows. The second is the field
of an infinitely long line with charge $\rho_\ell$ per unit length on the $z$
axis, which Lesson 20 found from a cylindrical Gaussian surface; it points
away from the line and falls as $1/\rho$. The definition of the field is the
force it puts on a test charge: a charge $q$ placed in the field feels
$\mathbf{F} = q\mathbf{E}$. Today we ask how much work it takes to move that
charge.
::::

::::{frame} Work Against the Field
:::{present}
<img src="../../viz/img/L22-work.svg"
     alt="A curved path from point A to point B through a field drawn as faint lines. At a test charge q on the path, the step d l points along the path and the field E points along the field lines."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The field pushes on a test charge $q$ with $q\mathbf{E}$. To move it without letting it accelerate, we push back with $-q\mathbf{E}$.
:::
:::{step} Over a short step $\class{q1}{d\mathbf{l}}$ along the path, the work we do is our force dotted with the step.
$$dW = -q\ \class{q2}{\mathbf{E}}\cdot \class{q1}{d\mathbf{l}}$$
:::
:::{step} Only the part of the step along the field takes work. A step perpendicular to $\mathbf{E}$ takes none.
:::
:::{step} Adding the steps along the whole path from $A$ to $B$ gives a line integral.
:class: result
$$W = -q\int_A^B \class{q2}{\mathbf{E}}\cdot \class{q1}{d\mathbf{l}}$$
:::
:::{takeaway}
When we move a positive charge against the field, $\mathbf{E}\cdot d\mathbf{l}$ is negative and the work is positive: we put energy in.
:::

Suppose we carry the test charge $q$ from point $A$ to point $B$, along the
path in the figure. The field pushes on it with $q\mathbf{E}$. To move it
without letting it accelerate, we must push back with an equal and opposite
force, $-q\mathbf{E}$. The work we do over a short step $d\mathbf{l}$, purple
in the figure, is our force dotted with the step,
$dW = -q\mathbf{E}\cdot d\mathbf{l}$. Only the part of the step along the
field, in teal, takes work: a step perpendicular to $\mathbf{E}$ takes none.
Adding the steps along the whole path gives the line integral. When we move a
positive charge against the field, $\mathbf{E}\cdot d\mathbf{l}$ is negative
and the work is positive: we put energy in.
::::

::::{frame} Potential Is Work per Coulomb
:class: chain

:::{step} The work depends on how much charge we carry, so we divide by the charge.
$$\frac{W}{q} = -\int_A^B \mathbf{E}\cdot d\mathbf{l}$$
:::
:::{step} The work per unit charge is the **potential difference** between the two points: the potential at $B$ minus the potential at $A$.
:class: result
$$V_B - V_A = -\int_A^B \mathbf{E}\cdot d\mathbf{l}$$
:::
:::{step} Its unit is the joule per coulomb, which is the **volt**. The field's unit follows from it: volts per meter.
$$1\ \text{V} = 1\ \text{J/C}$$
:::
:::{takeaway}
A positive $V_B - V_A$ means it takes work to bring a positive charge from $A$ to $B$, so $B$ sits uphill in potential.
:::

The work depends on how much charge we carry, so we divide it out. The work
per unit charge is the **potential difference** between the two points,

$$V_B - V_A = \frac{W}{q} = -\int_A^B \mathbf{E}\cdot d\mathbf{l}$$

the potential at $B$ minus the potential at $A$. Its unit is the
joule per coulomb, which is the **volt**, the same volt a voltmeter reads.
That is also why we measure the electric field in volts per meter: the
field is how fast the potential changes with distance. A positive $V_B - V_A$
means it takes work to bring a positive charge from $A$ to $B$, so $B$ sits
"uphill" in potential.
::::

::::{frame} Only Radial Steps Take Work
:class: big-figure

:::{present}
<img src="../../viz/img/L22-paths.svg"
     alt="Two paths from A, a distance r A from a point charge Q, to B, a distance r B from it: a smooth curve, and a staircase of radial segments and circular arcs. The field E points radially away from the charge."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Near a point charge, a step $d\mathbf{l}$ has three parts in spherical coordinates, from Lesson 17.
$$d\mathbf{l} = \hat{\mathbf{r}}\ \class{q1}{dr} + \hat{\boldsymbol{\theta}}\ r\ d\theta + \hat{\boldsymbol{\phi}}\ r\sin\theta\ d\phi$$
:::
:::{step} The field $\class{q2}{\mathbf{E}}$ points along $\hat{\mathbf{r}}$, so the dot product keeps only the radial part.
$$\class{q2}{\mathbf{E}}\cdot d\mathbf{l} = \frac{Q}{4\pi\epsilon r^2}\ \class{q1}{dr}$$
:::
:::{step} On the staircase, each radial segment takes work and each arc takes none. The smooth path is a staircase with infinitely small steps.
:class: result
:::

Now take the field of a point charge and ask whether the path matters. In
spherical coordinates a general step $d\mathbf{l}$ has three parts, from the
differential elements of Lesson 17: a radial step $dr$, and two steps along
circles around the charge. The field points along $\hat{\mathbf{r}}$, so it
is perpendicular to both circular steps, and only the radial part of a step
takes work. The staircase path in the figure makes this plain: each purple
radial segment takes work, and each dashed arc takes none. The smooth path is
a staircase with infinitely small steps.
::::

::::{frame} The Path Does Not Matter
:class: chain

:::{step} We put the radial dot product into the potential difference, so the integral runs over $r$ alone, from $r_A$ to $r_B$.
$$V_B - V_A = -\frac{Q}{4\pi\epsilon}\int_{r_A}^{r_B} \frac{dr}{r^2}$$
:::
:::{step} The antiderivative of $1/r^2$ is $-1/r$, and the two minus signs cancel.
$$V_B - V_A = \frac{Q}{4\pi\epsilon}\left[\frac{1}{r}\right]_{r_A}^{r_B}$$
:::
:::{step} Only the distances of the two endpoints from the charge appear in the result.
:class: result
$$V_B - V_A = \frac{Q}{4\pi\epsilon}\left(\frac{1}{r_B} - \frac{1}{r_A}\right)$$
:::
:::{takeaway}
Every path from $A$ to $B$ takes the same work. Any static charge distribution is a sum of point charges, so the same holds for every electrostatic field.
:::

Dotting the field with the step keeps only the radial term, so the integral
runs over $r$ alone, from $r_A$ to $r_B$. The antiderivative of $1/r^2$ is
$-1/r$, and the two minus signs cancel, which gives the result. The answer
depends only on how far each endpoint is from the charge. Every path from $A$
to $B$, straight, curved, or wandering, takes the same work. Any static charge
distribution is a sum of point charges, and the work integrals add, so the
same is true for every electrostatic field.
::::

::::{frame} The Static Field Is Conservative
:::{present}
<img src="../../viz/img/L22-loop.svg"
     alt="Two paths between points A and B. One runs from A to B and the other returns from B to A, and together they make a closed loop C."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We go from $A$ to $B$ by one path and come back by another. The two together make a closed loop $C$.
$$\oint_C \mathbf{E}\cdot d\mathbf{l} = \class{q1}{\int_A^B \mathbf{E}\cdot d\mathbf{l}} + \class{q2}{\int_B^A \mathbf{E}\cdot d\mathbf{l}}$$
:::
:::{step} Every path out takes the same work, so the work back cancels it. A field with this property is **conservative**.
:class: result
$$\oint_C \mathbf{E}\cdot d\mathbf{l} = 0$$
:::
:::{step} Stokes' theorem from Lesson 17 turns the loop integral into the flux of the curl, which must vanish for every surface.
:class: result
$$\nabla\times\mathbf{E} = 0$$
:::
:::{takeaway}
Around a circuit, the loop integral is the sum of the voltage drops. Setting it to zero is **Kirchhoff's voltage law**.
:::

If every path from $A$ to $B$ takes the same work, then going out by one path
and back by another takes no work: the work back cancels the work out.
The figure draws the trip out in purple and the trip back in teal. Any closed
loop $C$ is such a round trip, so the integral of the static field
around every closed loop is zero. We call a field with this property
**conservative**. Stokes' theorem from Lesson 17 turns the loop integral into
the flux of $\nabla\times\mathbf{E}$ through any surface the loop bounds; that
flux is zero for every surface, so the curl itself is zero. Around a circuit,
the loop integral is the sum of the voltage drops, and setting it to zero is
Kirchhoff's voltage law, which Lesson 3 used on the lumped-element model.
Module 4 shows that a changing magnetic field breaks this rule.

The argument also runs the other way. Suppose a field is the negative
gradient of some scalar $V$. Lesson 17 defined the gradient by
$dV = \nabla V\cdot d\mathbf{l}$, so the line integral of $\nabla V$ adds up the
changes in $V$ along the path, and around a closed loop the path ends where it
began:

$$\oint_C \nabla V\cdot d\mathbf{l} = \oint_C dV = V_A - V_A = 0$$

Every gradient has a zero loop integral and, by Stokes' theorem, zero curl. A
field with a nonzero loop integral or a nonzero curl therefore cannot be
written as $-\nabla V$, and it has no potential.
::::

::::{frame} Potentials Add as Scalars
:class: compare

:::{step} With the reference $V = 0$ at $r_A \to \infty$, one charge gives the **potential of a point charge**.
<img src="../../viz/img/L22-v-point.svg"
     alt="A point charge Q and a field point P a distance r from it">

$$V(r) = \frac{Q}{4\pi\epsilon\ \class{q1}{r}}$$
:::
:::{step} For several charges the works add, so the potentials add as plain numbers.
<img src="../../viz/img/L22-v-sum.svg"
     alt="Three point charges, Q1, Q2, and QN, each joined to the field point P by a line whose length is the distance from that charge">

$$V(\mathbf{r}) = \sum_n \frac{Q_n}{4\pi\epsilon\ \class{q1}{\vert\mathbf{r} - \mathbf{r}_n\vert}}$$
:::
:::{step} Each element $dQ$ of a distribution is a point charge, a distance $R$ from the field point.
:class: result
<img src="../../viz/img/L22-v-dist.svg"
     alt="A region of charge with one element dQ inside it, joined to the field point P by a line of length R">

$$V(\mathbf{r}) = \int \frac{dQ}{4\pi\epsilon\ \class{q1}{R}}$$
:::
:::{takeaway}
The potential takes one scalar integral. The field took a separate integral for each component.
:::

Only differences in potential have physical meaning, so we are free to pick
where $V = 0$. For charges confined to a finite region, the natural choice is
infinitely far away. Setting $r_A \to \infty$ in the path-independence result
sends $1/r_A$ to zero and leaves the **potential of a point charge**,

$$V(r) = \frac{Q}{4\pi\epsilon r}$$

the work per unit charge to bring a test charge in from infinity to a
distance $r$. For several charges $Q_n$ at positions $\mathbf{r}_n$, the work
to bring the test charge in is the sum of the works against each charge
separately, so the potentials add. They add as plain numbers, with no
components and no unit vectors, which is what makes the potential easier to
compute than the field.

A continuous distribution of charge is a sum of infinitely many small charges.
Each element $dQ$ contributes the potential of a point charge,
$dQ/(4\pi\epsilon R)$, where $R$ is the distance from the element to the
field point. The sum becomes an integral over the line, surface, or volume
that holds the charge, with $dQ$ written in terms of the line, surface, or
volume charge density:

$$V(\mathbf{r}) = \int \frac{dQ}{4\pi\epsilon R}, \qquad dQ = \rho_\ell\ dl, \ \ \rho_s\ ds, \ \ \text{or}\ \rho_v\ dv$$

Lessons 18 and 19 found the field of the same distributions, which took a
separate integral for each component of $\mathbf{E}$ and careful bookkeeping
of unit vectors. The potential takes one scalar integral. In each of the
three figures, the purple line is the distance in the denominator.
::::

::::{frame} A Finite Line of Charge
:class: big-figure

:::{present}
<img src="../../viz/img/L22-finite-line.svg"
     alt="A line of charge on the z axis from minus a to a. An element dQ at height z prime, and the distance R from it to a field point P a distance rho from the line, in the plane z equals zero."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} This is Lesson 18's line, with half-length $a$. An element of length $dz'$ at height $z'$ holds the charge $dQ$.
$$dQ = \rho_\ell\ dz'$$
:::
:::{step} Its distance $\class{q1}{R}$ to the point $P$ is the hypotenuse of a right triangle with legs $z'$ and $\rho$.
$$\class{q1}{R} = \sqrt{z'^2 + \rho^2}$$
:::
:::{step} Adding the point-charge potential of every element gives one integral over $z'$.
:class: result
$$V(\rho) = \frac{\rho_\ell}{4\pi\epsilon}\int_{-a}^{a}\frac{dz'}{\sqrt{z'^2 + \rho^2}}$$
:::

Take the line of charge from Lesson 18: density $\rho_\ell$ on the $z$ axis,
here from $z = -a$ to $z = a$, so its length is $L = 2a$. We find the
potential at a point $P$ in the plane $z = 0$, a distance $\rho$ from the
line. As in Lesson 18, a prime marks a source coordinate. A short piece
$dz'$ of the line at height $z'$ holds charge $dQ = \rho_\ell\ dz'$. Its
distance to $P$ is the hypotenuse of a right triangle with legs $z'$ and
$\rho$, so $R = \sqrt{z'^2 + \rho^2}$. Adding the contributions from every
piece of the line gives one integral over $z'$. Lesson 18 needed the vector
$\mathbf{R}$, its two components, and a symmetry argument to reach this
point; the potential needs only the length $R$.
::::

::::{frame} The Integral Gives a Logarithm
:class: chain

:::{step} The integral is a standard form, from a table of integrals.
$$\int\frac{dz'}{\sqrt{z'^2 + \rho^2}} = \ln\left(z' + \sqrt{z'^2 + \rho^2}\right)$$
:::
:::{step} We evaluate it at the two limits and subtract, which puts a ratio inside the logarithm.
$$V(\rho) = \frac{\rho_\ell}{4\pi\epsilon}\ln\frac{a + \sqrt{a^2 + \rho^2}}{-a + \sqrt{a^2 + \rho^2}}$$
:::
:::{step} We multiply the top and bottom of the ratio by $a + \sqrt{a^2 + \rho^2}$, which makes the bottom $\rho^2$ and the top a square.
$$V(\rho) = \frac{\rho_\ell}{4\pi\epsilon}\ln\frac{\left(a + \sqrt{a^2 + \rho^2}\right)^2}{\rho^2}$$
:::
:::{step} The logarithm of a square is twice the logarithm, which turns $4\pi$ into $2\pi$.
:class: result
$$V(\rho) = \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{a + \sqrt{a^2 + \rho^2}}{\rho}$$
:::

The integral is a standard form, on the inside cover of most calculus texts;
differentiating the right side confirms it. Evaluating at the two limits and
subtracting gives a ratio inside the logarithm. To simplify, multiply the top
and bottom of the ratio by $a + \sqrt{a^2 + \rho^2}$. The bottom becomes
$(a^2 + \rho^2) - a^2 = \rho^2$, and the top becomes the square of
$a + \sqrt{a^2 + \rho^2}$. The logarithm of a square is twice the logarithm,
which turns $4\pi$ into $2\pi$ and leaves $\rho$ alone in the denominator.
::::

::::{frame} The Field Is the Negative Gradient
:::{present}
<img src="../../viz/img/L22-gradient.svg"
     alt="Three equipotentials at 30, 20, and 10 volts. From a point on the 20 volt one, a short step d l points off at an angle, the field E points straight across toward 10 volts, and the gradient of V points the opposite way, toward 30 volts."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Over a short step $\class{q1}{d\mathbf{l}}$, the definition of potential difference gives the change in $V$.
$$dV = -\class{q2}{\mathbf{E}}\cdot \class{q1}{d\mathbf{l}}$$
:::
:::{step} Lesson 17's "Gradient Means Change" gives the change in any scalar over the same step.
$$dV = \nabla V\cdot \class{q1}{d\mathbf{l}}$$
:::
:::{step} Both hold for every step, in every direction, so the two vectors must be equal.
:class: result
$$\class{q2}{\mathbf{E}} = -\nabla V$$
:::
:::{takeaway}
The gradient points uphill, so the minus sign points the field downhill, from high potential toward low.
:::

Now we reverse the process and recover the field from the potential. Over a
short step $d\mathbf{l}$, the definition of potential difference says the
change in potential is $-\mathbf{E}\cdot d\mathbf{l}$. Lesson 17's "Gradient
Means Change" defined the gradient by the same kind of statement: the change
in any scalar over a short step is its gradient dotted with the step. Both
are true for every step, in every direction, so the two vectors must be
equal: the electric field is the negative gradient of the potential. Lesson
17's "The Gradient Points Uphill" showed that $\nabla V$ points the way $V$
increases fastest, so the minus sign says the field points downhill, from
high potential toward low. The figure draws both at a point on the 20 V
equipotential: the gradient, dashed, toward 30 V, and the field toward 10 V.
In rectangular coordinates,

$$\mathbf{E} = -\left(\hat{\mathbf{x}}\ \frac{\partial V}{\partial x} + \hat{\mathbf{y}}\ \frac{\partial V}{\partial y} + \hat{\mathbf{z}}\ \frac{\partial V}{\partial z}\right)$$

and Lesson 17 gives the cylindrical and spherical forms.
::::

::::{frame} The Line's Field from Its Potential
:class: chain

:::{step} On the plane $z = 0$, symmetry makes $E_z = 0$, so the gradient needs only the $\rho$ derivative.
$$\mathbf{E} = -\hat{\boldsymbol{\rho}}\ \frac{\partial V}{\partial\rho}$$
:::
:::{step} We split the logarithm and write $s = \sqrt{a^2 + \rho^2}$, so that $ds/d\rho = \rho/s$.
$$\frac{\partial}{\partial\rho}\left[\ln(a + s) - \ln\rho\right] = \frac{\rho}{s\ (a + s)} - \frac{1}{\rho}$$
:::
:::{step} Over the common denominator, the numerator is $-a(a + s)$, and the factor $a + s$ cancels.
$$\frac{\rho}{s\ (a + s)} - \frac{1}{\rho} = -\frac{a}{\rho\ s}$$
:::
:::{step} The negative gradient gives the field, which is Lesson 18's result with $L = 2a$.
:class: result
$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\rho}\ \frac{a}{\sqrt{a^2 + \rho^2}}$$
:::
:::{takeaway}
For a long line, $a \gg \rho$, the last factor goes to one, which leaves Lesson 20's infinite-line field.
:::

The gradient needs to know how $V$ changes near the point in every direction.
Our $V(\rho)$ holds only on the plane $z = 0$, so it can give
$\partial V/\partial\rho$ but not $\partial V/\partial z$. Symmetry supplies
the missing piece: the line looks the same from above and below that plane, so
$E_z = 0$ there, and the field points straight away from the line. Off the
plane we would need $V(\rho, z)$. Write the
logarithm of the ratio as a difference of logarithms and differentiate each.
The first needs the chain rule through $s$. Putting the two terms over the
common denominator $\rho\ s\ (a + s)$ gives a numerator of
$\rho^2 - s(a + s) = \rho^2 - as - a^2 - \rho^2 = -a(a + s)$, and the factor
$a + s$ cancels. The negative gradient then gives the field. Lesson 18
integrated Coulomb's law for a line of length $L$ and found

$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell\ L}{4\pi\epsilon\ \rho\sqrt{\rho^2 + L^2/4}}$$

and with $L = 2a$ that is exactly today's result. For a line much
longer than the distance to it, $a \gg \rho$, the last factor goes to one and
the result is $\rho_\ell/(2\pi\epsilon\rho)$, the Gauss's-law field of the
infinite line from Lesson 20.
::::

::::{frame} The Infinite Line Needs a Reference
:class: figure-first

:::{present}
<img src="../../viz/img/L22-reference.svg"
     alt="Two plots of potential against distance rho on a logarithmic axis. On the left, the potential of lines of half-length a, 10 a, and 100 a are parallel straight lines, each higher than the last. On the right, one such line crosses zero at the reference radius rho zero."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For a long line, $\sqrt{a^2 + \rho^2} \approx a$, and the potential grows without bound as $a \to \infty$.
$$V \approx \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{2a}{\rho}$$
:::
:::{step} A longer line only adds a constant to $V$. The slope, which sets the field, stays the same.
:::
:::{step} We set $V = 0$ at a radius $\class{q1}{\rho_0}$ and integrate the infinite line's field from there.
:class: result
$$\begin{aligned} V(\rho) &= -\int_{\class{q1}{\rho_0}}^{\rho}\frac{\rho_\ell}{2\pi\epsilon u}\ du \\ &= \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{\class{q1}{\rho_0}}{\rho} \end{aligned}$$
:::
:::{takeaway}
Changing $\rho_0$ adds a constant to $V$ everywhere and leaves the field unchanged.
:::

For a long line, $\sqrt{a^2 + \rho^2} \approx a$, so

$$V \approx \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{2a}{\rho}$$

and the potential grows without bound as the line gets longer: an infinite
line holds infinite charge, and bringing a test charge in from infinity would
take infinite work. The field stays finite, because the gradient of $\ln(2a)$
is zero. The left plot shows this: against $\rho$ on a logarithmic axis, the
potential is a straight line, and a line ten times longer has the same slope
and sits higher by a constant. The fix is to put the reference somewhere
finite. We pick a radius $\rho_0$ where $V = 0$, marked in the right plot,
and integrate the Gauss's-law field from there, writing the variable of
integration as $u$ to keep it apart from the limit $\rho$. Changing $\rho_0$
adds a constant to $V$ everywhere and leaves the field unchanged, because
only differences in potential matter. Lesson 23 meets this logarithm again in
the coaxial line, where the outer conductor supplies the reference.
::::

::::{frame} The Field Crosses Equipotentials Squarely
:::{present}
<img src="../../viz/img/L22-equipotentials.svg"
     alt="The equipotentials of a positive point charge, circles drawn every 100 volts that crowd together near the charge. Field arrows point outward across them. At one point on the 100 volt circle, a step d l along the circle and the field E make a right angle."
     style="max-width: 430px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An **equipotential** is a surface of constant $V$, such as the spheres around a point charge.
:::
:::{step} A step $\class{q1}{d\mathbf{l}}$ that stays on the surface has $dV = 0$, so the field has no component along it.
$$-\class{q2}{\mathbf{E}}\cdot \class{q1}{d\mathbf{l}} = 0 \quad\Longrightarrow\quad \class{q2}{\mathbf{E}} \perp \text{the surface}$$
:::
:::{step} These surfaces are 100 V apart. Where they crowd together, $V$ changes quickly with distance, and the field is strong.
:class: result
:::
:::{takeaway}
Equipotentials work like the contour lines on a topographic map, with $\mathbf{E}$ as the direction of steepest descent. Moving a charge along one takes no work.
:::

An **equipotential** is a surface on which the potential is the same
everywhere: the spheres around a point charge, or the cylinders around a line.
Along any step that stays on the surface, the potential does not change, so
$\mathbf{E}\cdot d\mathbf{l}$ is zero for every such step. The field must
therefore be perpendicular to the surface at every point. Equipotentials work
like the contour lines on a topographic map, with the field as the direction
of steepest descent. The figure draws the equipotentials of a point charge
every 100 V. Where the contours crowd together, the potential changes
quickly with distance, and the field is strong. Moving a charge along an
equipotential takes no work.
::::

::::{frame} Equipotentials of Two Charges
:class: viz-frame

:::{present}
<iframe src="../../viz/equipotential.html"
        width="100%" height="500"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Equipotential contours and electric field arrows around two point charges that can be dragged"
        data-autosize>
</iframe>
:::

The widget sums the potential of two point charges, $Q_1$ and $Q_2$, and
draws contours at $\pm 25$, $50$, $100$, $200$, $400$, and $800$ V, red for
positive and blue for negative, with the zero contour in gray. The arrows show
only the direction of $\mathbf{E}$, computed as the vector sum of the two
Coulomb fields. Check that every arrow crosses every contour at a right angle
and points from red toward blue. Drag the purple probe, or either charge. With
the dipole preset the probe starts on the gray line between the charges, where
$V = 0$ but $\vert\mathbf{E}\vert = 1.77$ kV/m: zero potential does not mean
zero field. Switch to **Like charges** and find the point between them where
the field vanishes but the potential does not.
::::

::::{frame} Worked Example: Field from a Potential
:class: big-figure

:::{present}
<img src="../../viz/img/L22-hyperbolas.svg"
     alt="The equipotentials of V equals 10 times x squared minus y squared, which are hyperbolas, at minus 60, minus 30, 0, 30, and 60 volts. At the point (1, 2), on the minus 30 volt curve, the field E points up and to the left, across the curve."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} In a charge-free region, $V = 10\left(x^2 - y^2\right)$ V, with $x$ and $y$ in meters. It does not depend on $z$.
$$\frac{\partial V}{\partial x} = 20x, \qquad \frac{\partial V}{\partial y} = -20y$$
:::
:::{step} The field is the negative gradient.
$$\mathbf{E} = -\hat{\mathbf{x}}\ 20x + \hat{\mathbf{y}}\ 20y \ \ \text{V/m}$$
:::
:::{step} At $(1, 2, 0)$ m the potential is $\class{q1}{-30\ \text{V}}$, and the field has magnitude 44.7 V/m.
:class: result
$$\class{q2}{\mathbf{E}} = -\hat{\mathbf{x}}\ 20 + \hat{\mathbf{y}}\ 40\ \ \text{V/m}$$
:::

:::{admonition} Worked example — the field from a known potential
:class: tip
The potential $V = 10(x^2 - y^2)$ V does not depend on $z$, so
$\partial V/\partial z = 0$, and the field has only $x$ and $y$ components.
The partial derivatives are

$$\frac{\partial V}{\partial x} = 20x, \qquad \frac{\partial V}{\partial y} = -20y$$

so $\mathbf{E} = -\hat{\mathbf{x}}\ 20x + \hat{\mathbf{y}}\ 20y$ V/m. At the
point $(1, 2, 0)$ m, the potential is $10(1 - 4) = -30$ V and the field is
$-\hat{\mathbf{x}}\ 20 + \hat{\mathbf{y}}\ 40$ V/m, with magnitude
$\sqrt{20^2 + 40^2} = 44.7$ V/m. Carrying a $1$ nC charge from the origin,
where $V = 0$, to this point takes work
$W = q(V_B - V_A) = 10^{-9}\times(-30) = -30$ nJ: the field does the work, and
we hold the charge back. The equipotentials of this $V$ are hyperbolas,
$x^2 - y^2 = $ constant. The figure draws five of them, with the $-30$ V one
in purple and the field at $(1, 2)$ in teal, crossing it at a right angle
and pointing toward the $-60$ V curve. Lesson 23 shows why this particular
potential is allowed in a region with no charge.
:::
::::

::::{frame} Example Problem: Above a Charged Disk
:::{present}
A disk of radius $a = 10\ \text{cm}$ in the plane $z = 0$, centered on the $z$ axis, carries $\rho_s = 20\ \text{nC/m}^2$ in free space.

Derive $V(z)$ on the axis for $z > 0$. Then find $V$ and $\mathbf{E}$ at $z = 10\ \text{cm}$.
:::

:::{admonition} Example problem — solution
:class: tip
We divide the disk into elements of area $ds = \rho'\ d\rho'\ d\phi'$, each
with charge $dQ = \rho_s\ \rho'\ d\rho'\ d\phi'$. The element at radius $\rho'$
is a distance $R = \sqrt{\rho'^2 + z^2}$ from the point $(0, 0, z)$, whatever
its angle $\phi'$. The potential is one scalar integral. The $\phi'$ integral
gives $2\pi$, and for the $\rho'$ integral we substitute $u = \rho'^2 + z^2$,
so that $\rho'\ d\rho' = du/2$:

$$\begin{aligned} V(z) &= \int \frac{dQ}{4\pi\epsilon_0 R} \\ &= \frac{\rho_s}{4\pi\epsilon_0}\int_0^{2\pi}\!d\phi'\int_0^a \frac{\rho'\ d\rho'}{\sqrt{\rho'^2 + z^2}} \\ &= \frac{\rho_s}{2\epsilon_0}\int_{z^2}^{a^2 + z^2} \frac{du}{2\sqrt{u}} \\ &= \frac{\rho_s}{2\epsilon_0}\left[\sqrt{u}\right]_{z^2}^{a^2 + z^2} \\ &= \frac{\rho_s}{2\epsilon_0}\left(\sqrt{a^2 + z^2} - z\right), \quad z > 0 \end{aligned}$$

The lower limit gives $\sqrt{z^2} = z$ because $z$ is positive. Next we find
the field. This $V$ holds only on the axis, so it gives
$\partial V/\partial z$ but not the derivatives in the other directions.
Symmetry supplies those: the disk looks the same from every side of the axis,
so on the axis the field has only a $z$ component.

$$\begin{aligned} E_z &= -\frac{\partial V}{\partial z} \\ &= -\frac{\rho_s}{2\epsilon_0}\left(\frac{z}{\sqrt{a^2 + z^2}} - 1\right) \\ &= \frac{\rho_s}{2\epsilon_0}\left(1 - \frac{z}{\sqrt{a^2 + z^2}}\right) \end{aligned}$$

This is the disk field that Lesson 19 found by integrating vectors. Here we
integrated a scalar and took one derivative.

With $a = z = 0.10\ \text{m}$, $\sqrt{a^2 + z^2} = 0.1414\ \text{m}$, and

$$\begin{aligned} \frac{\rho_s}{2\epsilon_0} &= \frac{20 \times 10^{-9}}{2(8.854 \times 10^{-12})} = 1129\ \text{V/m} \\ V &= 1129\ (0.1414 - 0.10) = 46.8\ \text{V} \\ \mathbf{E} &= \hat{\mathbf{z}}\ 1129\left(1 - \frac{0.10}{0.1414}\right) = 331\ \hat{\mathbf{z}}\ \text{V/m} \end{aligned}$$

We can check the potential against a point charge. The disk holds
$Q = \rho_s \pi a^2 = 0.628\ \text{nC}$, and that charge at the origin would
give, at $z = 10\ \text{cm}$,

$$V = \frac{Q}{4\pi\epsilon_0 z} = 56.5\ \text{V}$$

The disk's 46.8 V is lower because most of its charge is farther from the
point than the center is.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Potential difference | Work per unit charge from $A$ to $B$ | $V_B - V_A = -\int_A^B \mathbf{E}\cdot d\mathbf{l}$ |
| Conservative field | No net work around any closed path | $\oint \mathbf{E}\cdot d\mathbf{l} = 0$, $\nabla\times\mathbf{E} = 0$ |
| Point charge | Reference at infinity | $V = Q/(4\pi\epsilon r)$ |
| Distribution | Scalar sum of point charges | $V = \int dQ/(4\pi\epsilon R)$ |
| Finite line, $z = 0$ | Length $2a$ | $V = \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{a + \sqrt{a^2 + \rho^2}}{\rho}$ |
| Infinite line | Reference at $\rho_0$ | $V = \frac{\rho_\ell}{2\pi\epsilon}\ln\frac{\rho_0}{\rho}$ |
| Field from potential | Points downhill | $\mathbf{E} = -\nabla V$ |
| Equipotential | Surface of constant $V$ | $\mathbf{E}$ is perpendicular to it |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L22_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L22_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 23**: combine $\mathbf{E} = -\nabla V$ with Gauss's law to get one equation for $V$, and solve it between conductors.
- **Lesson 25**: the potential between conductors gives capacitance.
:::

Today we found the potential by integrating over known charges. In most
devices the charges are not known in advance: we know the voltages on the
conductors, and the charge arranges itself to match. Lesson 23 combines
today's $\mathbf{E} = -\nabla V$ with the point form of Gauss's law from
Lesson 21 to get Poisson's and Laplace's equations, and solves them for the
parallel-plate capacitor and the coaxial line. Lesson 25 turns those
solutions into capacitance, including the coaxial $C'$ that Lesson 6 quoted.

Before Lesson 23, read section 5.16 of Ellingson, *Electromagnetics*, Vol. 1.
::::
