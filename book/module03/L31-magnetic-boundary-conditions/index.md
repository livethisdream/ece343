---
frame_view: true
---

# L31 - Magnetic Boundary Conditions

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Magnetic Boundary Conditions</h1>

<div class="title-rule"></div>

Today we find what the magnetic field must do where one material meets another.

Module 3: Magnetostatics · Lesson 31

<div class="title-hero"><img src="../../viz/img/L31-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '7'; counter-reset: lo 3">
  <li>I can apply the magnetic field boundary conditions to calculate magnetic fields on both sides of a material boundary.</li>
</ol>

:::{depth}
Lesson 24 found the two conditions the electric field obeys at a material
boundary by applying the laws of electrostatics to a thin loop and a thin box.
Today we repeat that work for the magnetic field. The two laws of
magnetostatics, Ampere's law and Gauss's law for magnetism, give one condition
on the component of the field along the boundary and one on the component
across it. The results look like Lesson 24's with the permeability in place of
the permittivity, with one difference: a current that flows in a thin sheet on
the boundary makes the tangential field jump. With the two conditions we can
find the field on one side of a boundary from the field on the other, and see
why field lines in air meet iron almost along the normal.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 28: Gauss's law for magnetism**, for any closed surface $S$

$$\oint_S \mathbf{B}\cdot d\mathbf{s} = 0$$

**Lesson 29: Ampere's law**, for any closed path $C$

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$$

- Inside a material, $\mathbf{B} = \mu\mathbf{H}$.
:::

Lesson 28 introduced **Gauss's law for magnetism**: the flux of the magnetic
flux density $\mathbf{B}$ out of any closed surface $S$ is zero, because there
is no magnetic charge for field lines to start or end on. Lesson 29 derived
**Ampere's law** for any steady current: the circulation of the magnetic field
intensity $\mathbf{H}$ around any closed path $C$ equals the current
$I_\text{encl}$ that passes through a surface bounded by the path, with the
right-hand rule setting the direction of the current. Today we apply both laws
to paths and surfaces of any shape, so we need them in that general form. Inside a material, the **permeability** $\mu$, in
H/m, ties the two fields together. These three statements play the roles that
Gauss's law, the loop law, and $\mathbf{D} = \epsilon\mathbf{E}$ played in
Lesson 24.
::::

::::{frame} Magnetic Materials
:::{present}
$\mu = \mu_r\mu_0$, with $\mu_0 = 4\pi\times10^{-7}$ H/m

| Type | Example | $\mu_r$ |
| :-- | :-- | :-- |
| Diamagnetic | Copper | $0.99999$ |
| Paramagnetic | Aluminum | $1.00002$ |
| Ferromagnetic | Iron | Hundreds to thousands |
:::

We write the permeability as the **relative permeability** $\mu_r$ times the
permeability of free space $\mu_0$. A magnetic field acts on the electrons in
every atom, and a material's $\mu_r$ records how the atoms respond. In a
**diamagnetic** material, such as copper, the field induces atomic moments that
oppose it, by the induction that Lesson 33 introduces, and $\mu_r$ is slightly less than one. In a **paramagnetic**
material, such as aluminum, the atoms' own moments line up weakly with the
field, and $\mu_r$ is slightly more than one. In both, $\mu_r$ differs from one
by about $10^{-5}$, so we treat them, along with air and the polyethylene in a
coaxial cable, as having $\mu = \mu_0$. In a **ferromagnetic** material, such
as iron, nickel, or a ferrite, the atomic moments line up strongly in groups,
and $\mu_r$ runs from hundreds to thousands. Its value depends on the field
strength and on the material's history, which is how a permanent magnet keeps
its field. Today we treat each material as having one fixed $\mu_r$.
::::

::::{frame} Components and Surface Current
:::{present}
<img src="../../viz/img/L31-components.svg"
     alt="A flat boundary between region 1, with permeability mu 1, above and region 2, with permeability mu 2, below. The unit normal n hat points up from the boundary and the unit tangent t hat points along it. Crossed circles along the boundary mark a surface current J s flowing into the page. The field H1 above and the field H2 below are each drawn with a component along the boundary and a component along the normal."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} As in Lesson 24, the unit normal $\hat{\mathbf{n}}$ points from region 2 into region 1, and $\hat{\mathbf{t}}$ lies along the boundary.
:::
:::{step} Each field has a **tangential** component, $\class{q1}{H_{t1}}$ or $\class{q1}{H_{t2}}$, and a **normal** component, $\class{q2}{H_{n1}}$ or $\class{q2}{H_{n2}}$.
:::
:::{step} The boundary can carry a **surface current density** $\mathbf{J}_s$, in A/m. The crosses show it flowing into the page.
:class: result
:::
:::{takeaway}
Today we find one condition on the tangential components and one on the normal components. The surface current enters only the first.
:::

