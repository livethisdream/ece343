---
frame_view: true
---

# L24 - Electric Boundary Conditions

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Electric Boundary Conditions</h1>

<div class="title-rule"></div>

Today we find what the electric field must do where one material meets another.

Module 2: Electrostatics · Lesson 24

<div class="title-hero"><img src="../../viz/img/L24-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'; counter-reset: lo 3">
  <li>I can apply the electric field boundary conditions to calculate electric fields on both sides of a material boundary.</li>
</ol>

:::{depth}
Every field we have computed so far lived in one uniform material. Real
devices are built from several: a capacitor holds a dielectric between two
metal plates, a coaxial cable wraps polyethylene around copper, and a circuit
board stacks fiberglass between copper planes. At each surface where two
materials meet, the field changes abruptly, but not arbitrarily. Today we apply
the two laws of electrostatics to a thin loop and a thin box that straddle the
boundary, and they hand us two **boundary conditions**: one on the component of
the field along the boundary, and one on the component across it. With those
two conditions we can find the field on one side from the field on the other,
predict how field lines bend at a dielectric, and find the charge on the
surface of a conductor from the field next to it.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 20: Gauss's law**, for any closed surface $S$

$$\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{enc}$$

**Lesson 22: the loop law**, for any closed path $C$

$$\oint_C \mathbf{E}\cdot d\mathbf{l} = 0$$

- Inside a material, $\mathbf{D} = \epsilon\mathbf{E}$.
:::

Lesson 20 introduced **Gauss's law**: the flux of the electric flux density
$\mathbf{D}$ out of any closed surface $S$ equals the free charge enclosed by
it. **Free charge** is charge that we place on a material or that moves
through a conductor; the bound charge of a dielectric's own molecules is
already counted in its permittivity $\epsilon$, so it never appears in
$Q_\text{enc}$ or, today, in $\rho_s$. Lesson 22 showed that the static electric field is the gradient of a
potential, $\mathbf{E} = -\nabla V$, so its integral around any closed path $C$
is zero: walking around a loop and returning to the start, the potential
returns to where it began. This is Kirchhoff's voltage law in field form.
Inside a material, the two fields are tied together by the permittivity,
$\mathbf{D} = \epsilon\mathbf{E}$. Today we apply both integral laws to
surfaces and paths so small that they see only the boundary, and nothing else.
::::

::::{frame} Tangential and Normal Components
:::{present}
<img src="../../viz/img/L24-components.svg"
     alt="A flat boundary between region 1, with permittivity epsilon 1, above and region 2, with permittivity epsilon 2, below. The unit normal n hat points up from the boundary and the unit tangent t hat points along it. The field E1 above and the field E2 below are each drawn with a component along the boundary and a component along the normal."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Two materials meet at a flat boundary. The unit normal $\hat{\mathbf{n}}$ points from region 2 into region 1, and $\hat{\mathbf{t}}$ lies along the boundary.
:::
:::{step} The **tangential** component of a field is its part along the boundary: $\class{q1}{E_{t1}}$ in region 1 and $\class{q1}{E_{t2}}$ in region 2.
:::
:::{step} The **normal** component is its part along $\hat{\mathbf{n}}$: $\class{q2}{E_{n1}}$ in region 1 and $\class{q2}{E_{n2}}$ in region 2.
:class: result
:::
:::{takeaway}
Today we find one condition on the tangential components and one on the normal components. Together they give the field on one side from the field on the other.
:::

Two materials with permittivities $\epsilon_1$ and $\epsilon_2$ meet at a flat
boundary. We define a unit normal $\hat{\mathbf{n}}$ that points from region 2
into region 1, and a unit tangent $\hat{\mathbf{t}}$ along the boundary. Any
field splits into a **tangential** component along $\hat{\mathbf{t}}$ and a
**normal** component along $\hat{\mathbf{n}}$: in region 1 these are $E_{t1}$
and $E_{n1}$, and in region 2, $E_{t2}$ and $E_{n2}$. The flux density
$\mathbf{D}$ splits the same way, into $D_{t1}$, $D_{n1}$, $D_{t2}$, and
$D_{n2}$. Every figure today draws a tangential component in purple and a
normal component in teal. The two components together are the whole field, so
one condition on each is enough to carry the field across the boundary.
::::

