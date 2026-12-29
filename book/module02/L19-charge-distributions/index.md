---
frame_view: true
---

# L19 - Surface and Volume Charge

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Surface and Volume Charge</h1>

<div class="title-rule"></div>

Today we integrate Coulomb's law over a ring, a disk, a sheet, and a sphere.

Module 2: Electrostatics · Lesson 19

<div class="title-hero"><img src="../../viz/img/L19-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'">
  <li>I can apply Coulomb's Law to use direct integration to calculate the electric field due to charge density in various geometries, including rectangular, cylindrical, and spherical coordinate systems.</li>
</ol>

:::{depth}
Lesson 18 built the field of any charge distribution as an integral of
Coulomb's law, and evaluated it for a straight line of charge. Today we apply
the same three steps to the other shapes the course returns to: a ring of
charge, a disk, an infinite sheet, a flat strip, a spherical shell, and a
solid sphere. The ring and the disk take cylindrical coordinates, the strip
takes rectangular coordinates, and the spheres take spherical coordinates.
Each shows a different way that symmetry cancels part of the integral before
we evaluate it. The results are worth remembering, because Lesson 20 reaches
several of them again with far less work.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 18: direct integration.** Each element $dQ$ is a point charge:

$$\mathbf{E}(\mathbf{r}) = \int \frac{\mathbf{R}\ dQ}{4\pi\epsilon R^3}, \qquad \mathbf{R} = \mathbf{r} - \mathbf{r}'$$

1. Draw the picture and choose coordinates.
2. Write $dQ$ and $\mathbf{R}$.
3. Use symmetry, then integrate each component.
:::

Lesson 18 treated each small piece of a charge distribution as a point charge
$dQ$ at the source point $\mathbf{r}'$, and added their fields at the field
point $\mathbf{r}$ with an integral. The three steps never change. The work
is in choosing coordinates that fit the shape, so that the limits of the
integral are constants, and in finding the components that cancel. For a
finite line of charge, the axial components canceled in pairs and left a
field pointing straight out from the line; as the line grew long, it became
$\rho_\ell/2\pi\epsilon\rho$.
::::

::::{frame} On the Axis of a Ring, Every Element Is the Same Distance Away
:class: big-figure

:::{present}
<img src="../../viz/img/L19-ring.svg"
     alt="A ring of radius a in the xy plane carrying line charge. An element dQ at angle phi prime and the element opposite it each produce a field at height h on the z axis. The vector R runs from the element to the field point, and the sum of the two fields points along z."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An element of the ring at angle $\phi'$ has length $a\ d\phi'$, so it holds the charge $\class{q2}{dQ}$.
$$\class{q2}{dQ} = \rho_\ell\ a\ d\phi'$$
:::
:::{step} The vector $\class{q1}{\mathbf{R}}$ runs from the element, at $a\ \hat{\boldsymbol{\rho}}'$, to the field point, at $h\ \hat{\mathbf{z}}$.
$$\class{q1}{\mathbf{R}} = -a\ \hat{\boldsymbol{\rho}}' + h\ \hat{\mathbf{z}}$$
:::
:::{step} Every element is the same distance from the field point, so $R$ is a constant.
$$R = \sqrt{a^2 + h^2}$$
:::
:::{step} The element opposite produces a field with the opposite radial part, so the radial parts cancel in pairs and the $z$ parts add.
:class: result
:::

A ring of radius $a$ lies in the $xy$ plane, centered on the origin, and
carries a uniform line charge $\rho_\ell$. We want the field at height $h$ on
the $z$ axis. The shape is a circle, so we use cylindrical coordinates. An
element of the ring at angle $\phi'$ has length $a\ d\phi'$, so it holds
$dQ = \rho_\ell\ a\ d\phi'$. The field point is
$\mathbf{r} = h\ \hat{\mathbf{z}}$ and the element is at
$\mathbf{r}' = a\ \hat{\boldsymbol{\rho}}'$, so
$\mathbf{R} = -a\ \hat{\boldsymbol{\rho}}' + h\ \hat{\mathbf{z}}$. Every
element is the same distance from the field point, so $R$ is a constant. The
prime on $\hat{\boldsymbol{\rho}}'$ matters: it is the radial direction at the
element, and it changes as the element moves around the ring. The figure
draws the element in teal and $\mathbf{R}$ in purple, with the element
opposite it faded. The fields of the two elements have opposite radial parts,
which cancel, and equal $z$ parts, which add.
::::

::::{frame} The Radial Terms Integrate to Zero Around the Ring
:class: chain

