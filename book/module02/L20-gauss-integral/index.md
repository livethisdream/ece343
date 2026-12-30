---
frame_view: true
---

# L20 - Gauss's Law (Integral Form)

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Gauss's Law (Integral Form)</h1>

<div class="title-rule"></div>

Today we find the field of a symmetric charge without integrating Coulomb's law.

Module 2: Electrostatics · Lesson 20

<div class="title-hero"><img src="../../viz/img/L20-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'; counter-reset: lo 1">
  <li>I can apply the integral and differential forms of Gauss's Law to calculate the electric field due to charge density in various geometries, including rectangular, cylindrical, and spherical coordinate systems.</li>
</ol>

:::{depth}
Lessons 18 and 19 found the electric field of a charge distribution by adding
up Coulomb's law over every bit of charge. That method always works, but even a
ring or a disk takes a page of integration. Today we derive **Gauss's law**
from Coulomb's law. It relates the electric flux leaving any closed surface to
the charge inside that surface. When the charge has enough symmetry, the law
turns the field into a one-line calculation, and we use it to find the field of
a point charge, a line charge, a sheet of charge, a coaxial cable, and a
cylinder of charge. Lesson 21 turns the same law into a statement about a
single point.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 18:** a point charge at the origin. **Lesson 2:** $\mathbf{D} = \epsilon\mathbf{E}$.

$$\mathbf{E} = \hat{\mathbf{r}}\frac{Q}{4\pi\epsilon r^2}, \qquad \mathbf{D} = \epsilon\mathbf{E} = \hat{\mathbf{r}}\frac{Q}{4\pi r^2}$$

**Lesson 19:** a distribution adds up the fields of its pieces.
:::

Lesson 18 gave the field of a point charge $Q$ in a material of permittivity
$\epsilon$: it points straight away from the charge and falls off as the
square of the distance $r$. The **electric flux density** $\mathbf{D} = \epsilon\mathbf{E}$
from Lesson 2 has the same shape with the permittivity removed, so it depends
only on the charge. That is why today's law is written in terms of
$\mathbf{D}$. Lesson 19 added the fields of many small pieces of charge by
superposition, which is the second fact we use today.
::::

::::{frame} Electric Flux
:::{present}
<img src="../../viz/img/L20-flux.svg"
     alt="A surface S with one small patch ds marked. The unit normal n-hat stands on the patch. The flux density D leans away from the normal, and a dotted line drops from its tip to the normal to mark its normal part, D dot n-hat."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We break the surface $S$ into small patches. Each has an area $ds$ and a unit normal $\class{q1}{\hat{\mathbf{n}}}$.
$$\class{q1}{d\mathbf{s}} = \class{q1}{\hat{\mathbf{n}}}\ ds$$
:::
:::{step} Only the part of $\class{q2}{\mathbf{D}}$ along the normal crosses the patch, and the dot product keeps that part.
$$d\Psi = \class{q2}{\mathbf{D}} \cdot \class{q1}{d\mathbf{s}}$$
:::
:::{step} The **electric flux** $\Psi$ adds the patches. $\mathbf{D}$ is in C/m² and $ds$ in m², so flux is in coulombs.
$$\Psi = \int_S \mathbf{D} \cdot d\mathbf{s}$$
:::
:::{step} On a **closed surface** the normal points outward, so flux that leaves the volume counts as positive.
:class: result
$$\Psi = \oint_S \mathbf{D} \cdot d\mathbf{s}$$
:::

The **electric flux** $\Psi$ through a surface measures how much of the flux
density passes through it. We break the surface into small patches of area
$ds$, each with a unit normal $\hat{\mathbf{n}}$, and add up the component of
$\mathbf{D}$ along the normal times the area. The figure draws
$\mathbf{D}$ in teal and the patch and its normal in purple. A field parallel
to the surface contributes nothing; a field normal to it contributes $D\ ds$.
Since $\mathbf{D}$ is in C/m² and $ds$ in m², flux is measured in coulombs.
For a **closed surface**, one that encloses a volume, we always choose the
outward normal, so flux leaving the volume counts as positive and flux
entering it as negative. The circle on the integral sign, $\oint_S$, marks a
closed surface.
::::

::::{frame} Flux Follows Solid Angle
:class: big-figure