::::{frame} A Thin Loop
:class: math-under

:::{present}
<img src="../../viz/img/L24-loop.svg"
     alt="A rectangular path a, b, c, d of width W and height h straddles the boundary, with side a b in region 1 and side c d in region 2. Arrows on the sides show the direction of travel. The tangential component E t1 is drawn beside side a b and the tangential component E t2 beside side c d, both pointing along t hat."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 22 found $\nabla\times\mathbf{E} = 0$, and Stokes' theorem from Lesson 17 makes the integral of $\mathbf{E}$ around any closed path zero.
$$\oint_C \mathbf{E}\cdot d\mathbf{l} = 0$$
:::
:::{step} We take the path $a \to b \to c \to d \to a$ across the boundary, short enough that the field is uniform along each long side.
:::
:::{step} Side $ab$ runs along $\hat{\mathbf{t}}$ in region 1, and side $cd$ runs back along $-\hat{\mathbf{t}}$ in region 2.
$$\int_a^b = \class{q1}{E_{t1}}\ W, \qquad \int_c^d = -\class{q1}{E_{t2}}\ W$$
:::
:::{step} We shrink the height $h$ to zero. The field on the two short sides is finite, so their integrals vanish.
:class: result
:::

To relate the tangential components, we use the loop law. Lesson 22 found
that the static field has zero curl, and Stokes' theorem from Lesson 17 turns
that into a statement about any closed path $C$: the integral of
$\mathbf{E}$ around it is zero. We take the rectangular path
$a \to b \to c \to d \to a$, with its long sides of length $W$ parallel to the
boundary, one in each region, and its short sides of height $h$ crossing it.
We make $W$ small enough that the field is uniform along each long side, and
then shrink $h$ toward zero, so that the long sides sit just above and just
below the boundary.

We split the closed path into its four sides:

$$\oint_C \mathbf{E}\cdot d\mathbf{l} = \int_a^b + \int_b^c + \int_c^d + \int_d^a = 0$$

Along side $ab$ the path runs in the $+\hat{\mathbf{t}}$ direction through
region 1, so $d\mathbf{l} = \hat{\mathbf{t}}\ dl$, and the dot product picks
out the tangential component $E_{t1}$, in purple beside that side. It is
constant along the side, so the integral is $E_{t1}$ times the length $W$.
Along side $cd$ the path runs back in the $-\hat{\mathbf{t}}$ direction
through region 2, which gives $-E_{t2} W$:

$$\begin{aligned} \int_a^b \mathbf{E}_1\cdot\hat{\mathbf{t}}\ dl &= E_{t1} W \\ \int_c^d \mathbf{E}_2\cdot\left(-\hat{\mathbf{t}}\right) dl &= -E_{t2} W \end{aligned}$$
 The two short sides each have
length $h$, and the field on them is finite, so their integrals are at most
the field times $h$ and vanish as $h \to 0$.
::::

::::{frame} Tangential E Is Continuous
:class: chain

:::{step} Only the two long sides are left, and they must still add to zero, because the loop law holds for every closed path.
$$E_{t1} W - E_{t2} W = 0$$
:::
:::{step} We divide by $W$, which gives the **tangential boundary condition**.
:class: result
$$E_{t1} = E_{t2}$$
:::
:::{step} The cross product with the normal keeps only the tangential part of a vector, so it states the same condition for any orientation.
$$\hat{\mathbf{n}}\times\left(\mathbf{E}_1 - \mathbf{E}_2\right) = 0$$
:::
:::{step} On each side $\mathbf{D} = \epsilon\mathbf{E}$, so the tangential components of $\mathbf{D}$ differ by the ratio of the permittivities.
$$\frac{D_{t1}}{\epsilon_1} = \frac{D_{t2}}{\epsilon_2}$$
:::
:::{takeaway}
The derivation did not use the materials or any charge on the boundary, so tangential $\mathbf{E}$ is continuous across every boundary in electrostatics.
:::