:::{step} We start from the integral of Lesson 18 and substitute $dQ$ and $\mathbf{R}$. $R$ is constant, so it comes outside the integral.
$$\begin{aligned} \mathbf{E} &= \int \frac{\mathbf{R}\ dQ}{4\pi\epsilon R^3} \\ &= \frac{\rho_\ell\ a}{4\pi\epsilon R^3}\int_0^{2\pi}\left(-a\ \hat{\boldsymbol{\rho}}' + h\ \hat{\mathbf{z}}\right)d\phi' \end{aligned}$$
:::
:::{step} $\hat{\boldsymbol{\rho}}'$ changes direction around the ring, so we write it in the constant Cartesian unit vectors. Over a full turn it integrates to zero.
$$\int_0^{2\pi}\hat{\boldsymbol{\rho}}'\ d\phi' = \int_0^{2\pi}\left(\hat{\mathbf{x}}\cos\phi' + \hat{\mathbf{y}}\sin\phi'\right)d\phi' = 0$$
:::
:::{step} $\hat{\mathbf{z}}$ does not depend on $\phi'$, so its term integrates to $2\pi h\ \hat{\mathbf{z}}$, and $R^3 = (a^2 + h^2)^{3/2}$.
:class: result
$$\mathbf{E} = \hat{\mathbf{z}}\ \frac{\rho_\ell\ a\ h}{2\epsilon\left(a^2 + h^2\right)^{3/2}}$$
:::
:::{takeaway}
Far from the ring, $h \gg a$, the field becomes $Q/4\pi\epsilon h^2$ with $Q = 2\pi a\rho_\ell$, which is the field of a point charge.
:::

Since $R$ is constant, everything but $\mathbf{R}$ comes outside the integral.
The $\hat{\mathbf{z}}$ term is the simpler one: $\hat{\mathbf{z}}$ does not
depend on $\phi'$, and its integral is $2\pi h\ \hat{\mathbf{z}}$. The
$\hat{\boldsymbol{\rho}}'$ term needs care. Because
$\hat{\boldsymbol{\rho}}'$ changes direction around the ring, it cannot come
outside the integral; we first write it in Cartesian unit vectors, which are
constant: $\hat{\boldsymbol{\rho}}' = \hat{\mathbf{x}}\cos\phi' + \hat{\mathbf{y}}\sin\phi'$.
Over a full turn, both $\cos\phi'$ and $\sin\phi'$ integrate to zero, which
is the symmetry argument of the previous frame in algebra. The $2\pi$ from
the $z$ term cancels against the $4\pi$, leaving the result.

Two limits check it. At the center of the ring, $h = 0$, the field is zero,
because every element has an opposite one at the same distance. Far from the
ring, $h \gg a$, the denominator becomes $2\epsilon h^3$ and the field becomes
$\rho_\ell a/2\epsilon h^2$. The ring holds the total charge
$Q = 2\pi a\rho_\ell$, so this is $Q/4\pi\epsilon h^2$, the field of a point
charge.
::::

::::{frame} Worked Example: A Quarter of the Ring
:::{present}
<img src="../../viz/img/L19-quarter-ring.svg"
     alt="The ring with only the quarter in the first quadrant charged. The field at height h on the z axis has a part in the xy plane, pointing away from the charged quarter, and a part along z."
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Only the quarter $0 \le \phi' \le \pi/2$ carries charge. $dQ$ and $\mathbf{R}$ are the same as for the full ring, and only the limits change.
$$\mathbf{E} = \frac{\rho_\ell\ a}{4\pi\epsilon R^3}\int_0^{\pi/2}\left(-a\ \hat{\boldsymbol{\rho}}' + h\ \hat{\mathbf{z}}\right)d\phi'$$
:::
:::{step} The radial term no longer cancels, because no charge sits on the opposite side.
$$\int_0^{\pi/2}\left(\hat{\mathbf{x}}\cos\phi' + \hat{\mathbf{y}}\sin\phi'\right)d\phi' = \hat{\mathbf{x}} + \hat{\mathbf{y}}$$
:::
:::{step} The $\hat{\mathbf{z}}$ term integrates to $\pi h/2$, and the field leans away from the charged quarter.
:class: result
$$\mathbf{E} = \frac{\rho_\ell\ a}{4\pi\epsilon R^3}\left(\class{q1}{-a\ \hat{\mathbf{x}} - a\ \hat{\mathbf{y}}} + \class{q2}{\frac{\pi h}{2}\ \hat{\mathbf{z}}}\right)$$
:::

:::{admonition} Worked example — a quarter of the ring
:class: tip
Keep the ring, but charge only the quarter in the first quadrant,
$0 \le \phi' \le \pi/2$. Steps 1 and 2 do not change: $dQ$ and $\mathbf{R}$
are the same as for the full ring, and $R = \sqrt{a^2 + h^2}$ is still a
constant. Only the limits change.

The $\hat{\mathbf{z}}$ term integrates to $(\pi/2)\ h\ \hat{\mathbf{z}}$. The
radial term no longer cancels, because there is no charge on the opposite
side to balance it:

$$\int_0^{\pi/2}\left(\hat{\mathbf{x}}\cos\phi' + \hat{\mathbf{y}}\sin\phi'\right)d\phi' = \hat{\mathbf{x}}\Big[\sin\phi'\Big]_0^{\pi/2} + \hat{\mathbf{y}}\Big[-\cos\phi'\Big]_0^{\pi/2} = \hat{\mathbf{x}} + \hat{\mathbf{y}}$$

Multiplying by $-a$ and collecting terms gives

$$\mathbf{E} = \frac{\rho_\ell\ a}{4\pi\epsilon\left(a^2 + h^2\right)^{3/2}}\left(-a\ \hat{\mathbf{x}} - a\ \hat{\mathbf{y}} + \frac{\pi h}{2}\ \hat{\mathbf{z}}\right)$$

The figure draws the part of the field in the $xy$ plane in purple and the
part along $z$ in teal. The field leans away from the charged quarter, toward
$-\hat{\mathbf{x}}$ and $-\hat{\mathbf{y}}$. For a partial ring we must write
$\hat{\boldsymbol{\rho}}'$ in Cartesian components, because the integral of
the radial term gives the part of the field that symmetry no longer removes.
:::
::::

::::{frame} A Disk Is a Stack of Rings
:class: big-figure

:::{present}
<img src="../../viz/img/L19-disk.svg"
     alt="A disk of radius a carrying surface charge, cut into thin rings of radius rho prime and width d rho prime. The vector R runs from an element dQ on one ring to the field point at height h on the z axis, where the field points along z."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The area element in cylindrical coordinates is $\rho'\ d\rho'\ d\phi'$, from Lesson 17.
$$\class{q2}{dQ} = \rho_s\ \rho'\ d\rho'\ d\phi'$$
:::
:::{step} $\class{q1}{\mathbf{R}}$ is the ring's, with the fixed radius $a$ replaced by the variable $\rho'$.
$$\class{q1}{\mathbf{R}} = -\rho'\ \hat{\boldsymbol{\rho}}' + h\ \hat{\mathbf{z}}, \qquad R = \sqrt{\rho'^2 + h^2}$$
:::
:::{step} The elements at one $\rho'$ form a ring of width $d\rho'$, so the radial parts cancel and the field points along $z$.
:class: result
:::

Now fill the ring in. A disk of radius $a$ in the $xy$ plane carries a uniform
surface charge $\rho_s$, and we want the field at height $h$ on its axis. The
area element in cylindrical coordinates is $ds = \rho'\ d\rho'\ d\phi'$, from
Lesson 17, so $dQ = \rho_s\ \rho'\ d\rho'\ d\phi'$. The element sits at
$\mathbf{r}' = \rho'\ \hat{\boldsymbol{\rho}}'$, so
$\mathbf{R} = -\rho'\ \hat{\boldsymbol{\rho}}' + h\ \hat{\mathbf{z}}$. This is
the ring's setup with the fixed radius $a$ replaced by the variable $\rho'$,
and that is the useful way to see the disk: a stack of concentric rings, each
of width $d\rho'$, and each already solved. The figure shades one of them.
::::

::::{frame} Integrating over the Disk
:class: chain

:::{step} The radial term integrates to zero over $\phi'$, as it did for the ring, so only $E_z$ remains.
$$E_z = \frac{\rho_s\ h}{4\pi\epsilon}\int_0^{2\pi}\!d\phi'\int_0^a \frac{\rho'\ d\rho'}{\left(\rho'^2 + h^2\right)^{3/2}}$$
:::
:::{step} The $\phi'$ integral gives $2\pi$, and we substitute $u = \rho'^2 + h^2$, with $du = 2\rho'\ d\rho'$.
$$= \frac{\rho_s\ h}{4\epsilon}\int_{h^2}^{a^2 + h^2} u^{-3/2}\ du$$
:::
:::{step} The antiderivative of $u^{-3/2}$ is $-2u^{-1/2}$.
$$= \frac{\rho_s\ h}{2\epsilon}\left[-\frac{1}{\sqrt{u}}\right]_{h^2}^{a^2 + h^2} = \frac{\rho_s\ h}{2\epsilon}\left(\frac{1}{h} - \frac{1}{\sqrt{a^2 + h^2}}\right)$$
:::
:::{step} We multiply through by $h$, which gives the field at a height $h > 0$ above the disk.
:class: result
$$\mathbf{E} = \hat{\mathbf{z}}\ \frac{\rho_s}{2\epsilon}\left(1 - \frac{h}{\sqrt{a^2 + h^2}}\right)$$
:::

The radial term integrates to zero over $\phi'$, exactly as it did for the
ring, so only $E_z$ remains, with integrand
$\rho_s\ h\ \rho'/4\pi\epsilon(\rho'^2 + h^2)^{3/2}$. The $\phi'$ integral
gives $2\pi$. For the $\rho'$ integral, we substitute $u = \rho'^2 + h^2$;
then $\rho'\ d\rho' = du/2$, the limits $\rho' = 0$ and $\rho' = a$ become
$u = h^2$ and $u = a^2 + h^2$, and $\int u^{-3/2}\ du/2 = -u^{-1/2}$. At the
lower limit the bracket is $-1/h$, and at the upper limit it is
$-1/\sqrt{a^2 + h^2}$, so the difference is $1/h - 1/\sqrt{a^2 + h^2}$.
Multiplying by $h$ gives the result for a point above the disk, $h > 0$.
Below it, the field points along $-\hat{\mathbf{z}}$ with the same magnitude.
::::