We set up the geometry exactly as in Lesson 24. Two materials with
permeabilities $\mu_1$ and $\mu_2$ meet at a flat boundary. The unit normal
$\hat{\mathbf{n}}$ points from region 2 into region 1, the unit tangent
$\hat{\mathbf{t}}$ lies along the boundary, and each field splits into a
tangential component, $H_{t1}$ or $H_{t2}$, and a normal component, $H_{n1}$ or
$H_{n2}$. The flux density $\mathbf{B}$ splits the same way. As in Lesson 24,
every figure today draws a tangential component in purple and a normal
component in teal. The boundary can also carry the **surface current density**
$\mathbf{J}_s$ that Lesson 28 defined: a current that flows in a sheet of
negligible thickness, measured in amperes per meter of width across the sheet.
The current sheet of Lesson 30 is one example. The figures draw a surface
current with the dot-and-cross convention: a cross is current flowing into
the page, and a dot is current flowing out of it.
::::

::::{frame} A Thin Loop
:class: math-under

:::{present}
<img src="../../viz/img/L31-path.svg"
     alt="A rectangular path a, b, c, d of width W and height h straddles the boundary, with side a b in region 1 and side c d in region 2. Arrows on the sides show the direction of travel, clockwise. Crossed circles along the boundary mark the surface current J s flowing into the page, through the loop. The tangential component H t1 is drawn beside side a b and the shorter tangential component H t2 beside side c d, both pointing along t hat."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Ampere's law from Lesson 29 holds for any closed path $C$.
$$\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$$
:::
:::{step} We take the path $a \to b \to c \to d \to a$. With the right hand's fingers along it, the thumb points into the page, so that current is positive.
:::
:::{step} Side $ab$ runs along $\hat{\mathbf{t}}$ in region 1, and side $cd$ runs back along $-\hat{\mathbf{t}}$ in region 2.
$$\int_a^b = \class{q1}{H_{t1}}\ W, \qquad \int_c^d = -\class{q1}{H_{t2}}\ W$$
:::
:::{step} We shrink the height $h$ to zero. The short sides vanish, and the loop encloses only the surface current that crosses its width $W$.
:class: result
:::

To relate the tangential components, we apply Ampere's law to the rectangular
path $a \to b \to c \to d \to a$, with long sides of length $W$ parallel to
the boundary, one in each region, and short sides of height $h$ crossing it.
The path circulates so that, by the right-hand rule, the current it encloses
is the current flowing along $\hat{\mathbf{n}}\times\hat{\mathbf{t}}$, into
the page in the figure: with the fingers of the right hand curled along the
path, the thumb points into the page. We make $W$ small enough that
the fields and the surface current are uniform along it, then shrink $h$ toward
zero.

We split the closed path into its four sides:

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = \int_a^b + \int_b^c + \int_c^d + \int_d^a = I_\text{encl}$$

Along side $ab$ the path runs in
the $+\hat{\mathbf{t}}$ direction through region 1, so the dot product picks
out $H_{t1}$, in purple beside that side, and the integral is $H_{t1}$ times
the length $W$. Along side
$cd$ the path runs back in the $-\hat{\mathbf{t}}$ direction through region 2,
which gives $-H_{t2} W$:

$$\begin{aligned} \int_a^b \mathbf{H}_1\cdot\hat{\mathbf{t}}\ dl &= H_{t1} W \\ \int_c^d \mathbf{H}_2\cdot\left(-\hat{\mathbf{t}}\right) dl &= -H_{t2} W \end{aligned}$$

The two short sides have length $h$ and finite fields
on them, so their integrals vanish as $h \to 0$. This is where the magnetic
case departs from the electric one: the right-hand side of Ampere's law is the
current through the loop, not zero. As $h \to 0$, any current spread through
the volume of either material passes through an area $W h$ that vanishes. Only
a surface current survives the limit. The part of $\mathbf{J}_s$ that crosses
the loop is its component along the loop's normal, $\hat{\mathbf{n}}\times
\hat{\mathbf{t}}$, and the current through the loop is that component times
the width $W$.
::::

::::{frame} Tangential H Jumps at Surface Current
:class: chain

