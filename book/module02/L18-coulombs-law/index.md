---
frame_view: true
---

# L18 - Coulomb's Law

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Coulomb's Law</h1>

<div class="title-rule"></div>

Today we find the force between charges, and the field that carries it.

Module 2: Electrostatics · Lesson 18

<div class="title-hero"><img src="../../viz/img/L18-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'">
  <li>I can apply Coulomb's Law to use direct integration to calculate the electric field due to charge density in various geometries, including rectangular, cylindrical, and spherical coordinate systems.</li>
</ol>

:::{depth}
Module 1 treated the electric field as a given and asked what a transmission
line does with it. Module 2 asks where the field comes from. The answer starts
with a single experimental law: **Coulomb's law**, which gives the force
between two point charges. Today we write it as a vector equation, add the
forces from many charges by **superposition**, and divide out the test charge
to define the **electric field** of a point charge. Then we let the charges
merge into a continuous distribution, which turns the sum into an integral,
and evaluate that integral for a line of charge. Lesson 19 applies the same
method to rings, disks, sheets, and spheres.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 17: the separation vector** from a source point $\mathbf{r}'$ to a field point $\mathbf{r}$:

$$\mathbf{R} = \mathbf{r} - \mathbf{r}'$$

$$R = |\mathbf{R}|, \qquad \hat{\mathbf{R}} = \frac{\mathbf{R}}{R}$$
:::
:::{present}
<img src="../../viz/img/L18-coulomb.svg"
     alt="A source charge Q at position r prime, a field point at position r, and the vector R from the source to the field point"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::

Lesson 17 defined the separation vector, and we write all of electrostatics
in terms of it. Recall the construction. A charge sits at the **source
point**, with position vector $\mathbf{r}'$, and we want the field at the
**field point**, with position vector $\mathbf{r}$. The vector that points
from the source to the field point is the difference
$\mathbf{R} = \mathbf{r} - \mathbf{r}'$. Its magnitude $R$ is the distance
between the two points, and dividing $\mathbf{R}$ by its magnitude gives the
unit vector $\hat{\mathbf{R}}$, which carries only the direction. Throughout
the course a prime marks the source, and an unprimed coordinate marks the
field point.
::::

::::{frame} The Force Between Two Charges Falls as the Square of the Distance
:::{present}
<img src="../../viz/img/L18-force-pair.svg"
     alt="Two pairs of point charges a distance R apart. The two positive charges push each other apart along the line between them. The positive and the negative charge pull each other together along the same line."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The force between two point charges is proportional to each charge and falls as the square of the distance between them.
$$\class{q1}{F} = \frac{\vert Q_1 Q_2\vert}{4\pi\epsilon\ \class{q2}{R}^2}$$
:::
:::{step} The constant holds the permittivity $\epsilon$ of the material around the charges, which is $\epsilon_0$ in free space.
$$\epsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$$
:::
:::{step} The force acts along the line between the charges. Like charges repel, and unlike charges attract.
:class: result
:::
:::{takeaway}
**Coulomb's law** is an experimental fact. Nothing in this course derives it, and everything in electrostatics derives from it.
:::

Charles-Augustin de Coulomb measured the force between small charged spheres
with a torsion balance in 1785 and found three things. The force is
proportional to the product of the two charges. It falls off as the square of
the distance between them. And it acts along the straight line that joins
them, as a repulsion when the charges have the same sign and an attraction
when they differ. The figure draws both cases, with the force on each charge
and the distance $R$ between them. The constant of proportionality is
$1/4\pi\epsilon$, where $\epsilon$ is the permittivity of the material around
the charges, the same $\epsilon$ that Lesson 2 introduced. In free space
$\epsilon = \epsilon_0$ and
$1/4\pi\epsilon_0 = 8.988 \times 10^9\ \text{N·m}^2/\text{C}^2$. Coulomb's law
is an experimental fact: nothing in this course derives it. Everything in
electrostatics derives from it.
::::

::::{frame} The Vector Form Needs Only the Two Position Vectors
:class: chain