:::{present}
<img src="../../viz/img/L20-solid-angle.svg"
     alt="A point charge Q inside a closed surface S. A thin cone from the charge cuts a small patch ds from the surface at distance r. The opening of the cone at the charge is the solid angle d omega. At the patch, the radial unit vector r-hat and the outward normal n-hat point in different directions."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The flux through one patch uses the flux density of a point charge, from Lesson 18.
$$d\Psi = \mathbf{D} \cdot \class{q1}{d\mathbf{s}} = \frac{Q}{4\pi}\ \frac{\hat{\mathbf{r}} \cdot \class{q1}{d\mathbf{s}}}{r^2}$$
:::
:::{step} That ratio is the **solid angle** the patch subtends at the charge, in steradians.
$$\class{q2}{d\Omega} = \frac{\hat{\mathbf{r}} \cdot \class{q1}{d\mathbf{s}}}{r^2}$$
:::
:::{step} The flux through the patch depends on its solid angle alone, not on its distance or its tilt.
:class: result
$$d\Psi = \frac{Q}{4\pi}\ \class{q2}{d\Omega}$$
:::
:::{takeaway}
A farther patch meets a weaker field, but it must be larger to cover the same cone. The two effects cancel because $\mathbf{D}$ falls as $1/r^2$.
:::

We start from the flux density of a single point charge $Q$ and ask how much
flux passes through one small patch $d\mathbf{s}$ of an arbitrary surface.
Substituting $\mathbf{D}$ from Lesson 18 gives the first line. The ratio
$\hat{\mathbf{r}} \cdot d\mathbf{s}/r^2$ is the **solid angle** $d\Omega$ the
patch subtends at the charge: the dot product keeps only the part of the patch
that faces the charge, and dividing by $r^2$ shrinks it onto a sphere of unit
radius. The figure draws the patch in purple and the solid angle in teal, as
the opening of the cone at the charge. Solid angle is measured in steradians,
and the whole sphere around a point is $4\pi$ steradians. The flux through the
patch is therefore $Q/4\pi$ times its solid angle, no matter how far away the
patch sits or how it tilts. A farther patch is struck by a weaker field,
but it must be larger to cover the same cone, and the two effects cancel
exactly because Coulomb's law falls off as $1/r^2$.
::::

::::{frame} Gauss's Law
:class: compare

:::{step} With the charge inside, every cone leaves the surface once, and the solid angles add to the whole sphere, $4\pi$.
<img src="../../viz/img/L20-gauss-inside.svg"
     alt="A positive point charge inside a closed surface. Rays from the charge in every direction each cross the surface once, going out.">

$$\oint_S \mathbf{D} \cdot d\mathbf{s} = \frac{Q}{4\pi}\cdot 4\pi = Q$$
:::
:::{step} With the charge outside, each cone enters the surface and leaves it. The two crossings subtend the same solid angle with opposite signs.
<img src="../../viz/img/L20-gauss-outside.svg"
     alt="A positive point charge outside a closed surface. A thin cone from the charge enters the surface through a small patch, marked minus d omega, and leaves through a larger patch on the far side, marked plus d omega.">

$$\frac{Q}{4\pi}\left(\class{q1}{d\Omega} - \class{q2}{d\Omega}\right) = 0$$
:::
:::{step} Any distribution is a sum of point charges, so only the charge inside counts. This is **Gauss's law**.
:class: result
<img src="../../viz/img/L20-gauss-many.svg"
     alt="A closed surface S with two positive charges and one negative charge inside it, and three more charges outside it, drawn faded.">

$$\oint_S \mathbf{D} \cdot d\mathbf{s} = Q_\text{encl}$$
:::

Now we close the surface and add up every patch. If the charge is **inside**,
every cone from the charge leaves the surface once, with a positive
contribution, so the solid angles add up to the whole sphere, $4\pi$, and the
flux is exactly $Q$. A lumpy surface leaves a cone three times, out, in, and
out, and the extra pair cancels. If the charge is **outside**, as in the
second figure, each cone enters the surface and leaves it again. The patch
where it enters is teal and the patch where it leaves is purple. The two
crossings subtend the same solid angle with opposite signs, so they cancel,
and the flux is zero.

Any distribution of charge is a sum of point charges, and the flux of the sum
is the sum of the fluxes. Charges inside contribute their charge, and charges
outside contribute nothing. That is **Gauss's law**: the net electric flux out
of any closed surface equals the charge enclosed, $Q_\text{encl}$. Nothing
about the shape or size of the surface appears in the result.
::::

::::{frame} Explore: The Surface Does Not Matter
:class: viz-frame