::::{frame} Near and Far from the Disk
:class: figure-first

:::{present}
<img src="../../viz/img/L19-disk-field.svg"
     alt="The field on the axis of a disk, divided by the sheet field, against height over radius. It starts at 1 at the surface, matching the infinite sheet, and falls toward the field of a point charge with the same total charge, which it matches within 5 percent beyond four radii."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} As $a \to \infty$ the disk becomes an **infinite sheet**, and its field does not depend on distance.
$$\mathbf{E} = \pm\hat{\mathbf{z}}\ \class{q1}{\frac{\rho_s}{2\epsilon}}$$
:::
:::{step} Far away, $h \gg a$, we use the binomial approximation $(1 + x)^{-1/2} \approx 1 - x/2$ with $x = a^2/h^2$.
$$\frac{h}{\sqrt{a^2 + h^2}} \approx 1 - \frac{a^2}{2h^2}$$
:::
:::{step} The disk's field becomes the field of a point charge $Q = \pi a^2\rho_s$.
:class: result
$$E_z \approx \frac{\rho_s}{2\epsilon}\cdot\frac{a^2}{2h^2} = \class{q2}{\frac{\pi a^2\rho_s}{4\pi\epsilon h^2}}$$
:::
:::{takeaway}
The disk's field is 16% below the point charge's at $h = 2a$, 8% below at $3a$, and 4.5% below at $4a$.
:::