:::{step} The force on $Q_2$ at $\mathbf{r}$ from $Q_1$ at $\mathbf{r}'$ acts along $\hat{\mathbf{R}}$, so we multiply the magnitude by that unit vector.
$$\mathbf{F} = \frac{Q_1 Q_2}{4\pi\epsilon R^2}\ \hat{\mathbf{R}}$$
:::
:::{step} We replace $\hat{\mathbf{R}}$ with $\mathbf{R}/R$, which puts a third power of $R$ in the denominator.
$$\mathbf{F} = \frac{Q_1 Q_2}{4\pi\epsilon R^2}\ \frac{\mathbf{R}}{R}$$
:::
:::{step} We write $\mathbf{R}$ as $\mathbf{r} - \mathbf{r}'$, which gives every component of the force at once, with no angles to find.
:class: result
$$\mathbf{F} = \frac{Q_1 Q_2\ (\mathbf{r} - \mathbf{r}')}{4\pi\epsilon\ |\mathbf{r} - \mathbf{r}'|^3}$$
:::
:::{takeaway}
The product $Q_1 Q_2$ sets the direction: when it is positive the force on $Q_2$ points away from $Q_1$, and when it is negative the force points back toward $Q_1$.
:::

A force has a direction, so we need Coulomb's law as a vector equation. The
force on $Q_2$ acts along the line from $Q_1$ to $Q_2$, which is the direction
of the unit vector $\hat{\mathbf{R}}$, so we multiply the magnitude by
$\hat{\mathbf{R}}$. The signs take care of themselves: when $Q_1 Q_2 > 0$ the
force points along $\hat{\mathbf{R}}$, away from $Q_1$, and when
$Q_1 Q_2 < 0$ it points back toward $Q_1$. Then we replace
$\hat{\mathbf{R}}$ with $\mathbf{R}/R$, which puts a third power of $R$ in the
denominator, and write $\mathbf{R}$ as $\mathbf{r} - \mathbf{r}'$. The last
form is the one to compute with. It needs only the two position vectors, and
it gives every component of the force at once, with no angles to find.
::::

::::{frame} Forces From Many Charges Add as Vectors
:::{present}
<img src="../../viz/img/L18-superposition.svg"
     alt="Two source charges, Q1 and Q2, act on a third charge Q. The force F1 points away from Q1 and the force F2 points away from Q2. The total force F is the diagonal of the parallelogram the two forces make."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} With more than two charges, each pair interacts as if the others were not there, and the forces add.
$$\mathbf{F} = \class{q1}{\mathbf{F}_1} + \class{q2}{\mathbf{F}_2} + \cdots$$
:::
:::{step} Each term is Coulomb's law for a charge $Q_n$ at $\mathbf{r}_n$, with its own separation vector.
:class: result
$$\mathbf{F} = \sum_{n=1}^{N} \frac{Q\ Q_n\ (\mathbf{r} - \mathbf{r}_n)}{4\pi\epsilon\ |\mathbf{r} - \mathbf{r}_n|^3}$$
:::
:::{step} The sum is a vector sum. Each term has its own direction, so we add components, not magnitudes.
:::
:::{takeaway}
This is **superposition**, and it holds because the equations of electromagnetics are linear.
:::

Coulomb's law describes two charges. With more than two, experiment adds a
second fact: each pair interacts as if the others were not there, and the
total force on a charge is the vector sum of the forces from all the others.
This is **superposition**, and it holds because the equations of
electromagnetics are linear. We use it constantly. Every problem in this
lesson and the next breaks a complicated arrangement of charge into pieces
simple enough for Coulomb's law, and adds the results.

The sum is a vector sum. Each term has its own direction, and we add the
components separately, as the parallelogram in the figure does. Adding the
magnitudes is the most common mistake in this lesson.
::::

::::{frame} Worked Example: The Force on One Charge
:class: compare

:::{step} Alone, $q_1$ pulls $q_3$ toward it, against $\mathbf{R}_{31}$. Here $\mathbf{R}_{31} = 4\hat{\mathbf{x}} - 3\hat{\mathbf{y}}$ m.
<img src="../../viz/img/L18-ex-f31.svg"
     alt="Charge q1 of minus 3 microcoulombs at (0, 3) meters and charge q3 of 2 microcoulombs at (4, 0) meters. The force F31 on q3 points up and to the left, toward q1.">

$$\class{q1}{\mathbf{F}_{31}} = (-1.726\hat{\mathbf{x}} + 1.294\hat{\mathbf{y}})\ \text{mN}$$
:::
:::{step} Alone, $q_2$ pushes $q_3$ away, along $\mathbf{R}_{32}$. Here $\mathbf{R}_{32} = 4\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ m.
<img src="../../viz/img/L18-ex-f32.svg"
     alt="Charge q2 of 1 microcoulomb at (0, minus 2) meters and charge q3 at (4, 0) meters. The force F32 on q3 points up and to the right, away from q2.">

$$\class{q2}{\mathbf{F}_{32}} = (0.804\hat{\mathbf{x}} + 0.402\hat{\mathbf{y}})\ \text{mN}$$
:::
:::{step} Together, the two forces add component by component, which gives a force of 1.93 mN.
:class: result
<img src="../../viz/img/L18-ex-sum.svg"
     alt="Both forces on q3 and their sum F3, the diagonal of the parallelogram they make, which points up and to the left.">

$$\mathbf{F}_3 = (-0.922\hat{\mathbf{x}} + 1.696\hat{\mathbf{y}})\ \text{mN}$$
:::

:::{admonition} Worked example — the force on $q_3$
:class: tip
Charges $q_1 = -3\ \mu\text{C}$ at $(0, 3)$ m and $q_2 = 1\ \mu\text{C}$ at
$(0, -2)$ m sit in free space. Find the force on $q_3 = 2\ \mu\text{C}$ at
$(4, 0)$ m.

From $q_1$, the vector to $q_3$ is
$\mathbf{R}_{31} = (4\hat{\mathbf{x}}) - (3\hat{\mathbf{y}}) = 4\hat{\mathbf{x}} - 3\hat{\mathbf{y}}$ m,
with magnitude 5 m:

$$\mathbf{F}_{31} = \frac{(2 \times 10^{-6})(-3 \times 10^{-6})}{4\pi(8.854 \times 10^{-12})(5)^3}\left(4\hat{\mathbf{x}} - 3\hat{\mathbf{y}}\right) = \left(-1.726\ \hat{\mathbf{x}} + 1.294\ \hat{\mathbf{y}}\right)\ \text{mN}$$

From $q_2$, $\mathbf{R}_{32} = 4\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ m, with
magnitude $\sqrt{20}$ m:

$$\mathbf{F}_{32} = \frac{(2 \times 10^{-6})(1 \times 10^{-6})}{4\pi(8.854 \times 10^{-12})(\sqrt{20})^3}\left(4\hat{\mathbf{x}} + 2\hat{\mathbf{y}}\right) = \left(0.804\ \hat{\mathbf{x}} + 0.402\ \hat{\mathbf{y}}\right)\ \text{mN}$$

Adding the components gives
$\mathbf{F}_3 = (-0.922\ \hat{\mathbf{x}} + 1.696\ \hat{\mathbf{y}})$ mN, a
force of 1.93 mN. The attraction toward $q_1$ wins in $x$, and both forces
push $q_3$ up. The negative $q_1$ pulls $q_3$ toward it, along
$-\mathbf{R}_{31}$, which the negative product of the charges supplies with no
extra thought. The three figures draw the force from $q_1$ alone, the force
from $q_2$ alone, and the two together with their sum, all to one scale.
:::
::::

::::{frame} The Electric Field Is the Force on Each Coulomb
:::{present}
<img src="../../viz/img/L18-field.svg"
     alt="A positive point charge Q with field arrows pointing away from it at three distances, shorter at each larger distance. At one field point, where a small test charge q sits, the separation vector R runs from Q to the point and the field E continues along it."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We place a small **test charge** $q$ at the field point and divide the force on it by $q$.