:::{present}
<iframe src="../../viz/gauss-surface.html"
        width="100%" height="475"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A spherical or cubic Gaussian surface near two point charges, with the enclosed charge and the computed flux"
        data-autosize>
</iframe>
:::

The widget places a $+2$ nC and a $-1$ nC charge near a closed surface and
shows a slice through the plane of the charges. The outline is purple where
$\mathbf{D}$ leaves the surface and teal where it enters, and it is thicker
where $\mathbf{D}\cdot\hat{\mathbf{n}}$ is larger. The middle readout is the
surface integral, computed numerically over the whole three-dimensional
surface; it is not looked up from the charge. The sphere starts centered on the
$+2$ nC charge. Raise the size to 1.60 m, and the area rises while the flux
holds at 2.00 nC. Switch to a cube, and the flux density varies along every
face, but the total does not change. Now slide the center to $x = 0.50$ m: the
surface encloses both charges, and the flux drops to 1.00 nC. Slide it on to
$x = 2.00$ m, and the $+2$ nC charge is left outside, so the flux is $-1.00$ nC
and the outline is mostly teal. Last, shrink the size to 0.30 m. The surface
now encloses neither charge, and purple and teal cancel to 0.00 nC.
::::

::::{frame} Using Gauss's Law
:class: figure-first

:::{present}
<img src="../../viz/img/L20-surfaces.svg"
     alt="Three Gaussian surfaces. A sphere around a point charge, with D pointing radially out. A closed cylinder around a line charge, with D pointing out through its side. A pillbox through a sheet of charge, with D pointing out through its two flat faces."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We use **symmetry** to find the direction of $\class{q2}{\mathbf{D}}$ and the coordinates it depends on.
:::
:::{step} We choose a **Gaussian surface** on which $\class{q2}{\mathbf{D}}$ is normal and constant, or tangent.
:::
:::{step} $D$ then comes outside the integral, and we find the charge the surface encloses.
$$D \times \text{area} = Q_\text{encl}$$
:::
:::{step} We solve for $D$ and divide by the permittivity.
:class: result
$$\mathbf{E} = \frac{\mathbf{D}}{\epsilon}$$
:::
:::{takeaway}
Three symmetries work: spherical, cylindrical, and planar. Without one of them, we return to the direct integration of Lesson 19.
:::

Gauss's law holds for every closed surface, but it gives the field only when we
can pull $D$ out of the integral. That requires a surface built to match the
symmetry of the charge. On each part of a good **Gaussian surface**, either
$\mathbf{D}$ is normal to the surface with the same magnitude everywhere on that
part, so the integral is $D$ times the area, or $\mathbf{D}$ is tangent to the
surface, so that part contributes nothing. The surface need not be a physical
object; it is an imaginary boundary we draw through the point where we want the
field. Three symmetries work, and the figure draws the surface for each, with
$\mathbf{D}$ in teal. The rest of this lesson uses each one.

| Symmetry | Gaussian surface | Example |
| :-- | :-- | :-- |
| Spherical | sphere | point charge, charged ball |
| Cylindrical | closed cylinder | line charge, coax |
| Planar | pillbox | infinite sheet |

A finite line of charge, a ring, or a disk has no Gaussian surface on which
$\mathbf{D}$ is constant, so Gauss's law still holds for them but tells us
only the total flux, not the field at a point. For those, the direct
integration of Lesson 19 is the way. In practice, the symmetric cases cover
more ground than they seem to: far from a finite object, its field approaches
that of a point charge, and close to the middle of a long wire or a large
plate, it approaches that of a line or a sheet.
::::

::::{frame} A Point Charge
:class: big-figure

:::{present}
<img src="../../viz/img/L20-sphere.svg"
     alt="A spherical Gaussian surface of radius r centered on a point charge Q. D points radially outward all over the sphere, and the figure marks one patch ds of the sphere."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A point charge looks the same from every direction, so $\class{q2}{\mathbf{D}}$ is radial.