:::{step} Only the two long sides are left, and they add to the surface current through the loop.
$$H_{t1} W - H_{t2} W = \mathbf{J}_s\cdot\left(\hat{\mathbf{n}}\times\hat{\mathbf{t}}\right) W$$
:::
:::{step} We divide by $W$. Tangential $\mathbf{H}$ jumps by the surface current that flows at right angles to it.
$$H_{t1} - H_{t2} = \mathbf{J}_s\cdot\left(\hat{\mathbf{n}}\times\hat{\mathbf{t}}\right)$$
:::
:::{step} That holds for every tangent direction $\hat{\mathbf{t}}$, and one cross product states them all. This is the **tangential boundary condition**.
:class: result
$$\hat{\mathbf{n}}\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) = \mathbf{J}_s$$
:::
:::{step} Two ordinary materials carry no current sheet on their boundary, so $\mathbf{J}_s = 0$.
$$H_{t1} = H_{t2}$$
:::
:::{takeaway}
With no surface current, tangential $\mathbf{H}$ is continuous, as tangential $\mathbf{E}$ was in Lesson 24.
:::

What is left of the loop integral is the two long sides, and Ampere's law sets
them equal to the surface current through the loop.
Dividing by $W$ gives the second line: the tangential component of $\mathbf{H}$
jumps by the surface current that flows at right angles to it. The third line
says the same thing for every tangent direction at once. The scalar triple
product rewrites the second line as
$\hat{\mathbf{t}}\cdot\left(\mathbf{H}_1 - \mathbf{H}_2\right) =
\hat{\mathbf{t}}\cdot\left(\mathbf{J}_s\times\hat{\mathbf{n}}\right)$. That
holds for every $\hat{\mathbf{t}}$ in the boundary, so the tangential part of
$\mathbf{H}_1 - \mathbf{H}_2$ equals $\mathbf{J}_s\times\hat{\mathbf{n}}$.
Crossing $\hat{\mathbf{n}}$ into both sides removes the normal part on the left
and, since $\mathbf{J}_s$ lies in the boundary, returns $\mathbf{J}_s$ on the
right. Between two ordinary materials no current flows in a sheet on the
boundary, $\mathbf{J}_s = 0$, and the tangential component of $\mathbf{H}$ is
the same on both sides, just as tangential $\mathbf{E}$ was in Lesson 24.
::::

::::{frame} Check: The Current Sheet
:class: math-under

:::{present}
<img src="../../viz/img/L31-sheet.svg"
     alt="An edge view of a current sheet, with y to the right, z up, and x out of the page. Dotted circles along the sheet mark the surface current J s flowing out of the page. The field H1 above the sheet points to the left and the field H2 below it points to the right. The unit normal n hat points up from the sheet, and a longer arrow labeled H1 minus H2 points to the left."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 30 found the field of a sheet $\mathbf{J}_s = \hat{\mathbf{x}} J_s$ in the plane $z = 0$, with free space on both sides.
$$\class{q1}{\mathbf{H}_1} = -\hat{\mathbf{y}}\ \tfrac{J_s}{2}, \qquad \class{q1}{\mathbf{H}_2} = +\hat{\mathbf{y}}\ \tfrac{J_s}{2}$$
:::
:::{step} Region 1 is above the sheet, so $\hat{\mathbf{n}} = \hat{\mathbf{z}}$, and the difference $\class{q1}{\mathbf{H}_1 - \mathbf{H}_2}$ is $J_s$ along $-\hat{\mathbf{y}}$.
:::
:::{step} With the right hand's fingers along $\hat{\mathbf{n}}$, curling toward the difference, the thumb points out of the page, along $+\hat{\mathbf{x}}$.
:class: result
$$\hat{\mathbf{n}}\times\left(\class{q1}{\mathbf{H}_1 - \mathbf{H}_2}\right) = \hat{\mathbf{z}}\times\left(-\hat{\mathbf{y}}\ J_s\right) = \hat{\mathbf{x}}\ J_s$$
:::
:::{takeaway}
The condition returns the sheet's own current, $\hat{\mathbf{x}} J_s$, which checks the signs and the direction of $\hat{\mathbf{n}}$.
:::

Lesson 30 used Ampere's law to find the field of an infinite current sheet: a
uniform field of magnitude $J_s/2$ on each side, parallel to the sheet and at
right angles to the current, pointing in opposite directions on the two sides.
For a sheet carrying current in the $+\hat{\mathbf{x}}$ direction, the
right-hand rule gives $-\hat{\mathbf{y}}$ above and $+\hat{\mathbf{y}}$ below.
The figure views the sheet edge on, with $\hat{\mathbf{y}}$ to the right,
$\hat{\mathbf{z}}$ up, and the current coming out of the page, and draws both
fields in purple because both are tangential. Their difference,
$\mathbf{H}_1 - \mathbf{H}_2$, points to the left and is twice as long as
either. To cross $\hat{\mathbf{n}}$ into it, we point the fingers of the right
hand up, along $\hat{\mathbf{n}}$, and curl them to the left, toward the
difference; the thumb then points out of the page:

$$\hat{\mathbf{n}}\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) = \hat{\mathbf{z}}\times\left(-\hat{\mathbf{y}} J_s\right) = \hat{\mathbf{x}} J_s$$