$$\mathbf{E} = \lim_{q \to 0} \frac{\mathbf{F}}{q}$$
:::
:::{step} In the vector form of Coulomb's law the test charge cancels, which leaves the field of a point charge $Q$ at $\mathbf{r}'$, in V/m.
:class: result
$$\class{q2}{\mathbf{E}(\mathbf{r})} = \frac{Q\ \class{q1}{(\mathbf{r} - \mathbf{r}')}}{4\pi\epsilon\ |\mathbf{r} - \mathbf{r}'|^3}$$
:::
:::{step} The force from $N$ charges was a sum, so their field is the same sum without the test charge.
:class: result
$$\mathbf{E}(\mathbf{r}) = \sum_{n=1}^{N} \frac{Q_n\ (\mathbf{r} - \mathbf{r}_n)}{4\pi\epsilon\ |\mathbf{r} - \mathbf{r}_n|^3}$$
:::
:::{takeaway}
The field belongs to the point, whether or not a charge sits there. A charge $q$ placed at $\mathbf{r}$ feels the force $\mathbf{F} = q\mathbf{E}$.
:::

The force on $q_3$ depended on $q_3$ itself, which makes it a property of the
pair. We want a property of the source alone: what the charges do to the space
around them before anything is placed there. So we place a small **test
charge** $q$ at the field point and divide the force on it by $q$. The limit
$q \to 0$ keeps the test charge from pushing the source charges around while
we measure. Dividing the vector form of Coulomb's law by $q$, the test charge
cancels, and what remains depends only on the source $Q$ and the two
positions. Its units are newtons per coulomb, which are the same as volts per
meter, and we use V/m. Once we know $\mathbf{E}$, the force on any charge
placed at $\mathbf{r}$ is $\mathbf{F} = q\mathbf{E}$. The figure draws the
field of a positive charge as an arrow at each of many points. Every arrow
points along the separation vector from $Q$ to its own point, and the arrows
shorten as $1/R^2$.

The force from many charges was a sum, and the field is the force divided by
the same test charge, so the field is the same sum with the test charge
removed. In the worked example, the field at $(4, 0)$ m from $q_1$ and $q_2$
is $\mathbf{F}_3/q_3 = (-461\ \hat{\mathbf{x}} + 848\ \hat{\mathbf{y}})$ V/m.
That number belongs to the point $(4, 0)$ whether or not a charge sits there.
::::

::::{frame} Superposition, Live
:class: viz-frame

:::{present}
<iframe src="../../viz/field-superposition.html"
        width="100%" height="519"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Three point charges in a plane, their field lines, and the field at a probe point, with each charge's share shown separately"
        data-autosize>
</iframe>
:::

The widget places up to three point charges in a plane and draws the field
lines they produce. Each line follows the direction of $\mathbf{E}$, leaving
positive charges and ending on negative ones, and each charge launches lines
in proportion to its size. Drag a charge or the purple **probe** to move it;
the readouts give the field at the probe. The **Worked example** start places
$q_1$ and $q_2$ from the example, with the probe where $q_3$ sat, and the
readouts match $-0.461$ and $0.848$ kV/m. Turn on **Each charge's field** to
see the separate vectors that superposition adds. Then try the **Dipole**:
move the probe along the $x$ axis and watch the field stay parallel to the
line joining the charges, which the next frame derives.
::::

::::{frame} The Field of a Dipole Falls as the Cube of the Distance
:class: big-figure

:::{present}
<img src="../../viz/img/L18-dipole.svg"
     alt="Charge plus q at (0, d/2) and minus q at (0, minus d/2), with the vectors R plus and R minus from each charge to the point (x, 0). There the field E plus points away from the positive charge and the field E minus points toward the negative charge, and their sum E points in the minus y direction."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An **electric dipole** is $+q$ at $(0, d/2)$ and $-q$ at $(0, -d/2)$, each a distance $R = \sqrt{x^2 + d^2/4}$ from $(x, 0)$.
:::
:::{step} The sum for point charges has two terms, one for each charge.
$$\mathbf{E} = \frac{q}{4\pi\epsilon R^3}\left[\class{q1}{\left(x\hat{\mathbf{x}} - \tfrac{d}{2}\hat{\mathbf{y}}\right)} \class{q2}{- \left(x\hat{\mathbf{x}} + \tfrac{d}{2}\hat{\mathbf{y}}\right)}\right]$$
:::
:::{step} The $\hat{\mathbf{x}}$ parts cancel, and the $\hat{\mathbf{y}}$ parts add.
:class: result
$$\mathbf{E} = -\hat{\mathbf{y}}\ \frac{q\ d}{4\pi\epsilon\left(x^2 + d^2/4\right)^{3/2}}$$
:::
:::{step} Far away, $x \gg d$, the two charges almost cancel, and the field falls as $1/x^3$. The **dipole moment** is $p = qd$.
:class: result
$$\mathbf{E} \approx -\hat{\mathbf{y}}\ \frac{p}{4\pi\epsilon\ x^3}$$
:::

An **electric dipole** is a pair of equal and opposite charges, $+q$ at
$(0, d/2)$ and $-q$ at $(0, -d/2)$. We find its field at the point $(x, 0)$ on
the line that bisects it, using the sum for point charges with two terms.

For $+q$, the source is $\mathbf{r}' = \tfrac{d}{2}\hat{\mathbf{y}}$, so
$\mathbf{r} - \mathbf{r}' = x\hat{\mathbf{x}} - \tfrac{d}{2}\hat{\mathbf{y}}$,
with magnitude $\sqrt{x^2 + d^2/4}$. For $-q$, the source is
$-\tfrac{d}{2}\hat{\mathbf{y}}$, so
$\mathbf{r} - \mathbf{r}' = x\hat{\mathbf{x}} + \tfrac{d}{2}\hat{\mathbf{y}}$,
with the same magnitude. Written out, the sum is

$$\mathbf{E} = \frac{q}{4\pi\epsilon}\left[\frac{x\hat{\mathbf{x}} - \tfrac{d}{2}\hat{\mathbf{y}}}{\left(x^2 + \tfrac{d^2}{4}\right)^{3/2}} - \frac{x\hat{\mathbf{x}} + \tfrac{d}{2}\hat{\mathbf{y}}}{\left(x^2 + \tfrac{d^2}{4}\right)^{3/2}}\right] = -\hat{\mathbf{y}}\ \frac{q\ d}{4\pi\epsilon\left(x^2 + \tfrac{d^2}{4}\right)^{3/2}}$$

The two terms share a denominator, so we subtract the
numerators: the $x\hat{\mathbf{x}}$ parts cancel, and the
$\hat{\mathbf{y}}$ parts add to $-d\ \hat{\mathbf{y}}$. On the bisector, the
field points from the positive charge toward the negative one, parallel to
the dipole, and it has no $x$ component at all. Symmetry predicted that:
the $x$ components of the two fields are equal and opposite, as the figure
shows.

Far from the dipole, $x^2 + d^2/4 \approx x^2$, and the denominator becomes
$x^3$:

$$\mathbf{E} \approx -\hat{\mathbf{y}}\ \frac{q\ d}{4\pi\epsilon\ x^3} = -\hat{\mathbf{y}}\ \frac{p}{4\pi\epsilon\ x^3}, \qquad p = q\ d$$

The product $p = qd$ is the **dipole moment**, in coulomb-meters, and it
is all the far field remembers about the pair: halving $d$ and doubling $q$
gives the same field. The field falls off one power of distance faster than a
single charge's, because from far away the two charges almost cancel. Their
net charge is zero, and only their slight separation leaves a field at all.
A water molecule is a dipole, and so is any
neutral object that an applied field has pulled slightly apart. In the widget's dipole, $q = 2\ \mu\text{C}$
and $d = 2$ m; at $x = 3$ m the exact result gives 1.14 kV/m.
::::

::::{frame} Three Densities Describe Spread-Out Charge
:class: compare

:::{step} A **line charge density** $\rho_\ell$, in C/m, describes charge spread along a wire.
<img src="../../viz/img/L18-density-line.svg"
     alt="A curved line of charge with one short element of length d l marked, which holds the charge dQ">

$$\class{q1}{dQ} = \rho_\ell\ d\ell$$
:::
:::{step} A **surface charge density** $\rho_s$, in C/m², describes charge spread over a plate.
<img src="../../viz/img/L18-density-surface.svg"
     alt="A flat sheet of charge with one small patch of area ds marked, which holds the charge dQ">

$$\class{q1}{dQ} = \rho_s\ ds$$
:::
:::{step} A **volume charge density** $\rho_v$, in C/m³, describes charge spread through a region.
<img src="../../viz/img/L18-density-volume.svg"
     alt="A region of charge with one small cube of volume dv marked, which holds the charge dQ">

$$\class{q1}{dQ} = \rho_v\ dv$$
:::
:::{takeaway}
With a subscript, $\rho$ is a charge density. With no subscript, $\rho$ is the cylindrical coordinate: the distance from the $z$ axis.
:::

Real charge is made of electrons and nuclei, far too many to sum one at a
time. A wire, a plate, or a cloud of charge looks continuous at any scale we
care about, and we describe it by a **charge density**: charge per unit
length along a wire, per unit area on a surface, or per unit volume through a
region. A small element of the distribution, of length $d\ell$, area $ds$, or
volume $dv$, holds the charge $dQ$ in the last column of the table. Lesson 17's
differential elements supply $d\ell$, $ds$, and $dv$ in whichever coordinate
system fits the shape: $ds = \rho'\ d\rho'\ d\phi'$ on a disk, for example, or
$dv = r'^2 \sin\theta'\ dr'\ d\theta'\ d\phi'$ in a sphere.

| Charge spread along | Density | Units | Charge in an element |
| :-- | :-- | :-- | :-- |
| a line | $\rho_\ell$ | C/m | $dQ = \rho_\ell\ d\ell$ |
| a surface | $\rho_s$ | C/m² | $dQ = \rho_s\ ds$ |
| a volume | $\rho_v$ | C/m³ | $dQ = \rho_v\ dv$ |

The letter $\rho$ now has three jobs, and the subscript or the prime tells
them apart. With a subscript, $\rho_\ell$, $\rho_s$, and $\rho_v$ are charge
densities. With no subscript, $\rho$ is the cylindrical coordinate of the
field point, its distance from the $z$ axis, and $\rho'$ is the same
coordinate of a source point. A product such as $\rho_\ell\ \rho$ is a line
density times a distance.
::::

::::{frame} A Continuous Distribution Turns the Sum into an Integral
:class: figure-first

:::{present}
<img src="../../viz/img/L18-sum-to-integral.svg"
     alt="On the left, several point charges, the vector from each one to a field point, and the field E there. On the right, a continuous region of charge, one element dQ inside it, the vector from the element to the field point, and the element's field dE."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each element is small enough to be a point charge $dQ$ at $\mathbf{r}'$, so it contributes a point-charge field.
$$\class{q2}{d\mathbf{E}} = \frac{dQ\ \class{q1}{(\mathbf{r} - \mathbf{r}')}}{4\pi\epsilon\ |\mathbf{r} - \mathbf{r}'|^3}$$
:::
:::{step} Superposition adds the contributions, and as the elements shrink, the sum becomes an integral.
:class: result
$$\mathbf{E}(\mathbf{r}) = \int \frac{(\mathbf{r} - \mathbf{r}')\ dQ}{4\pi\epsilon\ |\mathbf{r} - \mathbf{r}'|^3}$$
:::
:::{step} The integration variables are the primed source coordinates. The field point stays fixed.
:::
:::{takeaway}
Every problem takes three steps: draw the picture and choose coordinates; write $dQ$ and $\mathbf{R} = \mathbf{r} - \mathbf{r}'$; use symmetry, then integrate each component.
:::

Each element of a distribution is small enough to be a point charge, so it
contributes the point-charge field $d\mathbf{E}$, with $dQ$ in place of $Q$
and the element's position as the source point $\mathbf{r}'$. Superposition
adds the contributions, and as the elements shrink, the sum becomes an
integral over the distribution. The figure sets the two side by side: the
sum over point charges on the left, and one element of a continuous
distribution on the right. Every problem in this lesson and the next follows
the same three steps:

1. Draw the picture and choose coordinates.
2. Write $dQ$ and $\mathbf{R} = \mathbf{r} - \mathbf{r}'$.
3. Use symmetry, then integrate each component.

First, draw the charge and the field point and pick the coordinate system
that matches the shape. Second, write $dQ$ from the table of densities and
write the vector $\mathbf{R}$ from the element to the field point. Third,
look for components that cancel by symmetry, and integrate the ones that do
not, one scalar integral per component. The integration variables are always
the primed source coordinates; the field point stays fixed.
::::

::::{frame} A Finite Line Charge: Set Up
:class: big-figure

:::{present}
<img src="../../viz/img/L18-line-charge.svg"
     alt="A line of charge along the z axis from minus L/2 to L/2. An element dQ at height z prime, the vector R from it to a field point a distance rho from the line, and its field dE there. The mirror element at minus z prime gives a field with the same rho component and the opposite z component. The angle alpha at the field point lies between the rho axis and R."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The line lies on the $z$ axis, so we use cylindrical coordinates. An element of length $dz'$ holds the charge $dQ$.
$$dQ = \rho_\ell\ dz'$$
:::
:::{step} The vector $\class{q1}{\mathbf{R}}$ runs from the element at $z'\ \hat{\mathbf{z}}$ to the field point at $\rho\ \hat{\boldsymbol{\rho}}$.
$$\class{q1}{\mathbf{R}} = \rho\ \hat{\boldsymbol{\rho}} - z'\ \hat{\mathbf{z}}, \qquad R = \sqrt{\rho^2 + z'^2}$$
:::
:::{step} The element contributes the point-charge field $\class{q2}{d\mathbf{E}}$.
$$\class{q2}{d\mathbf{E}} = \frac{\rho_\ell\ dz'\left(\rho\ \hat{\boldsymbol{\rho}} - z'\ \hat{\mathbf{z}}\right)}{4\pi\epsilon\left(\rho^2 + z'^2\right)^{3/2}}$$
:::
:::{step} The mirror element at $-z'$ gives the opposite $z$ component, so we expect a field along $\hat{\boldsymbol{\rho}}$ alone.
:class: result
:::

A straight line of uniform charge density $\rho_\ell$ runs along the $z$ axis
from $-L/2$ to $L/2$. We want the field at a distance $\rho$ from the line,
in the plane $z = 0$ that bisects it. The shape is a cylinder's, so we use
cylindrical coordinates. The element at height $z'$ has length $dz'$ and
charge $dQ = \rho_\ell\ dz'$. The field point is
$\mathbf{r} = \rho\ \hat{\boldsymbol{\rho}}$ and the element is at
$\mathbf{r}' = z'\ \hat{\mathbf{z}}$, so the vector from the element to the
field point is $\mathbf{R} = \rho\ \hat{\boldsymbol{\rho}} - z'\ \hat{\mathbf{z}}$.
Putting $dQ$ and $\mathbf{R}$ into the point-charge field gives the element's
contribution $d\mathbf{E}$, which has a $\hat{\boldsymbol{\rho}}$ part and a
$\hat{\mathbf{z}}$ part.
The figure shows the element at $z'$ and, dashed, its mirror image at $-z'$. Their
fields have the same $\rho$ component and opposite $z$ components, which
predicts the answer before we integrate: the field points straight out from
the line.
::::

::::{frame} The Radial Components Add
:class: chain

:::{step} We integrate the $\hat{\boldsymbol{\rho}}$ component of $d\mathbf{E}$ over the line. The field point does not move, so $\rho$ comes outside.
$$E_\rho = \frac{\rho_\ell\ \rho}{4\pi\epsilon}\int_{-L/2}^{L/2} \frac{dz'}{\left(\rho^2 + z'^2\right)^{3/2}}$$
:::
:::{step} We substitute $z' = \rho\tan\alpha$, with $\alpha$ the angle between the $\rho$ axis and $\mathbf{R}$. The integrand becomes $\cos\alpha\ d\alpha/\rho^2$.
$$\int \frac{dz'}{\left(\rho^2 + z'^2\right)^{3/2}} = \frac{\sin\alpha}{\rho^2} = \frac{z'}{\rho^2\sqrt{\rho^2 + z'^2}}$$
:::
:::{step} The limits $\pm L/2$ give equal and opposite values, and one factor of $\rho$ cancels.
:class: result
$$\begin{aligned} E_\rho &= \frac{\rho_\ell\ \rho}{4\pi\epsilon}\left[\frac{z'}{\rho^2\sqrt{\rho^2 + z'^2}}\right]_{-L/2}^{L/2} \\ &= \frac{\rho_\ell\ L}{4\pi\epsilon\ \rho\sqrt{\rho^2 + L^2/4}} \end{aligned}$$
:::

The $\hat{\boldsymbol{\rho}}$ component of $d\mathbf{E}$ is
$\rho_\ell\ \rho\ dz'/4\pi\epsilon(\rho^2 + z'^2)^{3/2}$. The field point does
not move during the integration, so $\hat{\boldsymbol{\rho}}$ is a constant
vector here and comes outside the integral along with $\rho$. The integral
yields to the substitution $z' = \rho\tan\alpha$, where $\alpha$ is the angle
at the field point between the $\rho$ axis and $\mathbf{R}$, marked in the
set-up figure. Then
$dz' = \rho\sec^2\alpha\ d\alpha$ and
$\rho^2 + z'^2 = \rho^2\sec^2\alpha$, so the integrand becomes
$\rho\sec^2\alpha / \rho^3\sec^3\alpha = \cos\alpha/\rho^2$, whose integral
is $\sin\alpha/\rho^2$. The triangle with legs $\rho$ and $z'$ gives
$\sin\alpha = z'/\sqrt{\rho^2 + z'^2}$, which returns us to $z'$. The limits
$\pm L/2$ give equal and opposite values, so the bracket is twice the upper
value, and one factor of $\rho$ cancels.
::::