$$\class{q2}{\mathbf{D}} = \hat{\mathbf{r}}\ D_r(r)$$
:::
:::{step} The matching surface is a sphere of radius $r$, with the area element of Lesson 17.
$$\class{q1}{d\mathbf{s}} = \hat{\mathbf{r}}\ r^2 \sin\theta\ d\theta\ d\phi$$
:::
:::{step} $D_r$ is constant on the sphere, so the flux is $D_r$ times the sphere's area.
$$\oint_S \class{q2}{\mathbf{D}} \cdot \class{q1}{d\mathbf{s}} = D_r\ r^2 \int_0^{2\pi}\!\!\int_0^\pi \sin\theta\ d\theta\ d\phi = 4\pi r^2 D_r$$
:::
:::{step} The sphere encloses $Q$, which recovers Coulomb's law from Lesson 18.
:class: result
$$4\pi r^2 D_r = Q \quad\Rightarrow\quad \mathbf{E} = \hat{\mathbf{r}}\ \frac{Q}{4\pi\epsilon r^2}$$
:::

We test the method on the case we already know. A point charge looks the same
from every direction, so $\mathbf{D}$ can only point radially and can depend
only on the distance $r$. Any other direction would pick out a preferred
direction in space, and the charge has none. The surface that matches is a
sphere of radius $r$ centered on the charge. On it, $\mathbf{D}$ is normal and
constant, and the area element from Lesson 17 is
$r^2\sin\theta\ d\theta\ d\phi$, pointing along $\hat{\mathbf{r}}$. The figure
draws $\mathbf{D}$ in teal and one such element in purple. The
$\theta$ integral gives 2 and the $\phi$ integral gives $2\pi$, so the flux is
$D_r$ times the area of the sphere, $4\pi r^2$. The sphere encloses $Q$, and
dividing by $4\pi r^2$ and by $\epsilon$ recovers Coulomb's law from Lesson 18.
::::

::::{frame} An Infinite Line Charge
:::{present}
<img src="../../viz/img/L20-cylinder.svg"
     alt="A closed cylindrical Gaussian surface of radius rho and length L around a line charge on the z axis. D points radially outward through the curved side, which carries one marked patch ds. The outward normals of the flat top and bottom point along the line."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Sliding the line along $z$, rotating it, or flipping it changes nothing, so $\class{q2}{\mathbf{D}}$ is radial.
$$\class{q2}{\mathbf{D}} = \hat{\boldsymbol{\rho}}\ D_\rho(\rho)$$
:::
:::{step} $\mathbf{D}$ is tangent to the flat ends, so only the side carries flux.
$$\oint_S \mathbf{D} \cdot d\mathbf{s} = \int_\text{side} + \underbrace{\int_\text{top} + \int_\text{bottom}}_{0}$$
:::
:::{step} On the side the area element is $\class{q1}{\rho\ d\phi\ dz}$, and $D_\rho$ is constant.
$$\int_0^L\!\!\int_0^{2\pi} D_\rho\ \class{q1}{\rho\ d\phi\ dz} = 2\pi\rho L\ D_\rho$$
:::
:::{step} The cylinder encloses $\rho_\ell L$, and we recover Lesson 18's field for $L \gg \rho$.
:class: result
$$2\pi\rho L\ D_\rho = \rho_\ell L \quad\Rightarrow\quad \mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\rho}$$
:::

An infinite line of charge with $\rho_\ell$ coulombs per meter lies on the $z$
axis. Moving along $z$ or rotating about the axis leaves the line unchanged, so
$\mathbf{D}$ cannot depend on $z$ or $\phi$. Turning the picture upside down
also leaves it unchanged, so $\mathbf{D}$ has no $z$ component, and it points
radially, along $\hat{\boldsymbol{\rho}}$. The matching surface is a closed
cylinder of radius $\rho$ and length $L$. On the curved side, $\mathbf{D}$ is
normal and constant, and the area element is $\rho\ d\phi\ dz$, the purple patch
in the figure. On the flat
top and bottom, the normal is $\pm\hat{\mathbf{z}}$ and $\mathbf{D}$ is tangent,
so they contribute nothing. The side's area is $2\pi\rho L$, and the cylinder
encloses a length $L$ of line, or a charge $\rho_\ell L$. The length cancels, and
the field falls off as $1/\rho$, more slowly than a point charge's. Lesson 18
reached the same result by integrating Coulomb's law along a finite line and
taking the limit $L \gg \rho$.
::::

::::{frame} An Infinite Sheet of Charge
:class: figure-first

:::{present}
<img src="../../viz/img/L20-pillbox.svg"
     alt="A wide sheet of surface charge in the plane z equals zero, with a pillbox Gaussian surface passing through it. The box has a flat face of area A above the sheet and another below it. D points up out of the top face and down out of the bottom face. Shading shows the patch of sheet inside the box."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Sliding the sheet in $x$ or $y$ changes nothing, and reflecting it swaps its sides, so $\class{q2}{\mathbf{D}}$ points away on both sides.