The tangential field jumps by $J_s$ from one side to the other, and the
tangential condition returns the sheet's current exactly. The condition is the
same Ampere's law applied to a smaller loop, so we expect them to agree; the
agreement checks the signs and the direction of $\hat{\mathbf{n}}$.
::::

::::{frame} A Thin Pillbox
:class: math-under

:::{present}
<img src="../../viz/img/L31-pillbox.svg"
     alt="A short cylinder of height h with flat faces of area delta A, one in each region, straddles the boundary between regions with permeabilities mu 1 and mu 2. The outward normal of the top face is n hat and of the bottom face is minus n hat. The normal component B n1 leaves through the top face and the normal component B n2, of the same length, enters through the bottom face."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Gauss's law for magnetism from Lesson 28 holds for any closed surface $S$.
$$\oint_S \mathbf{B}\cdot d\mathbf{s} = 0$$
:::
:::{step} We take Lesson 24's **pillbox**, with one face of area $\Delta A$ in each region. No magnetic charge exists to sit on the boundary.
:::
:::{step} The outward normal is $\hat{\mathbf{n}}$ on the top face and $-\hat{\mathbf{n}}$ on the bottom face.
$$\int_\text{top} = \class{q2}{B_{n1}}\ \Delta A, \qquad \int_\text{bottom} = -\class{q2}{B_{n2}}\ \Delta A$$
:::
:::{step} We shrink the height $h$ to zero. The side then carries no flux, and only the two faces are left.
:class: result
:::

To relate the normal components, we apply Gauss's law for magnetism to the same
pillbox Lesson 24 used: a short cylinder with two flat faces of area $\Delta A$
parallel to the boundary, one in each region. We make $\Delta A$ small enough
that $\mathbf{B}$ is uniform over each face, and then shrink the height $h$
toward zero. Unlike Lesson 24, no surface term appears: the right-hand side of
Gauss's law for magnetism is zero for every closed surface.

The closed surface has three parts:

$$\oint_S \mathbf{B}\cdot d\mathbf{s} = \int_\text{top} + \int_\text{bottom} + \int_\text{side} = 0$$

On the top face, in region 1, the outward
normal is $\hat{\mathbf{n}}$, so the flux is the normal component $B_{n1}$, in
teal, times the area. On the bottom face, in region 2, the outward normal is
$-\hat{\mathbf{n}}$, so the flux is $-B_{n2}\ \Delta A$:

$$\begin{aligned} \int_\text{top} \mathbf{B}_1\cdot\hat{\mathbf{n}}\ ds &= B_{n1}\ \Delta A \\ \int_\text{bottom} \mathbf{B}_2\cdot\left(-\hat{\mathbf{n}}\right) ds &= -B_{n2}\ \Delta A \end{aligned}$$

The curved side has an
area proportional to $h$, and its flux vanishes as $h \to 0$. The three fluxes
sum to zero, as they do for every closed surface.
::::

::::{frame} Normal B Is Continuous
:class: chain

:::{step} The flux through the two faces adds to zero, as it does for every closed surface.
$$B_{n1}\ \Delta A - B_{n2}\ \Delta A = 0$$
:::
:::{step} We divide by $\Delta A$, which gives the **normal boundary condition**.
:class: result
$$B_{n1} = B_{n2}$$
:::
:::{step} The dot product with the normal keeps only the normal part of a vector, so it states the same condition for any orientation.
$$\hat{\mathbf{n}}\cdot\left(\mathbf{B}_1 - \mathbf{B}_2\right) = 0$$
:::
:::{step} On each side $\mathbf{B} = \mu\mathbf{H}$, so the normal components of $\mathbf{H}$ differ by the ratio of the permeabilities.
$$\mu_1 H_{n1} = \mu_2 H_{n2}$$
:::
:::{takeaway}
Normal $\mathbf{B}$ is continuous across every boundary. Normal $\mathbf{H}$ is smaller in the material with the larger permeability, by the ratio $\mu_1/\mu_2$.
:::

Dividing by $\Delta A$ gives the **normal boundary condition**: the normal
component of $\mathbf{B}$ is the same on both sides of every boundary. Lesson
24's normal condition had the surface charge on its right-hand side; this one
has zero, because no magnetic charge exists to sit on a surface. Writing
$\mathbf{B} = \mu\mathbf{H}$ on each side gives $\mu_1 H_{n1} = \mu_2 H_{n2}$,
so the normal component of $\mathbf{H}$ is discontinuous:

$$\frac{H_{n2}}{H_{n1}} = \frac{\mu_1}{\mu_2}$$

The normal component of $\mathbf{H}$ is smaller in the material with the
larger permeability.
::::

::::{frame} Electric and Magnetic Conditions
:class: compare