What is left of the loop integral is the two long sides, and they must still
sum to zero, because the loop law holds for every closed path. Dividing by
$W$ gives the **tangential boundary condition**: the
component of $\mathbf{E}$ along the boundary is the same on both sides. The
cross product with the normal is the same statement written for any
orientation, since $\hat{\mathbf{n}}\times\mathbf{E}$ keeps only the
tangential part of $\mathbf{E}$. Nothing in the derivation depended on the
materials or on any charge sitting on the boundary, so the condition holds at
every boundary in electrostatics. The flux density does not share it. Because
$\mathbf{D} = \epsilon\mathbf{E}$ on each side, the tangential components of
$\mathbf{D}$ differ by the ratio of the permittivities.
::::

::::{frame} A Thin Pillbox
:class: math-under

:::{present}
<img src="../../viz/img/L24-pillbox.svg"
     alt="A short cylinder of height h with flat faces of area delta A, one in each region, straddles the boundary, which carries positive surface charge rho s. The outward normal of the top face is n hat and of the bottom face is minus n hat. The normal component D n1 leaves through the top face and the normal component D n2 enters through the bottom face."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Gauss's law from Lesson 20 holds for any closed surface $S$.
$$\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{enc}$$
:::
:::{step} We take a short cylinder, a **pillbox**, with one face of area $\Delta A$ in each region. The boundary carries a **surface charge density** $\rho_s$.
:::
:::{step} The outward normal is $\hat{\mathbf{n}}$ on the top face and $-\hat{\mathbf{n}}$ on the bottom face.
$$\int_\text{top} = \class{q2}{D_{n1}}\ \Delta A, \qquad \int_\text{bottom} = -\class{q2}{D_{n2}}\ \Delta A$$
:::
:::{step} We shrink the height $h$ to zero. The side then carries no flux, and the box holds only the charge on the boundary.
:class: result
:::

To relate the normal components, we apply Gauss's law from Lesson 20 to a
closed surface that straddles the boundary: a short cylinder, or **pillbox**,
whose two flat faces of area $\Delta A$ lie parallel to the boundary, one in
each region. The boundary may carry a **surface charge density** $\rho_s$, in
C/m², which the figure draws as plus signs. We make
$\Delta A$ small enough that $\mathbf{D}$ is uniform over each face and
$\rho_s$ is uniform over the patch of boundary inside the box, and then shrink
the height $h$ toward zero.

The closed surface has three parts:

$$\oint_S \mathbf{D}\cdot d\mathbf{s} = \int_\text{top} + \int_\text{bottom} + \int_\text{side} = Q_\text{enc}$$

On the top face, in region 1, the outward
normal is $\hat{\mathbf{n}}$, so $d\mathbf{s} = \hat{\mathbf{n}}\ ds$ and the
flux is the normal component $D_{n1}$, in teal, times the area. On the bottom
face, in region 2, the outward normal points the other way,
$-\hat{\mathbf{n}}$, so the
flux is $-D_{n2}\ \Delta A$:

$$\begin{aligned} \int_\text{top} \mathbf{D}_1\cdot\hat{\mathbf{n}}\ ds &= D_{n1}\ \Delta A \\ \int_\text{bottom} \mathbf{D}_2\cdot\left(-\hat{\mathbf{n}}\right) ds &= -D_{n2}\ \Delta A \end{aligned}$$

The curved side has area $2\pi r h$ for a pillbox
of radius $r$, which vanishes as $h \to 0$, and so does its flux. The charge
inside is the surface charge on the enclosed patch, $\rho_s\ \Delta A$. Any
volume charge density $\rho_v$ near the boundary contributes
$\rho_v\ \Delta A\ h$, which also vanishes as $h \to 0$; only a true surface
charge survives the limit.
::::

::::{frame} Normal D Jumps at Surface Charge
:class: chain