As $a$ grows without bound, $h/\sqrt{a^2 + h^2} \to 0$, and the field above
the disk becomes $\rho_s/2\epsilon$. The distance $h$ no longer appears: the
field of an infinite sheet of charge is the same everywhere on
each side, pointing away from a positive sheet, along $+\hat{\mathbf{z}}$
above it and $-\hat{\mathbf{z}}$ below. Moving away from an infinite sheet,
you see a larger area of it, and that exactly balances the inverse-square law.
A real sheet counts as infinite when the field point is much closer to it than
to its edges. Two such sheets with opposite charges make a parallel-plate
capacitor: their fields cancel outside and add to $\rho_s/\epsilon$ between
the plates. Lesson 25 reaches the same $\rho_s/\epsilon$ from the boundary
condition at a conductor.

The figure plots the disk's field divided by the sheet field
$\rho_s/2\epsilon$, with the sheet in purple and the point charge in teal.
Close to the surface, $h \ll a$, the disk looks infinite and the ratio is 1.
Far away, the disk looks like a point. To show that from the
result, we write $h/\sqrt{a^2 + h^2} = (1 + a^2/h^2)^{-1/2}$ and expand with
the binomial approximation $(1 + x)^{-1/2} \approx 1 - x/2$ for small $x$. The
field becomes $(\rho_s/2\epsilon)(a^2/2h^2) = \rho_s a^2/4\epsilon h^2$, and
multiplying top and bottom by $\pi$ shows the total charge
$Q = \pi a^2\rho_s$ over $4\pi\epsilon h^2$: the field of a point charge. The
approach is gradual. The disk's field is 16% below the point charge's at
$h = 2a$, 8% below at $h = 3a$, and 4.5% below at $h = 4a$. One result covers
the whole range, and its two limits are the two simplest fields we know.
::::

::::{frame} A Strip Has Straight Edges, So We Use Rectangular Coordinates
:class: big-figure

:::{present}
<img src="../../viz/img/L19-strip.svg"
     alt="A flat strip of width w in the xy plane, running without end along y and carrying surface charge. The vector R runs from an element dQ at x prime, y prime to a field point at height h on the z axis, where the field points along z."
     style="max-width: 480px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The area element is $dx'\ dy'$, with no metric factor.
$$\class{q2}{dQ} = \rho_s\ dx'\ dy'$$
:::
:::{step} $\class{q1}{\mathbf{R}}$ runs from the element, at $x'\ \hat{\mathbf{x}} + y'\ \hat{\mathbf{y}}$, to the field point, at $h\ \hat{\mathbf{z}}$.
$$\class{q1}{\mathbf{R}} = -x'\ \hat{\mathbf{x}} - y'\ \hat{\mathbf{y}} + h\ \hat{\mathbf{z}}$$
:::
:::{step} Its length depends on both $x'$ and $y'$, so $R$ stays inside the integral.
$$R = \sqrt{x'^2 + y'^2 + h^2}$$
:::
:::{step} For every element at $(x', y')$ there is one at $(-x', -y')$, so the $x$ and $y$ components cancel in pairs.
:class: result
:::

A flat shape with straight edges calls for rectangular coordinates. A strip of
width $w$ lies in the $xy$ plane, centered on the $y$ axis, so it covers
$-w/2 \le x' \le w/2$ and runs without end along $y$. It carries a uniform
surface charge $\rho_s$, and we want the field at height $h$ on the $z$ axis.
The trace of a circuit board is a strip like this one. The area element is
$ds = dx'\ dy'$, with no metric factor, so $dQ = \rho_s\ dx'\ dy'$. The
element sits at $\mathbf{r}' = x'\ \hat{\mathbf{x}} + y'\ \hat{\mathbf{y}}$
and the field point at $\mathbf{r} = h\ \hat{\mathbf{z}}$, which gives
$\mathbf{R}$. The Cartesian unit vectors are constant, so nothing needs
converting. For every element at $(x', y')$ there is one at $(-x', -y')$, and
the $x$ and $y$ components of their fields cancel. Only $E_z$ remains.
::::

::::{frame} We Integrate Along the Strip, Then Across It
:class: chain