:::{step} In Lesson 24, a surface charge $\rho_s$ makes the normal component of $\mathbf{D}$ jump, and tangential $\mathbf{E}$ is continuous.
<img src="../../viz/img/L31-jump-e.svg"
     alt="A boundary between regions with permittivities epsilon 1 and epsilon 2 carries positive surface charge rho s. The normal component D n1 above the boundary is drawn longer than the normal component D n2 below it.">

$$\class{q2}{D_{n1}} - \class{q2}{D_{n2}} = \rho_s$$
:::
:::{step} Today, a surface current $\mathbf{J}_s$ makes the tangential component of $\mathbf{H}$ jump, and normal $\mathbf{B}$ is continuous.
:class: result
<img src="../../viz/img/L31-jump-m.svg"
     alt="A boundary between regions with permeabilities mu 1 and mu 2 carries a surface current J s into the page. The tangential component H t1 above the boundary is drawn longer than the tangential component H t2 below it.">

$$\class{q1}{H_{t1}} - \class{q1}{H_{t2}} = J_s$$
:::
:::{takeaway}
With no surface charge and no surface current, the two sets of conditions have the same form, with $\mu$ in place of $\epsilon$, so the fields bend the same way.
:::

The table sets today's two conditions beside Lesson 24's.

| | Tangential | Normal |
| :-- | :-- | :-- |
| Electric | $E_{t1} = E_{t2}$ | $D_{n1} - D_{n2} = \rho_s$ |
| Magnetic | $\hat{\mathbf{n}}\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) = \mathbf{J}_s$ | $B_{n1} = B_{n2}$ |

In each row the
tangential condition comes from a loop law and the normal condition from a
Gauss's law. $\mathbf{H}$ takes the place of $\mathbf{E}$, $\mathbf{B}$ the
place of $\mathbf{D}$, and $\mu$ the place of $\epsilon$. The sources trade
places: in electrostatics a surface charge makes the normal field jump, and in
magnetostatics a surface current makes the tangential field jump. The two
figures draw the component that jumps in each case. The right-hand one writes
the tangential condition for a current that flows straight into the page,
along $\hat{\mathbf{n}}\times\hat{\mathbf{t}}$, where it reads
$H_{t1} - H_{t2} = J_s$. At a boundary
between two materials with no surface charge and no surface current, the two
sets of conditions have the same form, and so the fields bend in the same way.
::::

::::{frame} How the Field Bends
:class: big-figure

:::{present}
<img src="../../viz/img/L31-bend.svg"
     alt="The field H1 arrives at the boundary from region 1 at the angle theta 1 from the normal, and the field H2 leaves into region 2 at the larger angle theta 2 from the normal. Each field is drawn with its tangential component, H t1 and H t2, which are equal, and its normal component, H n1 and H n2, where H n2 is half of H n1."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We measure each angle from the normal, so its tangent is the tangential component over the normal component.
$$\tan\theta_1 = \frac{\class{q1}{H_{t1}}}{\class{q2}{H_{n1}}}, \qquad \tan\theta_2 = \frac{\class{q1}{H_{t2}}}{\class{q2}{H_{n2}}}$$
:::
:::{step} We divide one by the other. With $\mathbf{J}_s = 0$ the tangential components are equal, so they cancel.
$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\class{q2}{H_{n2}}}{\class{q2}{H_{n1}}}$$
:::
:::{step} The normal condition sets that ratio.
:class: result
$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\mu_1}{\mu_2}$$
:::
:::{takeaway}
Here $\mu_2 = 2\mu_1$, and the field bends from $30^\circ$ to $49.1^\circ$: it leans farther from the normal in the larger permeability.
:::

Let $\theta_1$ and $\theta_2$ be the angles between the field and the normal on
each side. In a material with one fixed $\mu$, $\mathbf{B}$ and $\mathbf{H}$
point the same way, so each angle describes both fields. The tangent of each
angle is the tangential component over the normal component. Dividing one by
the other separates the two conditions:

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{H_{t1}}{H_{t2}} \cdot \frac{H_{n2}}{H_{n1}} = 1 \cdot \frac{\mu_1}{\mu_2}$$

The tangential components cancel, because they are equal
when no surface current flows. The normal components leave
$H_{n2}/H_{n1}$, which the normal condition sets to $\mu_1/\mu_2$. The result
is Lesson 24's with $\mu$ in place of $\epsilon$. The figure draws
$\mu_2 = 2\mu_1$ with $\theta_1 = 30^\circ$: the purple tangential legs are
equal, the teal normal leg halves, and
$\theta_2 = \tan^{-1}(2\tan 30^\circ) = 49.1^\circ$. What differs from Lesson
24 is the size of
the ratio: the permittivities in Lesson 24 differed by factors of two to ten,
but a ferromagnetic material can have a permeability a thousand times that of
air.
::::