:::{step} The flux through the two faces equals the charge on the patch of boundary inside the box.
$$D_{n1}\ \Delta A - D_{n2}\ \Delta A = \rho_s\ \Delta A$$
:::
:::{step} We divide by $\Delta A$, which gives the **normal boundary condition**.
:class: result
$$D_{n1} - D_{n2} = \rho_s$$
:::
:::{step} The dot product with the normal keeps only the normal part of a vector, so it states the same condition for any orientation.
$$\hat{\mathbf{n}}\cdot\left(\mathbf{D}_1 - \mathbf{D}_2\right) = \rho_s$$
:::
:::{step} Two dielectrics hold no free charge on their boundary, so $\rho_s = 0$ and normal $\mathbf{D}$ is continuous.
$$\epsilon_1 E_{n1} = \epsilon_2 E_{n2}$$
:::
:::{takeaway}
Between two dielectrics, normal $\mathbf{E}$ is smaller in the material with the larger permittivity, by the ratio $\epsilon_1/\epsilon_2$.
:::

Collecting the terms and dividing by $\Delta A$ gives the **normal boundary
condition**: the normal component of $\mathbf{D}$ jumps by the surface charge
density. The sign matters: $\hat{\mathbf{n}}$ points from region 2 into
region 1, and the jump is region 1 minus region 2. At a boundary between two
ordinary dielectrics there is no free charge to sit on the surface, so
$\rho_s = 0$ and the normal component of $\mathbf{D}$ is continuous. Writing
$\mathbf{D} = \epsilon\mathbf{E}$ on each side shows that the normal
component of $\mathbf{E}$ is then discontinuous: it is smaller in the material
with the larger permittivity, by the ratio $\epsilon_1/\epsilon_2$.
::::

::::{frame} Both Conditions
:class: compare

:::{step} The loop law makes the tangential component of $\mathbf{E}$ the same on both sides.
<img src="../../viz/img/L24-both-t.svg"
     alt="The field E2 arrives at a point on the boundary from region 2 and the field E1 leaves it into region 1, at a steeper angle. Purple arrows mark their components along the boundary, which have the same length.">

$$\class{q1}{E_{t1}} = \class{q1}{E_{t2}}$$
:::
:::{step} Gauss's law makes the normal component of $\mathbf{D}$ step by the surface charge. Here $\rho_s = 0$.
:class: result
<img src="../../viz/img/L24-both-n.svg"
     alt="The flux density D2 arrives at a point on the boundary from region 2 and the flux density D1 leaves it into region 1, at a steeper angle. Teal arrows mark their components along the normal, which have the same length.">

$$\class{q2}{D_{n1}} - \class{q2}{D_{n2}} = \rho_s$$
:::
:::{takeaway}
A field has only a tangential part and a normal part, so these two conditions give the whole field on one side from the field on the other.
:::

The two conditions and their versions for the other field are

| | Tangential | Normal |
| :-- | :-- | :-- |
| $\mathbf{E}$ | $E_{t1} = E_{t2}$ | $\epsilon_1 E_{n1} - \epsilon_2 E_{n2} = \rho_s$ |
| $\mathbf{D}$ | $\frac{D_{t1}}{\epsilon_1} = \frac{D_{t2}}{\epsilon_2}$ | $D_{n1} - D_{n2} = \rho_s$ |

Each column says the same thing twice, once for each field, because
$\mathbf{D} = \epsilon\mathbf{E}$. The tangential condition came from the loop
law and the normal condition from Gauss's law, so between them they carry all
of electrostatics to the boundary. Given the field on one side, they fix both
components of the field on the other side, which is all there is: a field
has a tangential part and a normal part, and we now know how each crosses.
The two figures draw the same boundary, with $\epsilon_2 = 2\epsilon_1$ and no
surface charge. On the left, $\mathbf{E}_2$ and $\mathbf{E}_1$ have equal
tangential components, in purple, and different normal components. On the
right, $\mathbf{D}_2$ and $\mathbf{D}_1$ have equal normal components, in
teal, and different tangential components.
::::

::::{frame} How the Field Bends
:class: big-figure