$$\class{q2}{\mathbf{D}} = \pm\hat{\mathbf{z}}\ D_z \quad (z \gtrless 0)$$
:::
:::{step} The flux leaves through the two faces of the **pillbox**, each of area $\class{q1}{A}$. On its sides $\mathbf{D}$ is tangent.
$$\underbrace{D_z \class{q1}{A}}_\text{top} + \underbrace{D_z \class{q1}{A}}_\text{bottom} + \underbrace{0}_\text{sides}$$
:::
:::{step} The box encloses the charge $\rho_s A$, and the area cancels.
:class: result
$$\begin{aligned} 2 D_z A &= \rho_s A \\ \mathbf{E} &= \pm\hat{\mathbf{z}}\ \frac{\rho_s}{2\epsilon} \end{aligned}$$
:::
:::{takeaway}
The height of the box cancels too, so the field is the same at every distance. Lesson 19 found the same $\rho_s/2\epsilon$ from a disk with $a \to \infty$.
:::

An infinite sheet in the plane $z = 0$ carries $\rho_s$ coulombs per square
meter. Sliding the sheet in $x$ or $y$ leaves it unchanged, so $\mathbf{D}$
depends at most on $z$ and has no $x$ or $y$ component. Reflecting the picture
through the sheet swaps the two sides, so $\mathbf{D}$ points away from the
sheet on both sides with the same magnitude: $+\hat{\mathbf{z}}$ above and
$-\hat{\mathbf{z}}$ below. The matching surface is a **pillbox**, a box with
two faces of area $A$ parallel to the sheet, one on each side, drawn in purple.
On both faces
$\mathbf{D}$ points outward, so each contributes $D_z A$; on the sides,
$\mathbf{D}$ is tangent and contributes nothing. The box encloses a charge
$\rho_s A$, the shaded patch of the sheet. The area cancels, and so does the
height of the box: the field of an infinite sheet is the same at every
distance from it. Lesson 19 reached the same $\rho_s/2\epsilon$ by integrating
over a disk of radius $a$ and letting $a \to \infty$.
::::

::::{frame} The Coaxial Line
:class: compare

:::{step} As for the line charge, $\class{q1}{2\pi\rho L}\ D_\rho = Q_\text{encl}$. Inside the inner conductor the cylinder encloses no charge.
<img src="../../viz/img/L20-coax-inner.svg"
     alt="Cross section of a coaxial line. Positive charge sits on the surface of the inner conductor, radius a, and negative charge on the inner surface of the shield, radius b. A dashed Gaussian circle of radius rho lies inside the inner conductor.">

$$Q_\text{encl} = 0 \ \Rightarrow\ \mathbf{E} = 0$$
:::
:::{step} Between the conductors the cylinder encloses the inner conductor's charge, and $\class{q2}{\mathbf{E}}$ falls as $1/\rho$.
<img src="../../viz/img/L20-coax-between.svg"
     alt="The same cross section with the dashed Gaussian circle between the conductors. It encloses the positive charge on the inner conductor, and D points radially outward across the dielectric.">

$$Q_\text{encl} = \rho_\ell L \ \Rightarrow\ \class{q2}{\mathbf{E}} = \hat{\boldsymbol{\rho}}\ \frac{\rho_\ell}{2\pi\epsilon\rho}$$
:::
:::{step} Outside the shield the cylinder encloses both conductors, and their charges cancel.
:class: result
<img src="../../viz/img/L20-coax-outer.svg"
     alt="The same cross section with the dashed Gaussian circle outside the shield. It encloses the positive charge on the inner conductor and the equal negative charge on the shield.">

$$\rho_\ell L - \rho_\ell L = 0 \ \Rightarrow\ \mathbf{E} = 0$$
:::
:::{takeaway}
The field exists only in the dielectric, so a coaxial cable neither radiates nor picks up interference.
:::

A coaxial line carries $+\rho_\ell$ per meter on its inner conductor, radius
$a$, and $-\rho_\ell$ on its shield, radius $b$. We take one fact as given
today: the charge on a conductor sits on its surface, with none in the metal.
Here that means the outer surface of the inner conductor and the inner surface
of the shield. Lesson 24 derives it from the zero field inside a conductor. The
line has the same cylindrical symmetry as the line charge, so we use the
same closed cylinder of radius $\rho$ and length $L$, and only its side
contributes: $2\pi\rho L\ D_\rho = Q_\text{encl}$. Each figure draws that
cylinder in cross section as a dashed purple circle. All that changes from one
region to the next is the charge enclosed.