::::{frame} The Axial Components Cancel
:class: chain

:::{step} The $\hat{\mathbf{z}}$ component of $d\mathbf{E}$ carries the $-z'\ \hat{\mathbf{z}}$ part of $\mathbf{R}$, so its integrand is odd in $z'$.
$$E_z = -\frac{\rho_\ell}{4\pi\epsilon}\int_{-L/2}^{L/2} \frac{z'\ dz'}{\left(\rho^2 + z'^2\right)^{3/2}}$$
:::
:::{step} With $u = \rho^2 + z'^2$ and $du = 2z'\ dz'$, the antiderivative takes the same value at both limits.
$$E_z = \frac{\rho_\ell}{4\pi\epsilon}\left[\frac{1}{\sqrt{\rho^2 + z'^2}}\right]_{-L/2}^{L/2} = 0$$
:::
:::{step} Only the radial component remains, which gives the field of the finite line on its bisecting plane.
:class: result
$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell\ L}{4\pi\epsilon\ \rho\sqrt{\rho^2 + L^2/4}}$$
:::
:::{takeaway}
The integral confirms what the mirror element predicted: on the bisecting plane, the field of a uniform line points straight away from the line.
:::

The $\hat{\mathbf{z}}$ component of $d\mathbf{E}$ carries the
$-z'\ \hat{\mathbf{z}}$ part of $\mathbf{R}$. Its integrand is odd in $z'$,
and the substitution $u = \rho^2 + z'^2$, $du = 2z'\ dz'$, gives the
antiderivative $-1/\sqrt{\rho^2 + z'^2}$. That function takes the same value
at $z' = L/2$ and at $z' = -L/2$, so the bracket is zero. The integral
confirms what the mirror-image argument predicted: the field of a symmetric
line, on its bisecting plane, points straight away from the line.
::::

::::{frame} Two Limits Check the Result
:class: compare

:::{step} Far from the line, $\rho \gg L$, the line acts as a point charge $Q = \rho_\ell L$.
<img src="../../viz/img/L18-limit-far.svg"
     alt="A short line of charge of length L and a field point far from it, at a distance rho, where the field E points away from the line">

$$\class{q1}{\mathbf{E} \approx \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell\ L}{4\pi\epsilon\ \rho^2}}$$
:::
:::{step} Close to a long line, $L \gg \rho$, the square root is nearly $L/2$. This is the **infinite line charge**.
<img src="../../viz/img/L18-limit-near.svg"
     alt="A long line of charge that runs past the top and bottom of the picture and a field point close to it, at a distance rho. The field E points straight out from the line and is the same at every height.">

$$\class{q2}{\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\ \rho}}$$
:::
:::{step} The exact field runs from one limit to the other.
<img src="../../viz/img/L18-limit-plot.svg"
     alt="The field of the finite line against rho over L on logarithmic axes. For small rho the curve follows a line of slope minus 1, the infinite-line limit. For large rho it follows a line of slope minus 2, the point-charge limit.">
:::
:::{takeaway}
A long line's field falls as $1/\rho$. A centered line 20 times longer than $\rho$ is 0.5% below the infinite-line result.
:::

We check the result in two limits. Far from the line, for $\rho \gg L$,
$\sqrt{\rho^2 + L^2/4} \approx \rho$, and the field becomes
$\rho_\ell L/4\pi\epsilon\rho^2$. The total charge is $Q = \rho_\ell L$, so
this is the field of a point charge $Q$, as it must be from far away.

Close to a long line, or far from its ends, $\rho^2$ is negligible beside
$L^2/4$, and the square root becomes $L/2$. The length cancels, and the field
no longer depends on it:

$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\ \rho}$$

This is the field of an **infinite line charge**, and
it falls off only as $1/\rho$: moving away from a long line, you see more of
it, which partly makes up for the distance. A real line counts as infinite
when the field point is much closer to it than to either end. For example, a
centered line 20 times longer than $\rho$ gives a field 0.5% below this
result. The third figure plots the exact field against $\rho/L$ on
logarithmic axes, where a power law is a straight line: the curve follows
the $1/\rho$ line close to the line charge and bends onto the $1/\rho^2$ line
far from it. The coaxial cable of Module 1 is the practical case, and Lesson 20
finds this same field in one line, with Gauss's law.
::::

::::{frame} Example Problem: The Field on the Axis of a Line Charge
:::{present}
A uniform line charge $\rho_\ell = 5\ \text{nC/m}$ lies on the $z$ axis from $z = 0$ to $z = 2\ \text{m}$ in free space.

- Find $\mathbf{E}$ at the point $(0, 0, 3)\ \text{m}$, on the axis beyond the line's upper end.
:::

:::{admonition} Example problem — solution
:class: tip
We follow the lesson's three steps. The line and the field point both lie on
the $z$ axis, so the geometry is one dimensional. The element at height $z'$
has charge $dQ = \rho_\ell\ dz'$. The field point is
$\mathbf{r} = z\ \hat{\mathbf{z}}$ with $z = 3\ \text{m}$, and the element is
at $\mathbf{r}' = z'\ \hat{\mathbf{z}}$, so

$$\mathbf{R} = \mathbf{r} - \mathbf{r}' = (z - z')\ \hat{\mathbf{z}}, \qquad R = z - z'$$

$R$ is positive for every element, because the field point is above the whole
line. $\mathbf{R}$ has only a $z$ component, so the field does too, and we
have one integral to evaluate. We substitute $u = z - z'$, $du = -dz'$. The
antiderivative of $du/u^2$ is $-1/u$, and the two minus signs cancel:

$$\begin{aligned} E_z &= \int_0^L \frac{\rho_\ell\ (z - z')\ dz'}{4\pi\epsilon_0\ (z - z')^3} \\ &= \frac{\rho_\ell}{4\pi\epsilon_0}\int_0^L \frac{dz'}{(z - z')^2} \\ &= \frac{\rho_\ell}{4\pi\epsilon_0}\left[\frac{1}{z - z'}\right]_0^L \\ &= \frac{\rho_\ell}{4\pi\epsilon_0}\left(\frac{1}{z - L} - \frac{1}{z}\right) \end{aligned}$$

With $L = 2\ \text{m}$ and $z = 3\ \text{m}$, the constant and the field are

$$\begin{aligned} \frac{\rho_\ell}{4\pi\epsilon_0} &= \frac{5 \times 10^{-9}}{4\pi(8.854 \times 10^{-12})} = 44.94\ \text{V} \\ \mathbf{E} &= \hat{\mathbf{z}}\ (44.94\ \text{V})\left(\frac{1}{1\ \text{m}} - \frac{1}{3\ \text{m}}\right) = 29.96\ \hat{\mathbf{z}}\ \text{V/m} \end{aligned}$$

The field points away from the positive line charge. We can check the size
against a point charge. The line holds $Q = \rho_\ell L = 10\ \text{nC}$, and
all of that charge at the line's center, 2 m from the field point, would give

$$E = \frac{Q}{4\pi\epsilon_0 (2\ \text{m})^2} = 22.47\ \text{V/m}$$

The line's field is larger because the field of each element falls as
$1/R^2$, so the half of the line nearer the field point raises the field by
more than the farther half lowers it.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| $\mathbf{R} = \mathbf{r} - \mathbf{r}'$ | Vector from the source point to the field point | prime marks the source |
| Coulomb's law | Force between two point charges | $\mathbf{F} = \dfrac{Q_1 Q_2\ \mathbf{R}}{4\pi\epsilon R^3}$ |
| $\epsilon_0$ | Permittivity of free space | $8.854 \times 10^{-12}$ F/m; $1/4\pi\epsilon_0 = 8.988 \times 10^9$ |
| Superposition | Forces and fields from many charges add as vectors | add components, not magnitudes |
| Electric field | Force per unit test charge, in V/m | $\mathbf{E} = \dfrac{Q\ \mathbf{R}}{4\pi\epsilon R^3}$; $\mathbf{F} = q\mathbf{E}$ |
| Dipole | Charges $\pm q$ a distance $d$ apart; moment $p = qd$ | far field $\propto p/r^3$ |
| Charge densities | $\rho_\ell$, $\rho_s$, $\rho_v$ | $dQ = \rho_\ell\ d\ell$, $\rho_s\ ds$, $\rho_v\ dv$ |
| Direct integration | Each $dQ$ is a point charge; integrate | $\mathbf{E} = \displaystyle\int \frac{\mathbf{R}\ dQ}{4\pi\epsilon R^3}$ |
| Finite line, bisecting plane | Length $L$, distance $\rho$ | $\dfrac{\rho_\ell L}{4\pi\epsilon\rho\sqrt{\rho^2 + L^2/4}}\ \hat{\boldsymbol{\rho}}$ |
| Infinite line | $L \gg \rho$ | $\dfrac{\rho_\ell}{2\pi\epsilon\rho}\ \hat{\boldsymbol{\rho}}$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L18_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L18_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 19**: the same three steps for a ring, a disk, an infinite sheet, and a sphere.
- **Lesson 20**: Gauss's law finds the most symmetric of these fields without an integral.
:::

Today we started from one experimental law and built the field of any
collection of charges: a sum for point charges, and an integral for a
distribution. Lesson 19 applies the integral to the shapes that matter most:
a ring, a disk, an infinite sheet of charge, and a sphere. Some of those
integrals take real work, and for the most symmetric shapes, Lesson 20 shows
a shortcut, Gauss's law, that reaches the same answers with almost no
integration.

Before Lesson 19, review section 5.4 of Ellingson, *Electromagnetics*, Vol. 1,
and review the differential elements of area and volume in cylindrical and
spherical coordinates from Lesson 17.
::::