:::{present}
<img src="../../viz/img/L24-bend.svg"
     alt="The field E1 arrives at the boundary from region 1 at the angle theta 1 from the normal, and the field E2 leaves into region 2 at the larger angle theta 2 from the normal. Each field is drawn with its tangential component, E t1 and E t2, which are equal, and its normal component, E n1 and E n2, where E n2 is half of E n1."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We measure each angle from the normal, so its tangent is the tangential component over the normal component.
$$\tan\theta_1 = \frac{\class{q1}{E_{t1}}}{\class{q2}{E_{n1}}}, \qquad \tan\theta_2 = \frac{\class{q1}{E_{t2}}}{\class{q2}{E_{n2}}}$$
:::
:::{step} We divide one by the other. The tangential components are equal, so they cancel.
$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\class{q2}{E_{n2}}}{\class{q2}{E_{n1}}}$$
:::
:::{step} With $\rho_s = 0$, the normal condition sets that ratio.
:class: result
$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\epsilon_1}{\epsilon_2}$$
:::
:::{takeaway}
Here $\epsilon_2 = 2\epsilon_1$, and the field bends from $30^\circ$ to $49.1^\circ$: it leans further from the normal in the larger permittivity.
:::

A field line that crosses the boundary changes direction. Let $\theta_1$ and
$\theta_2$ be the angles between the field and the normal on each side, so the
tangent of each angle is the tangential component over the normal component.
Dividing one by the other separates the two conditions:

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{E_{t1}}{E_{t2}} \cdot \frac{E_{n2}}{E_{n1}} = 1 \cdot \frac{\epsilon_1}{\epsilon_2}$$

The tangential
components cancel, because they are equal. The normal components leave the
ratio $E_{n2}/E_{n1}$, which the normal condition sets to
$\epsilon_1/\epsilon_2$ when there is no surface charge. So the tangents of
the angles stand in the ratio of the permittivities. In the material with the
larger permittivity the normal component is smaller while the tangential
component is unchanged, so the field there tilts toward the boundary. The
figure draws $\epsilon_2 = 2\epsilon_1$ with $\theta_1 = 30^\circ$: the purple
tangential legs are equal, the teal normal leg halves, and
$\theta_2 = \tan^{-1}(2\tan 30^\circ) = 49.1^\circ$.
::::

::::{frame} The Field at a Dielectric Boundary
:class: viz-frame

:::{present}
<iframe src="../../viz/dielectric-boundary.html"
        width="100%" height="489"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Electric field lines bending at the boundary between two dielectrics, with permittivities and the angle in region 1 set by sliders"
        data-autosize>
</iframe>
:::

The widget draws the field crossing from region 1, above, into region 2,
below, with no surface charge on the boundary. Set the two relative
permittivities and the angle $\theta_1$ from the normal; the bold arrows are
$\mathbf{E}_1$ and $\mathbf{E}_2$ at one point, drawn to scale, and the dashed
lines are their components, purple for the tangential and teal for the
normal, as in the last figure. Start at the default,
free space over $\epsilon_r = 4$: the tangential components match, the normal
component shrinks by four, and the field in region 2 leans out to $66.6^\circ$.
Turn on **Show D** and the normal components match instead. Set the two
permittivities equal and the field passes straight through. Then put the
larger permittivity on top and watch the field bend toward the normal as it
enters region 2.
::::

::::{frame} Worked Example: Free Space and a Dielectric
:::{present}
<img src="../../viz/img/L24-example.svg"
     alt="The boundary y equals zero, with free space above and a dielectric with relative permittivity 2 below. The field E2 arrives at the boundary with a tangential component of 5.83 volts per meter and a normal component of 4, and the field E1 leaves with the same tangential component and a normal component of 8."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Free space fills $y > 0$ and a dielectric with $\epsilon_r = 2$ fills $y < 0$. The boundary carries no free charge.