- **Inside the inner conductor**, $\rho < a$: the charge is all on the surface
  at $\rho = a$, so the cylinder encloses none, and the field is zero.
- **Between the conductors**, $a < \rho < b$: the cylinder encloses $\rho_\ell L$,
  exactly as for the line charge, and the field, in teal, falls as $1/\rho$
  in the dielectric.
- **Outside the shield**, $\rho > b$: the cylinder encloses
  $\rho_\ell L - \rho_\ell L = 0$, and the field is zero.

Collected, the field of the coaxial line is

$$\mathbf{E} = \begin{cases} 0, & \rho < a \\ \hat{\boldsymbol{\rho}}\  \dfrac{\rho_\ell}{2\pi\epsilon\rho}, & a < \rho < b \\ 0, & \rho > b \end{cases}$$

The field exists only in the dielectric between the conductors. That is why a
coaxial cable neither radiates nor picks up interference from its
surroundings, and it is the field that Lesson 25 integrates to find the
cable's capacitance $C'$.
::::

::::{frame} Worked Example: The Field in RG-58
:::{present}
<img src="../../viz/img/L20-rg58.svg"
     alt="The electric field in RG-58 against distance from the axis, for 1 nanocoulomb per meter. It is zero inside the inner conductor, 19.7 kilovolts per meter at its surface, falls as one over rho to 5.42 kilovolts per meter at the shield, and is zero beyond."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} RG-58 has $a = 0.405$ mm, $b = 1.475$ mm, and $\epsilon_r = 2.25$. Its inner conductor carries $\rho_\ell = 1$ nC/m.
$$E(\rho) = \frac{\rho_\ell}{2\pi\epsilon_r\epsilon_0\ \rho}$$
:::
:::{step} At $\rho = a$, the surface of the inner conductor, the field is largest.
$$\begin{aligned} \class{q1}{E(a)} &= \frac{10^{-9}}{2\pi (2.25)(8.854\times10^{-12})(0.405\times10^{-3})} \\ &= \class{q1}{19.7\ \text{kV/m}} \end{aligned}$$
:::
:::{step} Since $E \propto 1/\rho$, the field at the shield is smaller by the ratio of the radii.
:class: result
$$\class{q2}{E(b)} = E(a)\ \frac{a}{b} = \class{q2}{5.42\ \text{kV/m}}$$
:::
:::{takeaway}
The field is strongest at the surface of the inner conductor, so an overdriven cable breaks down there first.
:::

:::{admonition} Worked example — the field inside RG-58
:class: tip
RG-58 from Lesson 6 has an inner conductor of radius $a = 0.405$ mm, a shield
of radius $b = 1.475$ mm, and a polyethylene dielectric with
$\epsilon_r = 2.25$. Suppose the inner conductor carries $\rho_\ell = 1$ nC per
meter. Between the conductors,

$$E(\rho) = \frac{\rho_\ell}{2\pi\epsilon_r\epsilon_0\ \rho}$$

At the surface of the inner conductor, $\rho = a$:

$$E(a) = \frac{1 \times 10^{-9}}{2\pi \times 2.25 \times 8.854\times10^{-12} \times 0.405\times10^{-3}} = 1.97 \times 10^{4}\ \text{V/m} = 19.7\ \text{kV/m}$$

Since $E \propto 1/\rho$, the field at the shield is smaller by the ratio of
the radii:

$$E(b) = 19.7 \times \frac{0.405}{1.475} = 5.42\ \text{kV/m}$$

The field is strongest at the surface of the inner conductor, which is where a
cable breaks down first when it is driven too hard. Lesson 25 integrates this
field from $a$ to $b$ to find the voltage between the conductors.
:::
::::

::::{frame} A Cylinder of Volume Charge
:::{present}
<img src="../../viz/img/L20-rod-surface.svg"
     alt="A long cylinder of radius a filled with volume charge. Inside it sits a dashed cylindrical Gaussian surface of radius rho and length L. Shading and the label Q enclosed show the charge inside the Gaussian surface, and D points radially outward through its side."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The symmetry is the line charge's, so we use the same closed cylinder, and only its side carries flux.