::::{frame} The Field at a Magnetic Boundary
:class: viz-frame

:::{present}
<iframe src="../../viz/dielectric-boundary.html?mode=mag"
        width="100%" height="489"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Magnetic field lines bending at the boundary between two magnetic materials, with relative permeabilities and the angle in region 1 set by sliders"
        data-autosize>
</iframe>
:::

The widget is Lesson 24's, run for the magnetic field. It draws the field
crossing from region 1, above, into region 2, below, with no surface current on
the boundary. The relative permeability sliders run on a logarithmic scale from
$1$ to $1000$. The bold arrows are $\mathbf{H}_1$ and $\mathbf{H}_2$ at one
point, drawn to scale, and the dashed lines are their components, purple for
the tangential and teal for the normal, as in the last figure. The thin
lines are lines of $\mathbf{H}$, spaced so that closer lines mean a stronger
field: they spread apart in the material, where $\mathbf{H}$ is weaker, and
some lines of $\mathbf{H}$ end at the boundary. The default
is air over a material with $\mu_r = 100$, with the field $10^\circ$ from the
normal in the air. In the material the field leans out to $86.8^\circ$, and
$\vert\mathbf{H}_2\vert$ drops to $0.174$ of $\vert\mathbf{H}_1\vert$. Turn on
**Show B** and the arrows and thin lines switch to $\mathbf{B}$. Now the
normal components match, every line continues across the boundary, and the
lines crowd together in the material, where $\vert\mathbf{B}_2\vert$ is
$17.4$ times $\vert\mathbf{B}_1\vert$. Raise
$\mu_{r2}$ to $1000$ and the field inside runs almost along the boundary
unless it arrives exactly along the normal.
::::

::::{frame} High-Permeability Cores
:class: big-figure

:::{present}
<img src="../../viz/img/L31-iron.svg"
     alt="Lines of B from a uniform field bend toward an iron cylinder, meet its surface almost along the normal, and run straight through it, about twice as close together as far away. At one surface point the field inside is 80 degrees from the normal and the field just outside is 0.32 degrees from it."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An iron cylinder with $\mu_r = 1000$ sits in a uniform field. Inside it, $\mathbf{B}$ is uniform and runs straight across.
:::
:::{step} At the marked point, the field inside is $80^\circ$ from the normal. The bending relation gives the angle in the air.
$$\tan\theta_\text{air} = \frac{\tan 80^\circ}{1000}$$
:::
:::{step} Just outside, the field is within a third of a degree of the normal.
:class: result
$$\theta_\text{air} = 0.32^\circ$$
:::
:::{takeaway}
Lines of $\mathbf{B}$ meet iron almost along the normal, and the core draws in flux from a region wider than itself. We wind transformers and inductors on such cores.
:::

The figure shows an iron cylinder with $\mu_r = 1000$ placed in a uniform
field. Its field lines are the solution of Laplace's equation around the
cylinder, a boundary-value problem of the kind Lesson 23 solved for the
electric potential. This course does not derive that solution. We quote it
from the standard treatment of a cylinder in a uniform field and use two of
its results. Inside
the cylinder the field is uniform and runs straight across it, so at a point on
the surface the angle from the normal inside is the angle around the cylinder.
The bending relation, with the air as region 1,

$$\tan\theta_\text{air} = \frac{\mu_0}{1000\mu_0}\tan\theta_\text{iron} = \frac{\tan\theta_\text{iron}}{1000}$$

turns any angle inside up to $85^\circ$ into an angle in
the air under one degree from the normal: at the marked point, in purple, $80^\circ$
inside becomes $0.32^\circ$ outside. Only a field that runs within a degree or
two of the surface inside leaves at a larger angle; $89^\circ$ gives
$3.3^\circ$. The lines of $\mathbf{B}$ therefore bend in the air to meet the
iron almost along the normal, and the cylinder draws in flux from a region
wider than itself. The same solution gives the flux density inside as
$2\mu_r/(\mu_r + 1) = 2.00$ times the applied field, which the figure shows as
lines about twice as close together inside as far away. This is the magnetic
counterpart of the field at a conductor in Lesson 24, and it is why we wind
transformers and inductors on iron or ferrite cores: the core guides the field
along its own path.
::::

::::{frame} Worked Example: A Boundary with Surface Current
:::{present}
<img src="../../viz/img/L31-example.svg"
     alt="A view looking down on the boundary plane, with x to the right, y up, and the unit normal, minus z hat, going into the page. From the origin, the tangential part of H1 points to x equals 1, y equals 2, the tangential part of H2 points to x equals 6, y equals minus 2, and the surface current J s points to x equals 4, y equals 5. A dashed arrow from the tip of the second to the tip of the first is their difference, at right angles to the surface current."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Region 1, $z < 0$, has $\mu_0$, and region 2, $z > 0$, has $4\mu_0$. We want $\mathbf{H}_2$.