$$\mathbf{E}_2 = \hat{\mathbf{x}}3 + \hat{\mathbf{y}}4 + \hat{\mathbf{z}}5\ \text{V/m}$$
:::
:::{step} The normal is $\hat{\mathbf{y}}$, so the $x$ and $z$ components are tangential and cross unchanged.
$$\class{q1}{E_{1x}} = 3, \qquad \class{q1}{E_{1z}} = 5$$
:::
:::{step} The normal condition with $\rho_s = 0$ equates the $y$ components of $\mathbf{D}$.
$$\epsilon_0\ \class{q2}{E_{1y}} = 2\epsilon_0 \times 4 \ \Rightarrow\ \class{q2}{E_{1y}} = 8$$
:::
:::{step} The field in free space has the same tangential part and twice the normal part.
:class: result
$$\mathbf{E}_1 = \hat{\mathbf{x}}3 + \hat{\mathbf{y}}8 + \hat{\mathbf{z}}5\ \text{V/m}$$
:::

:::{admonition} Worked example — the field on the other side of a boundary
:class: tip
The plane $y = 0$ separates free space, region 1 at $y > 0$, from a dielectric
with $\epsilon_r = 2$, region 2 at $y < 0$. In the dielectric, next to the
boundary, $\mathbf{E}_2 = \hat{\mathbf{x}}3 + \hat{\mathbf{y}}4 +
\hat{\mathbf{z}}5$ V/m. There is no free charge on the boundary. Find
$\mathbf{E}_1$ and the angle each field makes with the normal.

Region 1 is on top, as in the figures, so the normal from region 2 into
region 1 is $\hat{\mathbf{n}} = \hat{\mathbf{y}}$, and the $y$ component of
each field is its normal component, and the $x$ and $z$ components together are
its tangential component. The tangential condition copies the tangential
components across: $E_{1x} = 3$ and $E_{1z} = 5$ V/m. The normal condition with
$\rho_s = 0$ equates the normal components of $\mathbf{D}$:

$$\epsilon_0 E_{1y} = 2\epsilon_0 E_{2y} = 2\epsilon_0 \times 4 \quad\Rightarrow\quad E_{1y} = 8\ \text{V/m}$$

so $\mathbf{E}_1 = \hat{\mathbf{x}}3 + \hat{\mathbf{y}}8 + \hat{\mathbf{z}}5$ V/m.
The tangential component has magnitude $\sqrt{3^2 + 5^2} = \sqrt{34} = 5.83$
V/m on both sides, so the angles from the normal are

$$\theta_1 = \tan^{-1}\frac{5.83}{8} = 36.1^\circ, \qquad \theta_2 = \tan^{-1}\frac{5.83}{4} = 55.6^\circ$$

As a check,

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{5.83/8}{5.83/4} = \frac{0.729}{1.458} = 0.500 = \frac{\epsilon_1}{\epsilon_2}$$

The field leans further from the normal in the
dielectric, the region with the larger permittivity. The figure draws both
fields to scale, in the plane that holds the normal and the tangential
component, with the values in V/m: the purple tangential legs are both
$5.83$, and the teal normal leg doubles from $4$ to $8$.
:::
::::

::::{frame} Example Problem: An Oblique Boundary
:::{present}
The plane $y = x$ separates air, region 1 at $y > x$, from a dielectric with $\epsilon_r = 3$, region 2. The boundary carries no free charge. Next to it in region 1, $\mathbf{E}_1 = \hat{\mathbf{x}}2 + \hat{\mathbf{y}}8$ V/m.

Find $\mathbf{E}_2$.

<img src="../../viz/img/L24-oblique.svg"
     alt="The x and y axes with the line y equals x drawn through the origin. Region 1, air, lies above and to the left of the line, and region 2, with relative permittivity 3, below and to the right. The field E1 starts at a point on the line and points up and slightly to the right, into region 1."
     style="max-width: 310px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
The boundary runs at an angle to the axes, so no single Cartesian component is
the normal one. We build the normal and tangential parts of $\mathbf{E}_1$
with the unit normal.

We start with the normal. The plane $y = x$ is the surface $y - x = 0$, and
the vector $-\hat{\mathbf{x}} + \hat{\mathbf{y}}$ is perpendicular to it and
points toward larger $y - x$, into region 1. Its length is $\sqrt{2}$, so

$$\hat{\mathbf{n}} = \frac{-\hat{\mathbf{x}} + \hat{\mathbf{y}}}{\sqrt{2}}$$