$$\oint_S \mathbf{D} \cdot d\mathbf{s} = \class{q1}{2\pi\rho L}\ D_\rho$$
:::
:::{step} The enclosed charge is the integral of $\rho_v$ over the volume inside the Gaussian cylinder. Here $\rho < a$.
$$\begin{aligned} \class{q2}{Q_\text{encl}} &= \int_0^L\!\!\int_0^{2\pi}\!\!\int_0^{\rho} \rho_v\ \rho'\ d\rho'\ d\phi\ dz \\ &= \rho_v\ \pi \rho^2 L \end{aligned}$$
:::
:::{step} The enclosed charge grows as $\rho^2$ and the area as $\rho$, so the field grows in proportion to $\rho$.
:class: result
$$\class{q1}{2\pi\rho L}\ D_\rho = \class{q2}{\rho_v\ \pi\rho^2 L} \quad\Rightarrow\quad \mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_v\ \rho}{2\epsilon}$$
:::

Now the charge fills a volume: an infinitely long cylinder of radius $a$
carries a uniform volume charge density $\rho_v$, in C/m³. The symmetry is
cylindrical again, so the Gaussian surface is the same closed cylinder and the
left side is again $2\pi\rho L\ D_\rho$. The figure draws the Gaussian
cylinder in purple and the charge it encloses in teal. The charge enclosed is
the integral of $\rho_v$ over the part of the charged region inside the
Gaussian cylinder. For a Gaussian cylinder inside the charge, $\rho < a$,
using $\rho'$ for the integration variable,

$$Q_\text{encl} = \int_0^L\!\!\int_0^{2\pi}\!\!\int_0^{\rho} \rho_v\  \rho'\  d\rho'\  d\phi\  dz = \rho_v \cdot \frac{\rho^2}{2} \cdot 2\pi \cdot L = \rho_v \pi \rho^2 L$$

Inside the charge, the enclosed charge grows as $\rho^2$ while the area grows
as $\rho$, so the field grows in proportion to $\rho$ and is zero on the axis.
::::

::::{frame} Inside and Outside the Cylinder
:class: figure-first

:::{present}
<img src="../../viz/img/L20-rod.svg"
     alt="Electric field against distance from the axis for a uniformly charged cylinder of radius a. The field rises linearly inside the charge to its largest value at the surface, and falls as one over rho outside."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Inside the charge, $\rho < a$, the field rises from zero on the axis.
$$\class{q1}{\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_v\ \rho}{2\epsilon}}$$
:::
:::{step} Outside, $\rho > a$, the radial integral stops at $a$, and the enclosed charge stops growing.
$$2\pi\rho L\ D_\rho = \rho_v\ \pi a^2 L$$
:::
:::{step} The field outside is that of a line charge with $\rho_\ell = \rho_v\ \pi a^2$.
:class: result
$$\class{q2}{\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_v\ a^2}{2\epsilon\rho}}$$
:::
:::{takeaway}
Both expressions give $\rho_v a/2\epsilon$ at $\rho = a$, so the field is continuous at the edge of the charge.
:::

For a Gaussian cylinder outside the charge, $\rho > a$, the radial integral
stops at $a$, where the charge ends, and gives
$Q_\text{encl} = \rho_v \pi a^2 L$. The left side is still
$2\pi\rho L\ D_\rho$, so

$$\mathbf{E} = \hat{\boldsymbol{\rho}}\ \frac{\rho_v\ a^2}{2\epsilon\rho}$$

Outside, the enclosed charge stops growing at $\rho_v\pi a^2 L$, and the field
is that of a line charge with $\rho_\ell = \rho_v\pi a^2$. The figure plots
both results, divided by the field at the surface, with the field inside in
purple and the field outside in teal. The two expressions agree at
$\rho = a$, where both give $\rho_v a/2\epsilon$, so the field is continuous
at the edge of the charge.
::::

::::{frame} Example Problem: A Charge Inside a Charged Shell
:::{present}
A point charge $Q = 4\ \text{nC}$ sits at the origin in free space. A thin spherical shell of radius $a = 10\ \text{cm}$, centered on it, carries $\rho_s = -50\ \text{nC/m}^2$.

Find $\mathbf{E}$ at $r = 5\ \text{cm}$ and at $r = 20\ \text{cm}$.

<img src="../../viz/img/L20-shell-problem.svg"
     alt="A positive point charge Q at the center of a spherical shell of radius a that carries surface charge. One field point lies inside the shell, 5 centimeters from the center, and one outside it, 20 centimeters from the center."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