$$\mathbf{H}_1 = \hat{\mathbf{x}} + \hat{\mathbf{y}}2 + \hat{\mathbf{z}}3, \quad \mathbf{J}_s = \hat{\mathbf{x}}4 + \hat{\mathbf{y}}5\ \ \text{A/m}$$
:::
:::{step} The normal points from region 2 into region 1, so $\hat{\mathbf{n}} = -\hat{\mathbf{z}}$. The $x$ and $y$ components are tangential.
:::
:::{step} We cross $-\hat{\mathbf{z}}$ into $\mathbf{H}_1 - \mathbf{H}_2$ and set the result equal to $\mathbf{J}_s$.
$$\hat{\mathbf{x}}\left(2 - \class{q1}{H_{2y}}\right) - \hat{\mathbf{y}}\left(1 - \class{q1}{H_{2x}}\right) = \hat{\mathbf{x}}4 + \hat{\mathbf{y}}5$$
:::
:::{step} Matching components gives the tangential part of $\mathbf{H}_2$.
$$\class{q1}{H_{2x}} = 6, \qquad \class{q1}{H_{2y}} = -2$$
:::
:::{step} The normal components of $\mathbf{B}$ match, $\mu_0 \times 3 = 4\mu_0 H_{2z}$, which gives the $z$ component.
:class: result
$$\mathbf{H}_2 = \hat{\mathbf{x}}6 - \hat{\mathbf{y}}2 + \hat{\mathbf{z}}0.75\ \text{A/m}$$
:::

:::{admonition} Worked example — the field across a boundary that carries current
:class: tip
The plane $z = 0$ separates region 1, $z < 0$, with $\mu = \mu_0$, from
region 2, $z > 0$, with $\mu = 4\mu_0$. The boundary carries a surface current
$\mathbf{J}_s = \hat{\mathbf{x}}4 + \hat{\mathbf{y}}5$ A/m, and next to it in
region 1, $\mathbf{H}_1 = \hat{\mathbf{x}} + \hat{\mathbf{y}}2 +
\hat{\mathbf{z}}3$ A/m. Find $\mathbf{H}_2$.

The normal points from region 2 into region 1, so $\hat{\mathbf{n}} =
-\hat{\mathbf{z}}$. The $z$ components are the normal components, and the $x$
and $y$ components are the tangential ones. For the tangential condition we
write $\mathbf{H}_1 - \mathbf{H}_2$ with unknown components and cross
$-\hat{\mathbf{z}}$ into it:

$$\begin{aligned} -\hat{\mathbf{z}}\times\left[\hat{\mathbf{x}}\left(1 - H_{2x}\right) + \hat{\mathbf{y}}\left(2 - H_{2y}\right)\right] &= \hat{\mathbf{x}}\left(2 - H_{2y}\right) - \hat{\mathbf{y}}\left(1 - H_{2x}\right) \\ &= \hat{\mathbf{x}}4 + \hat{\mathbf{y}}5 \end{aligned}$$

The $z$ part of $\mathbf{H}_1 - \mathbf{H}_2$ drops out, because
$\hat{\mathbf{z}}\times\hat{\mathbf{z}} = 0$. The figure looks down on the
boundary from region 2, so $\hat{\mathbf{n}}$ goes into the page. It draws the
tangential parts of the two fields in purple, with their difference,
$-\hat{\mathbf{x}}5 + \hat{\mathbf{y}}4$ A/m, as the dashed arrow from the tip
of one to the tip of the other. With the fingers of the right hand pointing
into the page along $\hat{\mathbf{n}}$ and curling toward the difference, the
thumb points along $\mathbf{J}_s$, at right angles to the difference and with
the same length, $\sqrt{41} = 6.40$ A/m. Matching components gives
$2 - H_{2y} = 4$, so $H_{2y} = -2$ A/m, and $-(1 - H_{2x}) = 5$, so
$H_{2x} = 6$ A/m. The normal condition equates the normal components of
$\mathbf{B}$:

$$\mu_0 \times 3 = 4\mu_0 H_{2z} \quad\Rightarrow\quad H_{2z} = 0.75\ \text{A/m}$$

so $\mathbf{H}_2 = \hat{\mathbf{x}}6 - \hat{\mathbf{y}}2 + \hat{\mathbf{z}}0.75$
A/m. As a check, the normal flux density is $\mu_0 \times 3 = 3.77\ \mu$T on
both sides. The surface current changed the tangential field from
$\hat{\mathbf{x}} + \hat{\mathbf{y}}2$ to $\hat{\mathbf{x}}6 -
\hat{\mathbf{y}}2$; without it, the tangential components would match.
:::
::::