Next we split $\mathbf{E}_1$. The normal component is the dot product with
$\hat{\mathbf{n}}$, the normal part as a vector is $E_{n1}\hat{\mathbf{n}}$,
and the tangential part is what remains:

$$\begin{aligned} E_{n1} &= \mathbf{E}_1\cdot\hat{\mathbf{n}} = \frac{(2)(-1) + (8)(1)}{\sqrt{2}} = \frac{6}{\sqrt{2}} = 4.24\ \text{V/m} \\ \mathbf{E}_{n1} &= \frac{6}{\sqrt{2}}\cdot\frac{-\hat{\mathbf{x}} + \hat{\mathbf{y}}}{\sqrt{2}} = -\hat{\mathbf{x}}3 + \hat{\mathbf{y}}3\ \text{V/m} \\ \mathbf{E}_{t1} &= \mathbf{E}_1 - \mathbf{E}_{n1} = \hat{\mathbf{x}}5 + \hat{\mathbf{y}}5\ \text{V/m} \end{aligned}$$

The tangential part points along $\hat{\mathbf{x}} + \hat{\mathbf{y}}$, which
lies in the plane $y = x$.

Now we apply the two boundary conditions. Tangential $\mathbf{E}$ is
continuous, so $\mathbf{E}_{t2} = \hat{\mathbf{x}}5 + \hat{\mathbf{y}}5$ V/m.
With $\rho_s = 0$, normal $\mathbf{D}$ is continuous, and the two parts add to
give $\mathbf{E}_2$:

$$\begin{aligned} \epsilon_0 E_{n1} &= 3\epsilon_0 E_{n2} \\ E_{n2} &= \frac{E_{n1}}{3} \\ \mathbf{E}_{n2} &= \frac{-\hat{\mathbf{x}}3 + \hat{\mathbf{y}}3}{3} = -\hat{\mathbf{x}}1 + \hat{\mathbf{y}}1\ \text{V/m} \\ \mathbf{E}_2 &= \mathbf{E}_{t2} + \mathbf{E}_{n2} = \hat{\mathbf{x}}4 + \hat{\mathbf{y}}6\ \text{V/m} \end{aligned}$$

We can check the result with the angles from the normal. The tangential
magnitude is $\sqrt{5^2 + 5^2} = 7.07$ V/m on both sides, and the normal
magnitudes are $4.24$ and $1.41$ V/m:

$$\begin{aligned} \theta_1 &= \tan^{-1}\frac{7.07}{4.24} = 59.0^\circ \\ \theta_2 &= \tan^{-1}\frac{7.07}{1.41} = 78.7^\circ \\ \frac{\tan\theta_1}{\tan\theta_2} &= \frac{1.667}{5.00} = \frac{1}{3} = \frac{\epsilon_1}{\epsilon_2} \end{aligned}$$

The field makes a larger angle with the normal in the dielectric, and it is
weaker there: $\vert\mathbf{E}_2\vert = \sqrt{52} = 7.21$ V/m, compared with
$\vert\mathbf{E}_1\vert = \sqrt{68} = 8.25$ V/m.
:::
::::

::::{frame} No Field Inside a Conductor
:class: math-under

:::{present}
<img src="../../viz/img/L24-conductor.svg"
     alt="A conductor surrounded by a dielectric. Positive charge sits all around the conductor's surface, as the surface charge density rho s. Inside the conductor the field E is zero and the volume charge density rho v is zero."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A conductor is full of charges that are free to move, and any field inside it pushes them.
:::
:::{step} They move until their own field cancels the field inside. In the static state, $\mathbf{E} = 0$ everywhere in the conductor.
:::
:::{step} Then $\mathbf{D} = 0$ inside too, and the point form of Gauss's law from Lesson 21 gives the charge density there.
$$\rho_v = \nabla\cdot\mathbf{D} = 0$$
:::
:::{step} Any charge the conductor carries sits on its surface, as the surface charge density $\rho_s$.
:class: result
:::