:::{step} Only $E_z$ survives, and the $z$ component of $\mathbf{R}$ is $h$.
$$E_z = \frac{\rho_s\ h}{4\pi\epsilon}\int_{-w/2}^{w/2}\!\int_{-\infty}^{\infty}\frac{dy'\ dx'}{\left(x'^2 + y'^2 + h^2\right)^{3/2}}$$
:::
:::{step} The inner integral is the line-charge integral of Lesson 18, which gives $2/(x'^2 + h^2)$.
$$= \frac{\rho_s\ h}{4\pi\epsilon}\int_{-w/2}^{w/2}\frac{2\ dx'}{x'^2 + h^2}$$
:::
:::{step} From a table of integrals, the antiderivative of $1/(x'^2 + h^2)$ is $(1/h)\tan^{-1}(x'/h)$. The two limits give equal and opposite values.
:class: result
$$= \frac{\rho_s}{2\pi\epsilon}\left[\tan^{-1}\frac{x'}{h}\right]_{-w/2}^{w/2} = \frac{\rho_s}{\pi\epsilon}\tan^{-1}\frac{w}{2h}$$
:::
:::{takeaway}
For $w \gg h$ the strip gives the sheet's $\rho_s/2\epsilon$, and for $w \ll h$ a line's $\rho_s w/2\pi\epsilon h$.
:::

The $z$ component of $\mathbf{R}$ is $h$, so the integrand is
$\rho_s\ h/4\pi\epsilon R^3$. We integrate over $y'$ first, holding $x'$
fixed. With $b^2 = x'^2 + h^2$, the inner integral is the one Lesson 18 solved
for the line charge, with antiderivative $y'/b^2\sqrt{b^2 + y'^2}$. As
$y' \to \pm\infty$ that tends to $\pm 1/b^2$, so the inner integral is
$2/(x'^2 + h^2)$. That step has a physical reading: the charge at one value of
$x'$ is an infinite line charge of density $\rho_s\ dx'$, a distance $b$ from
the field point. The figure shades that line. For the $x'$ integral, the
antiderivative of $1/(x'^2 + h^2)$ is $(1/h)\tan^{-1}(x'/h)$, and the $1/h$
cancels the $h$ in front. The two limits give equal and opposite values, so
the bracket is $2\tan^{-1}(w/2h)$, and the field is

$$\mathbf{E} = \hat{\mathbf{z}}\ \frac{\rho_s}{\pi\epsilon}\tan^{-1}\frac{w}{2h}$$

The result has both limits we expect. For a wide strip, $w \gg h$, the inverse
tangent approaches $\pi/2$, and the field becomes $\rho_s/2\epsilon$, the
infinite sheet. For a narrow strip, $w \ll h$, $\tan^{-1}(w/2h) \approx w/2h$,
and the field becomes $\rho_s w/2\pi\epsilon h$, the field of an infinite line
with $\rho_\ell = \rho_s w$. Between them, a strip twice as wide as the height,
$w = 2h$, has $\tan^{-1}1 = \pi/4$ and gives $\rho_s/4\epsilon$, half the
sheet field.
::::

::::{frame} For a Spherical Shell, the Law of Cosines Gives R
:::{present}
<img src="../../viz/img/L19-shell.svg"
     alt="A sphere of radius a carrying surface charge, in cross section. The vector R runs from an element dQ at polar angle theta prime to a field point on the z axis at distance r from the center."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} By symmetry the field depends only on $r$, so we place the field point on the $z$ axis.
:::
:::{step} The area element on a sphere of radius $a$ is $a^2\sin\theta'\ d\theta'\ d\phi'$, from Lesson 17.
$$\class{q2}{dQ} = \rho_s\ a^2\sin\theta'\ d\theta'\ d\phi'$$
:::
:::{step} $\class{q1}{\mathbf{R}}$ closes a triangle with sides $a$ and $r$ and the angle $\theta'$ between them.
$$\class{q1}{R}^2 = r^2 + a^2 - 2ar\cos\theta'$$
:::
:::{step} The $z$ component of $\hat{\mathbf{r}}'$ is $\cos\theta'$, which gives the $z$ component of $\class{q1}{\mathbf{R}} = r\ \hat{\mathbf{z}} - a\ \hat{\mathbf{r}}'$.
:class: result
$$\class{q1}{R_z} = r - a\cos\theta'$$
:::

A spherical shell of radius $a$ carries a uniform surface charge $\rho_s$. By
symmetry the field can depend only on the distance $r$ from the center, so we
place the field point on the $z$ axis, $\mathbf{r} = r\ \hat{\mathbf{z}}$, and
lose nothing. The shape calls for spherical coordinates. From Lesson 17, the
area element on a sphere of radius $a$ is $a^2\sin\theta'\ d\theta'\ d\phi'$.
The element at polar angle $\theta'$ is a distance $R$ from the field point,
and the triangle formed by the center, the element, and the field point has
sides $a$ and $r$ with the angle $\theta'$ between them, so the law of
cosines gives $R^2$. The vector itself is
$\mathbf{R} = r\ \hat{\mathbf{z}} - a\ \hat{\mathbf{r}}'$. From Lesson 17,
the $z$ component of the unit vector $\hat{\mathbf{r}}'$ is $\cos\theta'$, so
the $z$ component of $\mathbf{R}$ is $R_z = r - a\cos\theta'$.
::::

::::{frame} Only the z Component Survives
:class: chain

:::{step} On each ring of constant $\theta'$ the components perpendicular to the axis cancel, so only $E_z$ survives. The $\phi'$ integral gives $2\pi$.
$$E_z = \frac{\rho_s\ a^2}{2\epsilon}\int_0^{\pi}\frac{\left(r - a\cos\theta'\right)\sin\theta'\ d\theta'}{\left(r^2 + a^2 - 2ar\cos\theta'\right)^{3/2}}$$
:::
:::{step} We let $u = R^2$, the squared distance. Its differential holds the $\sin\theta'\ d\theta'$ of the integrand.
$$u = r^2 + a^2 - 2ar\cos\theta', \qquad du = 2ar\sin\theta'\ d\theta'$$
:::
:::{step} Solving for $a\cos\theta'$ gives the numerator. The limits $\theta' = 0$ and $\theta' = \pi$ become $u = (r - a)^2$ and $u = (r + a)^2$.
$$r - a\cos\theta' = \frac{r^2 - a^2 + u}{2r}$$
:::
:::{step} The factors $1/2ar$ and $1/2r$ combine with the constant in front, and the integrand splits into two powers of $u$.
:class: result
$$E_z = \frac{\rho_s\ a}{8\epsilon r^2}\int_{(r-a)^2}^{(r+a)^2}\left[\left(r^2 - a^2\right)u^{-3/2} + u^{-1/2}\right]du$$
:::

The elements at the same $\theta'$ form a ring around the $z$ axis, the dotted
band in the figure of the previous frame, and on each ring the components
perpendicular to the axis cancel, exactly as they did for the ring of charge.
Only $E_z$ survives. Its
integrand is $dQ$ times the $z$ component of $\mathbf{R}$, divided by
$4\pi\epsilon R^3$:

$$E_z = \frac{\rho_s\ a^2}{4\pi\epsilon}\int_0^{2\pi}\!\!\int_0^{\pi}\frac{\left(r - a\cos\theta'\right)\sin\theta'}{R^3}\ d\theta'\ d\phi'$$

Nothing in it depends on $\phi'$, so the $\phi'$ integral
gives $2\pi$, which cancels the $\pi$ in $4\pi$ and leaves a factor of 2 in
the denominator. One integral over $\theta'$ remains.

The right substitution turns that integral into powers of one variable. We
let $u$ be the squared distance $R^2$. Differentiating gives
$du = 2ar\sin\theta'\ d\theta'$, which holds the $\sin\theta'\ d\theta'$
already in the integrand. Solving the definition of $u$ for $a\cos\theta'$
gives $a\cos\theta' = (r^2 + a^2 - u)/2r$, so the numerator is
$r - a\cos\theta' = (r^2 - a^2 + u)/2r$. The limits follow from the cosine:
$\cos 0 = 1$ gives $u = (r - a)^2$, and $\cos\pi = -1$ gives $u = (r + a)^2$.
Collecting the factors $1/2ar$ from $du$ and $1/2r$ from the numerator gives
$1/4ar^2$, which multiplies the $\rho_s a^2/2\epsilon$ in front to give
$\rho_s a/8\epsilon r^2$. Dividing the numerator by $u^{3/2}$ splits the
integrand into two powers of $u$.
::::

::::{frame} The Lower Limit Depends on the Side of the Shell
:class: chain

:::{step} Both terms are powers of $u$, so we can write the antiderivative directly.
$$\left[-\frac{2\left(r^2 - a^2\right)}{\sqrt{u}} + 2\sqrt{u}\right]_{(r-a)^2}^{(r+a)^2}$$
:::
:::{step} At the upper limit $\sqrt{u} = r + a$, and we use $r^2 - a^2 = (r - a)(r + a)$.
$$-2(r - a) + 2(r + a) = 4a$$
:::
:::{step} At the lower limit $\sqrt{u}$ is the positive root of $(r - a)^2$. Outside the shell that root is $r - a$.
$$-2(r + a) + 2(r - a) = -4a$$
:::
:::{step} Inside the shell the positive root is $a - r$, and the first term changes sign.
$$2(r + a) + 2(a - r) = 4a$$
:::
:::{takeaway}
The integral is the upper value minus the lower value: $8a$ when the field point is outside the shell, and zero when it is inside.
:::

Both terms are powers of $u$, so the antiderivative is immediate. At the
upper limit, $\sqrt{u} = r + a$, and since $r^2 - a^2 = (r - a)(r + a)$, the
first term is $-2(r - a)$; adding $2(r + a)$ gives $4a$. At the lower limit,
$\sqrt{u}$ is the positive square root of $(r - a)^2$, which is $r - a$ when
the field point is outside the shell and $a - r$ when it is inside. That one
difference separates the two results. Outside, the first term is
$-2(r + a)$, and adding $2(r - a)$ gives $-4a$. Inside, the first term is
$+2(r + a)$, and adding $2(a - r)$ gives $+4a$.

| Limit | $\sqrt{u}$ | Value |
| :-- | :-- | :-- |
| upper | $r + a$ | $4a$ |
| lower, outside ($r > a$) | $r - a$ | $-4a$ |
| lower, inside ($r < a$) | $a - r$ | $4a$ |
::::

::::{frame} Outside and Inside the Shell
:class: compare

:::{step} Outside, $r > a$, the integral is $8a$. The shell acts as a point charge $Q = 4\pi a^2\rho_s$ at its center.
<img src="../../viz/img/L19-shell-outside.svg"
     alt="A shell of radius a in cross section, with a field point outside it at distance r from the center. The field there points straight away from the center.">

$$E_r = \frac{\rho_s\ a}{8\epsilon r^2}\cdot 8a = \frac{\rho_s\ a^2}{\epsilon r^2} = \frac{Q}{4\pi\epsilon r^2}$$
:::
:::{step} Inside, $r < a$, the integral is zero everywhere. The near patch is closer, the far patch holds more charge, and their fields cancel.
:class: result
<img src="../../viz/img/L19-shell-inside.svg"
     alt="A shell in cross section with a field point inside it, off center. A narrow cone from the field point cuts a small patch on the near side of the shell and a large patch on the far side, and the fields of the two patches at the field point are equal and opposite.">

$$E_r = \frac{\rho_s\ a}{8\epsilon r^2}\left(4a - 4a\right) = 0$$
:::

The field point is on the $z$ axis, where $\hat{\mathbf{z}}$ is the radial
direction $\hat{\mathbf{r}}$, so $E_z$ there is the radial component $E_r$,
and by symmetry the result holds in every direction. Outside the shell, the
integral is $8a$, and the field is
$\rho_s a^2/\epsilon r^2$. The total charge on the shell is its area times its
density, $Q = 4\pi a^2\rho_s$, so the field is $Q/4\pi\epsilon r^2$ along
$\hat{\mathbf{r}}$: exactly the field of a point charge $Q$ at the center.
Inside, the integral is zero, and so is the field, everywhere inside, not just
at the center. The second figure shows why. A narrow cone from the field
point cuts a small patch from the near side of the shell and a large patch
from the far side. The area of each patch grows as the square of its
distance, and the field of each unit of charge falls as the square of the
same distance, so the two fields are equal and opposite. Both results hold
only for a uniform shell. A closed metal
enclosure also has no static field inside it, but for a different reason: the
charge on a conductor moves until the field inside is zero, as Lesson 24
shows.
::::

::::{frame} A Solid Sphere Is a Nest of Shells
:class: figure-first

:::{present}
<img src="../../viz/img/L19-sphere-field.svg"
     alt="Field against distance from the center. For a solid sphere it rises linearly to a peak at the surface and falls as one over r squared outside. For a shell with the same total charge it is zero inside and identical outside."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The shell of radius $r'$ and thickness $dr'$ holds $dQ$, and only the shells smaller than $r$ contribute at $r$.
$$dQ = \rho_v\ 4\pi r'^2\ dr'$$
:::
:::{step} Inside the sphere, $r < a$, we integrate $r'$ from 0 to $r$, and the field grows in proportion to $r$.
$$\class{q1}{E_r = \int_0^{r}\frac{\rho_v\ 4\pi r'^2\ dr'}{4\pi\epsilon r^2} = \frac{\rho_v\ r}{3\epsilon}}$$
:::
:::{step} Outside, $r > a$, every shell contributes, and the sphere acts as a point charge at its center.
:class: result
$$\class{q2}{E_r = \int_0^{a}\frac{\rho_v\ 4\pi r'^2\ dr'}{4\pi\epsilon r^2} = \frac{\rho_v\ a^3}{3\epsilon r^2}}$$
:::
:::{takeaway}
A shell with the same total charge has the same field outside and none inside, so its field jumps at the surface. Lesson 24 explains the jump.
:::

A solid sphere of radius $a$ with uniform volume charge $\rho_v$ is a nest of
thin shells, and the shell result does the work. The shell between $r'$ and
$r' + dr'$ has area $4\pi r'^2$ and thickness $dr'$, so it holds
$dQ = \rho_v\ 4\pi r'^2\ dr'$. A shell smaller than $r$ acts at $r$ as a point
charge $dQ$ at the center, and a shell larger than $r$ contributes nothing.
Inside the sphere, only the shells with $r' < r$ count, and the field grows
in proportion to $r$, from zero at the center. Outside the sphere, every
shell is inside $r$, and we integrate $r'$ from 0 to $a$. The total charge is
$Q = \tfrac{4}{3}\pi a^3\rho_v$, so the field is again $Q/4\pi\epsilon r^2$.

The figure plots both results, divided by the field at the surface,
$Q/4\pi\epsilon a^2$, with the field inside in purple and the field outside
in teal. Outside, a solid sphere and a shell with the same total
charge are indistinguishable: both act as a point charge at the center. They
differ only inside. The shell's field, the dashed line, is zero everywhere
within it, and the
solid sphere's field rises linearly from zero at the center to its largest
value at the surface. The two branches meet at $r = a$, so the solid sphere's
field is continuous; the shell's jumps from zero to its full value at the
surface, because a surface charge is an infinitely thin layer. Lesson 24
explains that jump.
::::

::::{frame} Example Problem: The Field at the End of a Charged Tube
:::{present}
A tube of radius $a = 3$ cm, centered on the $z$ axis, runs from $z = 0$ to $z = L = 4$ cm in free space. Its wall carries $\rho_s = 10\ \text{nC/m}^2$.

Find $\mathbf{E}$ at the origin.

<img src="../../viz/img/L19-tube.svg"
     alt="A tube of radius a standing on the xy plane, centered on the z axis, with height L and surface charge on its wall. The field point is the origin, at the center of the tube's lower end."
     style="max-width: 300px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
We follow the lesson's three steps. The wall of the tube is a cylinder, so we
use cylindrical coordinates. From Lesson 17, the area element on a cylinder
of radius $a$ is $a\ d\phi'\ dz'$, so the element at angle $\phi'$ and height
$z'$ holds $dQ = \rho_s\ a\ d\phi'\ dz'$. The field point is the origin,
$\mathbf{r} = 0$, and the element is at
$\mathbf{r}' = a\ \hat{\boldsymbol{\rho}}' + z'\ \hat{\mathbf{z}}$, so

$$\mathbf{R} = \mathbf{r} - \mathbf{r}' = -a\ \hat{\boldsymbol{\rho}}' - z'\ \hat{\mathbf{z}}, \qquad R = \sqrt{a^2 + z'^2}$$

The elements at one height $z'$ form a ring, and over a full turn the
$\hat{\boldsymbol{\rho}}'$ term integrates to zero, as it did for the ring of
charge. Only $E_z$ remains, and the $z$ component of $\mathbf{R}$ is $-z'$.
The $\phi'$ integral gives $2\pi$. For the $z'$ integral we substitute
$u = a^2 + z'^2$, $du = 2z'\ dz'$, which is the substitution we used for the
disk:

$$\begin{aligned} E_z &= \frac{\rho_s\ a}{4\pi\epsilon_0}\int_0^{2\pi}\!d\phi'\int_0^L \frac{-z'\ dz'}{\left(a^2 + z'^2\right)^{3/2}} \\ &= -\frac{\rho_s\ a}{2\epsilon_0}\left[-\frac{1}{\sqrt{a^2 + z'^2}}\right]_0^L \\ &= -\frac{\rho_s\ a}{2\epsilon_0}\left(\frac{1}{a} - \frac{1}{\sqrt{a^2 + L^2}}\right) \\ &= -\frac{\rho_s}{2\epsilon_0}\left(1 - \frac{a}{\sqrt{a^2 + L^2}}\right) \end{aligned}$$

With $a = 3$ cm and $L = 4$ cm, $\sqrt{a^2 + L^2} = 5$ cm, and

$$\begin{aligned} \frac{\rho_s}{2\epsilon_0} &= \frac{10 \times 10^{-9}}{2(8.854 \times 10^{-12})} = 564.7\ \text{V/m} \\ \mathbf{E} &= -\hat{\mathbf{z}}\ (564.7\ \text{V/m})\left(1 - \frac{3}{5}\right) = -225.9\ \hat{\mathbf{z}}\ \text{V/m} \end{aligned}$$

The field points along $-\hat{\mathbf{z}}$, away from the positive charge,
all of which is above the field point. Two limits check the result. A tube of
no length, $L = 0$, holds no charge, and the result gives zero. A very long
tube, $L \gg a$, gives $\rho_s/2\epsilon_0 = 564.7$ V/m, so a tube 4 cm long
produces 40% of the largest field any length can produce at its end.
:::
::::

::::{frame} Summary
:class: read-only

| Distribution | Field point | Field |
| :-- | :-- | :-- |
| Ring, radius $a$, $\rho_\ell$ | height $h$ on the axis | $\hat{\mathbf{z}}\ \dfrac{\rho_\ell a h}{2\epsilon(a^2 + h^2)^{3/2}}$ |
| Quarter ring, $0 \le \phi' \le \pi/2$ | height $h$ on the axis | $\dfrac{\rho_\ell a}{4\pi\epsilon(a^2 + h^2)^{3/2}}\left(-a\hat{\mathbf{x}} - a\hat{\mathbf{y}} + \tfrac{\pi h}{2}\hat{\mathbf{z}}\right)$ |
| Disk, radius $a$, $\rho_s$ | height $h > 0$ on the axis | $\hat{\mathbf{z}}\ \dfrac{\rho_s}{2\epsilon}\left(1 - \dfrac{h}{\sqrt{a^2 + h^2}}\right)$ |
| Infinite sheet, $\rho_s$ | either side | $\pm\hat{\mathbf{z}}\ \dfrac{\rho_s}{2\epsilon}$, independent of distance |
| Strip, width $w$, long in $y$, $\rho_s$ | height $h > 0$ above its center line | $\hat{\mathbf{z}}\ \dfrac{\rho_s}{\pi\epsilon}\tan^{-1}\dfrac{w}{2h}$ |
| Spherical shell, radius $a$, $\rho_s$ | $r > a$; $r < a$ | $\hat{\mathbf{r}}\ \dfrac{Q}{4\pi\epsilon r^2}$; zero |
| Solid sphere, radius $a$, $\rho_v$ | $r > a$; $r < a$ | $\hat{\mathbf{r}}\ \dfrac{\rho_v a^3}{3\epsilon r^2}$; $\hat{\mathbf{r}}\ \dfrac{\rho_v r}{3\epsilon}$ |
| Method | — | $\hat{\boldsymbol{\rho}}'$ changes with $\phi'$: write it as $\hat{\mathbf{x}}\cos\phi' + \hat{\mathbf{y}}\sin\phi'$ before integrating |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L19_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L19_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 20**: Gauss's law gives the line, the sheet, and the sphere in a line each.
- **Lesson 21**: the same law, written at a point.
:::

Today's integrals took real work, and the most symmetric ones, the infinite
line, the infinite sheet, and the sphere, gave the simplest answers. That is
no accident. Lesson 20 introduces **Gauss's law**, which relates the field
crossing a closed surface to the charge inside it, and for exactly these
shapes it reaches today's results with almost no integration. Direct
integration remains the method for everything less symmetric, such as the
disk and the partial ring.

Before Lesson 20, read sections 5.5 and 5.6 of Ellingson, *Electromagnetics*,
Vol. 1, and review surface integrals and the area elements in each coordinate
system from Lesson 17.
::::