::::{frame} Example Problem: A Surface Current for a Normal Field
:::{present}
The plane $z = 0$ separates air, region 1 at $z > 0$, from a material with $\mu_r = 4$, region 2. Just above it, $\mathbf{H}_1 = \hat{\mathbf{x}}30 + \hat{\mathbf{z}}40$ A/m.

What $\mathbf{J}_s$ makes $\mathbf{H}_2$ purely normal? Find $\mathbf{H}_2$ and $\mathbf{B}_2$.

<img src="../../viz/img/L31-problem.svg"
     alt="The boundary z equals zero, with region 1, air, above and region 2, with relative permeability 4, below. The field H1 starts at a point on the boundary and points up and to the right, into region 1. Short arrows show the unit vectors x hat, along the boundary, and z hat, along the normal."
     style="max-width: 370px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
The normal points from region 2 into region 1, so
$\hat{\mathbf{n}} = \hat{\mathbf{z}}$. The $z$ components are the normal
components, and the $x$ and $y$ components are the tangential ones.

The normal condition does not involve the surface current, so we apply it
first. The normal components of $\mathbf{B}$ match:

$$\mu_0 \times 40 = 4\mu_0 H_{2z} \quad\Rightarrow\quad H_{2z} = 10\ \text{A/m}$$

We want $\mathbf{H}_2$ to have no tangential part, so
$\mathbf{H}_2 = \hat{\mathbf{z}}10$ A/m. The tangential condition then gives
the surface current the boundary must carry:

$$\begin{aligned} \mathbf{J}_s &= \hat{\mathbf{n}}\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) \\ &= \hat{\mathbf{z}}\times\left(\hat{\mathbf{x}}30 + \hat{\mathbf{z}}30\right) \\ &= \hat{\mathbf{y}}30\ \text{A/m} \end{aligned}$$

since $\hat{\mathbf{z}}\times\hat{\mathbf{x}} = \hat{\mathbf{y}}$ and
$\hat{\mathbf{z}}\times\hat{\mathbf{z}} = 0$. The current flows at right
angles to the tangential field it removes, and its magnitude equals the jump
in that field, $30$ A/m. The flux density in the material is

$$\mathbf{B}_2 = 4\mu_0\mathbf{H}_2 = \hat{\mathbf{z}}\ 4 \times 4\pi\times10^{-7} \times 10 = \hat{\mathbf{z}}50.3\ \mu\text{T}$$

As a check, the normal flux density in the air is
$\mu_0 \times 40 = 50.3\ \mu$T, the same on both sides. Without the surface
current, the tangential field would pass through unchanged,
$\mathbf{H}_2 = \hat{\mathbf{x}}30 + \hat{\mathbf{z}}10$ A/m, and the field in
the material would lean from the normal by

$$\theta_2 = \tan^{-1}\frac{H_{t2}}{H_{n2}} = \tan^{-1}\frac{30}{10} = 71.6^\circ$$
:::
::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| $\hat{\mathbf{n}}$ | Unit normal, from region 2 into region 1 | |
| $\mathbf{J}_s$ | Surface current density, in A/m (Lesson 28) | |
| Permeability | $\mu = \mu_r\mu_0$ | $\mu_r \approx 1$ except in ferromagnetic materials |
| Tangential condition | From Ampere's law on a thin loop | $\hat{\mathbf{n}}\times\left(\mathbf{H}_1 - \mathbf{H}_2\right) = \mathbf{J}_s$ |
| Normal condition | From Gauss's law for magnetism on a thin pillbox | $B_{n1} = B_{n2}$ |
| No surface current | Two ordinary materials | $H_{t1} = H_{t2}$, $\mu_1 H_{n1} = \mu_2 H_{n2}$ |
| Bending | Angle from the normal | $\frac{\tan\theta_1}{\tan\theta_2} = \frac{\mu_1}{\mu_2}$ |
| Iron | $\mu_r$ in the hundreds to thousands | Field lines meet it almost along the normal |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L31_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L31_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 32**: the Magnetostatics Lab.
- **Module 4**: a wave at a boundary satisfies Lesson 24's and today's conditions at once, which sets the reflected and transmitted fields.
:::

With today's two conditions, we can find the magnetostatic field from its
currents, with the Biot-Savart law or Ampere's law, and carry it across a
material boundary. Lesson 32 is the Magnetostatics Lab. In Module 4
the fields change in time, the electric and magnetic fields drive each other,
and a wave that reaches a boundary has to satisfy Lesson 24's conditions and
today's at the same time. Those four conditions decide how much of the wave
reflects and how much passes through.
::::