We follow the four steps. The point charge and the uniform shell both look the
same from every direction, so $\mathbf{D} = \hat{\mathbf{r}}\ D_r(r)$. The
Gaussian surface is a sphere of radius $r$ centered on the origin, and on it
the flux is

$$\oint_S \mathbf{D} \cdot d\mathbf{s} = 4\pi r^2 D_r$$

as it was for the point charge alone. Only the enclosed charge changes from
one region to the next.

Inside the shell, at $r = 5\ \text{cm}$, the sphere encloses the point charge
and none of the shell, so $Q_\text{encl} = Q$:

$$\begin{aligned} 4\pi r^2 D_r &= Q \\ D_r &= \frac{4 \times 10^{-9}}{4\pi(0.05)^2} = 127\ \text{nC/m}^2 \\ \mathbf{E} = \frac{\mathbf{D}}{\epsilon_0} &= \hat{\mathbf{r}}\ \frac{127 \times 10^{-9}}{8.854 \times 10^{-12}} = 14.4\ \hat{\mathbf{r}}\ \text{kV/m} \end{aligned}$$

The shell contributes nothing to the field here. Lesson 19 found by
integration that a uniform shell produces no field inside itself, and Gauss's
law gives the same result from the enclosed charge alone.

Outside the shell, at $r = 20\ \text{cm}$, the sphere encloses the shell as
well. The shell's total charge is its density times its area:

$$\begin{aligned} Q_\text{shell} &= \rho_s\ 4\pi a^2 = (-50 \times 10^{-9})\ 4\pi(0.10)^2 = -6.28\ \text{nC} \\ Q_\text{encl} &= Q + Q_\text{shell} = 4 - 6.28 = -2.28\ \text{nC} \\ D_r &= \frac{-2.28 \times 10^{-9}}{4\pi(0.20)^2} = -4.54\ \text{nC/m}^2 \\ \mathbf{E} &= \hat{\mathbf{r}}\ \frac{-4.54 \times 10^{-9}}{8.854 \times 10^{-12}} = -513\ \hat{\mathbf{r}}\ \text{V/m} \end{aligned}$$

The field points outward inside the shell and inward outside it. The shell
holds more negative charge than the point charge holds positive, so from
outside the pair looks like a negative point charge of $-2.28\ \text{nC}$. At
$r = a$ the field jumps, because the Gaussian sphere encloses the whole shell
charge as soon as $r$ exceeds $a$.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Electric flux $\Psi$ | $\int_S \mathbf{D}\cdot d\mathbf{s}$, outward normal on a closed surface | coulombs |
| Gauss's law | Net flux out of a closed surface equals the charge inside | $\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{encl}$ |
| Why it holds | Point-charge flux is $Q/4\pi$ per steradian | $4\pi$ sr inside, 0 outside |
| Point charge | Sphere | $E = \frac{Q}{4\pi\epsilon r^2}$ |
| Line charge | Closed cylinder; top and bottom give zero | $E = \frac{\rho_\ell}{2\pi\epsilon\rho}$ |
| Sheet | Pillbox; the sides give zero | $E = \frac{\rho_s}{2\epsilon}$, at every distance |
| Coaxial line | Field only between the conductors | $\frac{\rho_\ell}{2\pi\epsilon\rho}$ for $a < \rho < b$ |
| Cylinder of $\rho_v$ | Grows inside, line-charge field outside | $\frac{\rho_v\rho}{2\epsilon}$, then $\frac{\rho_v a^2}{2\epsilon\rho}$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L20_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L20_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 21**: shrink the Gaussian surface to a point, and Gauss's law becomes $\nabla \cdot \mathbf{D} = \rho_v$.
- **Lesson 25**: the coax field gives the capacitance per meter, $C'$.
:::

Today Gauss's law came out of Coulomb's law and the geometry of solid angle,
and symmetry turned it into a quick way to find the field. The integral form
relates the field on a surface to the charge in a whole volume. Lesson 21
shrinks that volume to a single point, using the divergence theorem from
Lesson 17, and gets the **differential form**, which reads the charge density
at any point directly from the field. Lesson 25 returns to today's coaxial
field and derives the capacitance per meter, $C'$, that Lesson 6 quoted for
RG-58.

Before Lesson 21, read sections 5.7 and 5.8 of Ellingson, *Electromagnetics*,
Vol. 1, and review the divergence and the divergence theorem from Lesson 17.
::::