A conductor is full of charges free to move. If any electric field existed
inside it, that field would push those charges, and they would keep moving
until their own field canceled it. The static state, the one electrostatics
describes, is reached when the field inside is zero everywhere. Then
$\mathbf{D} = 0$ inside too, and the differential form of Gauss's law from
Lesson 21 says the volume charge density there is $\nabla\cdot\mathbf{D} = 0$.
Any charge a conductor carries must therefore sit on its surface, as the
surface charge density $\rho_s$, which the figure draws as plus signs. This
is the fact that Lessons 19 and 20 took as given for a charged shell and for
the coaxial line.
::::

::::{frame} The Field Leaves Along the Normal
:class: math-under

:::{present}
<img src="../../viz/img/L24-surface.svg"
     alt="A conductor below a dielectric with permittivity epsilon 1. Positive surface charge rho s sits on the conductor's surface, the field E2 inside the conductor is zero, and the field E1 outside points straight away from the surface, along the unit normal n hat."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We make the conductor region 2, so $\mathbf{E}_2 = 0$ and $\mathbf{D}_2 = 0$.
:::
:::{step} Tangential $\mathbf{E}$ is continuous, so just outside the conductor $E_{t1} = E_{t2} = 0$.
:::
:::{step} With $D_{n2} = 0$, the normal condition gives the normal component just outside.
$$\class{q2}{D_{n1}} = \rho_s$$
:::
:::{step} The field just outside points along the normal, and the charge under it sets its strength.
:class: result
$$\class{q2}{\mathbf{E}_1} = \hat{\mathbf{n}}\ \frac{\rho_s}{\epsilon_1}$$
:::
:::{takeaway}
A field of $100\ \text{kV/m}$ next to a conductor in air means the surface carries $\rho_s = \epsilon_0 E = 0.885\ \mu\text{C/m}^2$.
:::

We apply both boundary conditions with the conductor as region 2. The
tangential condition says the tangential field just outside equals the
tangential field inside, which is zero. The normal condition, with
$\mathbf{D}_2 = 0$, says the normal flux density just outside equals the
surface charge density. So the field next to a conductor points straight away
from the surface, in teal in the figure, and its strength gives the charge
underneath it, or the
reverse. Positive charge sends the field outward; negative charge, inward. A
field of $100\ \text{kV/m}$ next to a conductor in air means the surface
carries $\rho_s = \epsilon_0 E = 8.854 \times 10^{-12} \times 10^5 =
0.885\ \mu\text{C/m}^2$. This one result is how Lesson 25 finds the field
inside a capacitor.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| $\hat{\mathbf{n}}$ | Unit normal, from region 2 into region 1 | |
| Tangential condition | From $\oint \mathbf{E}\cdot d\mathbf{l} = 0$ on a thin loop | $E_{t1} = E_{t2}$ |
| Normal condition | From Gauss's law on a thin pillbox | $D_{n1} - D_{n2} = \rho_s$ |
| Two dielectrics | No free surface charge | $\epsilon_1 E_{n1} = \epsilon_2 E_{n2}$ |
| Bending | Angle from the normal | $\frac{\tan\theta_1}{\tan\theta_2} = \frac{\epsilon_1}{\epsilon_2}$ |
| Conductor | No field inside; charge on the surface | $\mathbf{E} = \hat{\mathbf{n}}\ \rho_s/\epsilon$ outside |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L24_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L24_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 25**: capacitance. The conductor condition gives the field from the charge, and the field gives the voltage.
- We derive the coaxial $C'$ that Lesson 6 quoted.
:::

Today's two conditions finish the toolkit of electrostatics: Coulomb's law and
Gauss's law find the field from charges, the potential turns the field into
voltage, and the boundary conditions carry the field across materials and up
to conductors. Lesson 25 puts the pieces together to find the **capacitance**
of a pair of conductors from their geometry and the material between them. It
works the parallel-plate capacitor, then the coaxial line, which gives the
per-unit-length capacitance $C'$ that Lesson 6 used without derivation, and
finally a capacitor with two dielectric layers, where the normal condition
decides which layer breaks down first.

Before Lesson 25, read sections 5.23 and 5.24 of Ellingson, *Electromagnetics*,
Vol. 1.
::::
