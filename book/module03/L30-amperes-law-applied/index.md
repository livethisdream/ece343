---
frame_view: true
---

# L30 - Ampere's Law Applied

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Ampere's Law Applied</h1>

<div class="title-rule"></div>

Today we find the field inside a coax, a solenoid, and a toroid, and derive the inductance per meter of a coaxial line.

Module 3: Magnetostatics · Lesson 30

<div class="title-hero"><img src="../../viz/img/L30-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '7'; counter-reset: lo 2">
  <li>I can use Ampere's Law to calculate the magnetic field at an observation point for simple magnetostatic systems.</li>
</ol>

:::{depth}
Lesson 29 derived Ampere's law and used it on a line current and a round wire.
Today we apply the same method to four current distributions that engineers
build on purpose: the **coaxial line**, a **sheet of current**, the
**solenoid**, and the **toroid**. Each has enough symmetry for Ampere's law to
give the field in a few lines. We then integrate the coaxial field to find the
cable's inductance per meter, $L'$. Lesson 6 quoted $L'$ for RG-58 without
derivation, and Lesson 25 derived the capacitance per meter, $C'$; with both
in hand, we finish the derivation of the characteristic impedance
$Z_0 = 51.7\ \Omega$. The lesson closes with the four laws of static fields
side by side.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 29: Ampere's law**

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$$

1. Symmetry gives the direction of $\mathbf{H}$.
2. We choose an Amperian path that matches it.
3. We add up $\mathbf{H}$ around the path.
4. We find the enclosed current and solve for $H$.
:::

Lesson 29 showed that $\mathbf{H}$ added up around any closed path
equals the current through it, with the direction of travel and the positive
direction of current tied together by the right-hand rule. The law gives the
field only when symmetry tells us the direction of $\mathbf{H}$ and lets us
pick an **Amperian path** on which $\mathbf{H}$ is either tangent with a
constant magnitude or perpendicular. For a line current that path was a
circle, and the result was $H = I/(2\pi\rho)$. Every case today follows the
same four steps in the same order: the symmetry, the path, the sum around it,
and the enclosed current. Only the symmetry and the path change. As in
Lesson 29, every figure today draws the field in teal and the Amperian path in
purple, and it marks a current that comes out of the page with a dot and one
that goes into it with a cross.
::::

::::{frame} The Coaxial Line
:class: compare

:::{step} Every circle gives $\class{q1}{2\pi\rho}\ H_\phi = I_\text{encl}$. Inside the inner conductor it encloses part of $I$.
<img src="../../viz/img/L30-coax-inner.svg"
     alt="Cross section of a coaxial line. The inner conductor, radius a, carries current out of the page, and the shield, radius b, carries it into the page. A dashed Amperian circle of radius rho lies inside the inner conductor, with the current it encloses shaded darker and H running counterclockwise along it.">

$$I_\text{encl} = I\ \frac{\rho^2}{a^2} \ \Rightarrow\ \class{q2}{H_\phi} = \frac{I\rho}{2\pi a^2}$$
:::
:::{step} Between the conductors the circle encloses all of $I$, and $\class{q2}{\mathbf{H}}$ falls as $1/\rho$.
<img src="../../viz/img/L30-coax-between.svg"
     alt="The same cross section with the dashed Amperian circle between the conductors. It encloses the whole inner conductor, and H runs counterclockwise along it.">

$$I_\text{encl} = I \ \Rightarrow\ \class{q2}{\mathbf{H}} = \hat{\boldsymbol{\phi}}\ \frac{I}{2\pi\rho}$$
:::
:::{step} Outside the shield the circle encloses both currents, and they cancel.
:class: result
<img src="../../viz/img/L30-coax-outer.svg"
     alt="The same cross section with the dashed Amperian circle outside the shield. It encloses the current out of the page in the inner conductor and the equal current into the page in the shield.">

$$I - I = 0 \ \Rightarrow\ \mathbf{H} = 0$$
:::
:::{takeaway}
The magnetic field stays inside the cable, as the electric field did in Lesson 20.
:::

A coaxial line carries a current $I$ along $+\hat{\mathbf{z}}$ in its inner
conductor, of radius $a$, and the same current back along $-\hat{\mathbf{z}}$
in its shield, of radius $b$. We treat the shield as a thin tube. The line has
the symmetry of the line current in Lesson 29, so $\mathbf{H}$ points along
$\hat{\boldsymbol{\phi}}$ and depends only on $\rho$. With the right thumb
along the current in the inner conductor, which comes out of the page in the
figures, the fingers curl counterclockwise, the way $\mathbf{H}$ runs. The
Amperian path is a circle of radius $\rho$, drawn dashed in purple, and the
sum around it is $2\pi\rho\ H_\phi$ in every region, so
$2\pi\rho\ H_\phi = I_\text{encl}$. Only the current enclosed changes from one
region to the next.

- **Inside the inner conductor**, $\rho < a$: at DC the current is uniform, and
  the circle encloses $I\rho^2/a^2$, exactly as for the round wire of
  Lesson 29. The first figure shades that part of the current.
- **Between the conductors**, $a < \rho < b$: the circle encloses $I$, and the
  field is that of a line current.
- **Outside the shield**, $\rho > b$: the circle encloses $I - I = 0$, and the
  field is zero.

Together the three regions give

$$H_\phi = \begin{cases} \dfrac{I\rho}{2\pi a^2}, & \rho < a \\ \dfrac{I}{2\pi\rho}, & a < \rho < b \\ 0, & \rho > b \end{cases}$$

The magnetic field, like the electric field of Lesson 20, is nonzero only
inside the cable. At high frequency the current crowds into a thin layer at
the outer surface of the inner conductor, the skin effect that Lesson 27
defined, with a skin depth of $6.6\ \mu$m in copper at 100 MHz. The field
inside the inner conductor then disappears, while the field between the
conductors stays the same because the circle still encloses $I$.
::::

::::{frame} Worked Example: The Field in RG-58
:class: math-under

:::{present}
<img src="../../viz/img/L30-rg58.svg"
     alt="H against radius in RG-58 carrying 1 ampere. It rises linearly inside the inner conductor to 393 amperes per meter at radius a, falls as one over rho to 108 amperes per meter at the shield, radius b, and is zero outside."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} RG-58 from Lesson 6 has $a = 0.405$ mm and $b = 1.475$ mm. It carries $1$ A out and back.
:::
:::{step} The field is largest at the surface of the inner conductor.
$$\class{q2}{H(a)} = \frac{1}{2\pi (0.405\times10^{-3})} = \class{q2}{393\ \text{A/m}}$$
:::
:::{step} The field falls as $1/\rho$, so at the shield it is smaller by the ratio $a/b$.
:class: result
$$\class{q2}{H(b)} = 393 \times (0.405/1.475) = \class{q2}{108\ \text{A/m}}$$
:::
:::{takeaway}
Outside the shield the field is zero. A single wire that carries $1$ A gives $20\ \mu\text{T}$ at 1 cm.
:::

:::{admonition} Worked example — the magnetic field inside RG-58
:class: tip
RG-58 from Lesson 6 has $a = 0.405$ mm and $b = 1.475$ mm. With $I = 1$ A in
the inner conductor and back in the shield, the field between the conductors
is

$$H(\rho) = \frac{I}{2\pi\rho}$$

At the surface of the inner conductor,

$$H(a) = \frac{1}{2\pi \times 0.405\times10^{-3}} = 393\ \text{A/m}, \qquad B(a) = \mu_0 H(a) = 4.94\times10^{-4}\ \text{T}$$

Since $H \propto 1/\rho$, the field at the shield is smaller by the ratio of the
radii:

$$H(b) = 393 \times \frac{0.405}{1.475} = 108\ \text{A/m}$$

The figure plots the field between the conductors in teal, with both values
marked, and the DC field inside the inner conductor as a dashed line.
Outside the shield the field is zero, so a coax carrying 1 A does not deflect
a compass held against its jacket, while a single wire carrying 1 A gives
$20\ \mu\text{T}$ at 1 cm, from Lesson 29's example scaled by a tenth.
:::
::::

::::{frame} A Sheet of Current
:::{present}
<img src="../../viz/img/L30-sheet-strips.svg"
     alt="Edge view of a sheet of current coming out of the page. The figure marks two strips of the sheet, at minus y and plus y. Dashed lines R run from each strip to a point P above the sheet. Each strip's field at P is perpendicular to its line R, one leaning up and one down, and their sum H points to the left, along minus y."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The sheet carries $\mathbf{J}_s = \hat{\mathbf{x}}\ J_s$ out of the page. A strip of width $dy$ is a line current.
$$\class{q1}{dI = J_s\ dy}$$
:::
:::{step} With the right thumb along the current, the fingers curl counterclockwise, so each strip's field at $P$ is perpendicular to $\mathbf{R}$.
$$\class{q2}{d\mathbf{H}} \parallel \hat{\mathbf{x}}\times\mathbf{R}$$
:::
:::{step} The strips at $\pm y$ give $z$ parts that cancel, and their sum points along $-\hat{\mathbf{y}}$.
$$\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$$
:::
:::{step} Reflection through the sheet reverses the field below it. Sliding the sheet changes nothing, so $H$ depends on $z$ at most.
:class: result
$$\class{q2}{\mathbf{H}} = \mp\hat{\mathbf{y}}\ H(\vert z\vert) \quad (z \gtrless 0)$$
:::

An infinite sheet in the plane $z = 0$ carries the surface current density of
Lesson 28, $\mathbf{J}_s = \hat{\mathbf{x}}\ J_s$, in amperes per meter of
width. In the figure, $x$ points out of the page, $y$ to the right, and $z$
up. A strip of the sheet of width $dy$ carries a current $J_s\ dy$ along
$\hat{\mathbf{x}}$, so it is a line current, and its field circles it the way
Lesson 28 found: with the right thumb along the current, the fingers curl
counterclockwise in the figure. By the Biot-Savart law the field of a strip
points along $\hat{\mathbf{x}}\times\mathbf{R}$, where $\mathbf{R}$ runs from
the strip to the field point $P$, so it has no $x$ component and is
perpendicular to $\mathbf{R}$.

The figure marks two strips in purple, at $-y$ and $+y$, and draws their
fields at $P$ in teal. The two vectors $\mathbf{R}$ have the same length, and
their sum points straight up, along $\hat{\mathbf{z}}$. The two fields
therefore add to a vector along
$\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$: their $z$ parts
cancel, and their $y$ parts add. Every strip has a partner on the other side
of $P$, so the field of the whole sheet points along $-\hat{\mathbf{y}}$ above
it.

Sliding the sheet in $x$ or $y$ leaves it unchanged, so $\mathbf{H}$ depends
at most on $z$. Reflecting the picture through the sheet shows that
$\mathbf{H}$ has the same magnitude at the same distance on both sides and
opposite directions: below the sheet the fingers of the right hand point
along $+\hat{\mathbf{y}}$.
::::

::::{frame} The Field of a Sheet
:class: math-under

:::{present}
<img src="../../viz/img/L30-sheet.svg"
     alt="Edge view of a sheet of current coming out of the page, with H pointing to the left above the sheet and to the right below it, and a rectangular Amperian path C of width w that crosses the sheet, with arrowheads that run counterclockwise"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The Amperian path $\class{q1}{C}$ is a rectangle of width $w$ through the sheet. We travel counterclockwise, so its normal points along the current.
:::
:::{step} $\class{q2}{\mathbf{H}}$ runs along the top and the bottom in the direction of travel, and it is perpendicular to the sides.
$$\oint_{\class{q1}{C}} \class{q2}{\mathbf{H}}\cdot d\mathbf{l} = Hw + Hw + 0$$
:::
:::{step} The rectangle encloses the current $J_s w$. The width cancels, and so does the height of the rectangle.
:class: result
$$2Hw = J_s w \ \Rightarrow\ \class{q2}{\mathbf{H}} = \mp\hat{\mathbf{y}}\ J_s/2 \quad (z \gtrless 0)$$
:::
:::{takeaway}
The field of an infinite sheet is $J_s/2$ at every distance, as a sheet of charge gave $\rho_s/(2\epsilon)$ in Lesson 20.
:::

The matching path is a rectangle of width $w$ that crosses the sheet, the one
Lesson 29 previewed. We travel it counterclockwise as drawn, so that by the
right-hand rule its normal points out of the page, along the current. The top
runs along $-\hat{\mathbf{y}}$, the same direction as $\mathbf{H}$ above the
sheet, and the bottom runs along $+\hat{\mathbf{y}}$, the same direction as
$\mathbf{H}$ below it, so each contributes $Hw$, where $H$ is the magnitude of
the field at the height of that side. Along the sides, $\mathbf{H}$ is
perpendicular and contributes nothing. The rectangle encloses a width $w$ of
the sheet, or a current $J_s w$:

$$\begin{aligned} \oint_C \mathbf{H}\cdot d\mathbf{l} &= \underbrace{Hw}_\text{top} + \underbrace{Hw}_\text{bottom} + \underbrace{0}_\text{sides} = J_s w \\ \mathbf{H} &= \mp\hat{\mathbf{y}}\ \frac{J_s}{2} \quad (z \gtrless 0) \end{aligned}$$

The width cancels, and so does the height of the rectangle:
the field of an infinite sheet of current is the same at every distance from
it, $J_s/2$, just as the electric field of a sheet of charge in Lesson 20 was
$\rho_s/(2\epsilon)$. It points along $-\hat{\mathbf{y}}$ above the sheet and
$+\hat{\mathbf{y}}$ below it.
::::

::::{frame} The Long Solenoid
:class: figure-first

:::{present}
<img src="../../viz/img/L30-solenoid-symmetry.svg"
     alt="Side section of a long solenoid, with the turns coming out of the page along the top and going into it along the bottom, and H pointing along the axis inside. One rectangular path lies inside the coil and one outside it. Neither encloses a current."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **solenoid** has $n = N/\ell$ turns per meter. A long one looks the same all along $z$, and $\class{q2}{\mathbf{H}}$ runs along its axis.
:::
:::{step} The right-hand rule gives the sense: the fingers curl with the current in the turns, and the thumb points along $\class{q2}{\mathbf{H}}$.
:::
:::{step} A rectangle outside the coil encloses no current, so $H$ is the same on both long sides. It is zero far away.
$$H_\text{outside} = 0$$
:::
:::{step} A rectangle inside the coil encloses no current either, so the field inside is the same at every radius.
:class: result
:::

A **solenoid** is a wire wound in a helix of radius $a$, with $N$ turns over a
length $\ell$, or $n = N/\ell$ turns per meter, carrying a current $I$. For a
coil much longer than its radius, the turns form a cylinder of current, and
away from the ends $\mathbf{H}$ does not depend on $z$. It has no radial part.
To see why, we place a closed cylinder on the axis. Because $\mathbf{H}$ does
not depend on $z$, the flux that enters through one end cap equals the flux
that leaves through the other, and the outward fluxes of the two caps cancel.
Gauss's law for magnetism (Lesson 28) then requires zero flux through the
side, and so $H_\rho = 0$. The helix also carries a net current $I$ along the axis,
one wire's worth, which adds a small $\hat{\boldsymbol{\phi}}$ field that we
neglect next to $nI$. So $\mathbf{H}$ points along the axis. The right-hand
rule sets its sense: curl the fingers with the current in the turns, and the
thumb points along $\mathbf{H}$. In the figure the current comes out of the
page along the top of the coil and goes into it along the bottom, so
$\mathbf{H}$, in teal, points to the right.

Next we show that the field outside is zero. The purple rectangle above the
coil has both long sides outside it and encloses no current. The field is
axial, so its short sides are perpendicular to the field and contribute
nothing. The contributions of the two long sides must then cancel, which
requires the same field along both, wherever they sit. The field far from the
coil is zero, so the field everywhere outside is zero. The rectangle inside
the coil encloses no current either, and the same argument shows that the
field inside is the same at every radius.
::::

::::{frame} The Field Inside Is nI
:class: math-under

:::{present}
<img src="../../viz/img/L30-solenoid.svg"
     alt="Side section of a long solenoid with a rectangular Amperian path C of width w, traversed counterclockwise. Its lower long side lies inside the coil, where H points along the axis, and its upper long side lies outside, where H is zero. It encloses five turns that come out of the page."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The path $\class{q1}{C}$ has one long side of length $w$ inside the coil, where it runs along $\class{q2}{\mathbf{H}}$, and one outside.
:::
:::{step} Only the inside side contributes. The field outside is zero, and the short sides are perpendicular to the field.
$$\oint_{\class{q1}{C}} \class{q2}{\mathbf{H}}\cdot d\mathbf{l} = H_z w$$
:::
:::{step} The rectangle encloses $nw$ turns. Each carries $I$ out of the page, along the path's normal, and $w$ cancels.
:class: result
$$H_z w = nwI \ \Rightarrow\ \class{q2}{\mathbf{H}} = \hat{\mathbf{z}}\ nI$$
:::
:::{takeaway}
The field inside a long solenoid is uniform. It depends on the turns per meter and the current, and not on the radius.
:::

Now we take a rectangle with one long side of length $w$ inside the coil
and one outside, the path Lesson 29 previewed. We travel it counterclockwise,
so the inside side runs along $\mathbf{H}$ and the normal of the path points
out of the page, the direction of the current in the turns it encloses:

$$\begin{aligned} \oint_C \mathbf{H}\cdot d\mathbf{l} &= H_z w + 0 + 0 + 0 = nwI \\ \mathbf{H} &= \hat{\mathbf{z}}\ nI = \hat{\mathbf{z}}\ \frac{NI}{\ell} \end{aligned}$$

The inside side contributes $H_z w$, the
outside side contributes nothing because the field there is zero, and the
short sides are perpendicular to the field inside and lie in zero field
outside. The rectangle encloses $nw$ turns, each carrying $I$. The length
$w$ cancels, and the field inside is $nI$.
::::

::::{frame} Adding Up Loops
:::{present}
<img src="../../viz/img/L30-finite-solenoid.svg"
     alt="Side section of a solenoid from minus l over 2 to l over 2, with a shaded slice of thickness dz prime at z prime holding n dz prime turns, a field point z on the axis, the distance u equals z minus z prime between them, and the slice's field dH at the field point, along the axis"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A real coil has ends. Lesson 28 gives the field of one loop on its axis, a distance $u$ from its plane.
$$H_z = \frac{I a^2}{2\left(a^2 + u^2\right)^{3/2}}$$
:::
:::{step} The slice at $\class{q1}{z'}$ holds $n\ dz'$ turns, and it is $u = z - z'$ from the field point.
$$d\class{q2}{H_z} = \frac{nI a^2\ \class{q1}{dz'}}{2\left[a^2 + (z - z')^2\right]^{3/2}}$$
:::
:::{step} Every slice's field points along $\hat{\mathbf{z}}$, so the fields add as scalars over the length of the coil.
:class: result
$$H_z(z) = \int_{-\ell/2}^{\ell/2} \frac{nI a^2\ dz'}{2\left[a^2 + (z - z')^2\right]^{3/2}}$$
:::

Ampere's law gave the field of an infinitely long solenoid. A real coil has
ends, and to see how long it must be for $nI$ to hold, we add up loops.
Lesson 28 found the field on the axis of a single loop of radius $a$ carrying
$I$, at a distance $u$ from its plane: $H = Ia^2/[2(a^2 + u^2)^{3/2}]$, along
the axis in the direction the right-hand rule gives. A slice
of the solenoid of thickness $dz'$ at position $z'$, shaded purple in the
figure, holds $n\ dz'$ turns, and
its distance from the field point is $u = z - z'$. Its field at the field
point, in teal, is the loop field times $n\ dz'$. Every slice's field points
along $\hat{\mathbf{z}}$, so summing over the slices is an ordinary integral
from one end of the coil to the other.
::::

::::{frame} The Field on the Axis
:class: chain

:::{step} We substitute $u = z - z'$, so $dz' = -du$. The minus sign swaps the limits.
$$H_z(z) = \frac{nI}{2}\int_{z-\ell/2}^{z+\ell/2} \frac{a^2\ du}{\left(a^2 + u^2\right)^{3/2}}$$
:::
:::{step} The integral is a standard form from a table.
$$\int \frac{a^2\ du}{\left(a^2 + u^2\right)^{3/2}} = \frac{u}{\sqrt{a^2 + u^2}}$$
:::
:::{step} We evaluate it at the upper limit and subtract its value at the lower limit.
$$H_z(z) = \frac{nI}{2}\left[\frac{u}{\sqrt{a^2 + u^2}}\right]_{z-\ell/2}^{z+\ell/2}$$
:::
:::{step} At the center, $z = 0$, the field approaches Ampere's $nI$ as $\ell/a$ grows. At each end it approaches $nI/2$.
:class: result
$$H_z(0) = nI\ \frac{\ell}{\sqrt{\ell^2 + 4a^2}}$$
:::

We substitute
$u = z - z'$, so that $dz' = -du$. The limits $z' = -\ell/2$ and
$z' = \ell/2$ become $u = z + \ell/2$ and $u = z - \ell/2$, and the minus
sign reverses their order, so the integral runs from $u = z - \ell/2$ up to
$u = z + \ell/2$. It is a standard form,

$$\int \frac{a^2\ du}{(a^2 + u^2)^{3/2}} = \frac{u}{\sqrt{a^2 + u^2}}$$

which differentiating the right side confirms. Its value at the upper limit,
$u = z + \ell/2$, minus its value at the lower limit, $u = z - \ell/2$, gives

$$H_z(z) = \frac{nI}{2}\left[\frac{z + \ell/2}{\sqrt{(z + \ell/2)^2 + a^2}} - \frac{z - \ell/2}{\sqrt{(z - \ell/2)^2 + a^2}}\right]$$

At the center, $z = 0$, the two terms are equal and opposite, and the result is
$nI\ \ell/\sqrt{\ell^2 + 4a^2}$, which goes to $nI$ as $\ell/a$ grows. At
either end, $z = \pm\ell/2$, one term vanishes, and the result is
$(nI/2)\ \ell/\sqrt{\ell^2 + a^2}$, which goes to $nI/2$. Two long coils placed end to
end form one long coil with the field $nI$ at the joint, and by symmetry each
of the two supplies half of it.
::::

::::{frame} Explore: How Long Is Long?
:class: viz-frame

:::{present}
<iframe src="../../viz/solenoid.html"
        width="100%" height="456"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A solenoid seen from the side and the magnetic field on its axis against position, as the length of the coil changes"
        data-autosize>
</iframe>
:::

The widget plots the finite-solenoid formula along the axis, in teal, in units of the
long-solenoid value $nI$, with the coil drawn above the plot on the same
horizontal scale. The dashed purple line marks $nI$. Start at $\ell/a = 4$: the
center, marked by the filled dot, reaches 0.894 of $nI$, and the end, marked by the open dot, reaches
0.485. Lengthen the coil, and the plateau widens and rises toward $nI$; at
$\ell/a = 10$ the center is 0.981, 2% below $nI$. Once $\ell/a$ is above about
4, the end stays near one half; at $\ell/a = 1$ it is 0.354. Shorten the coil to $\ell/a = 1$, and the center falls to
0.447: a short, wide coil is closer to a single loop than to a solenoid, and
Ampere's law no longer gives its field.
::::

::::{frame} Worked Example: A Laboratory Solenoid
:class: math-under

:::{present}
<img src="../../viz/img/L30-lab-solenoid.svg"
     alt="The flux density on the axis of a 10 centimeter coil against position. It is 12.3 millitesla at the center, just below the long-solenoid value of 12.6 millitesla, falls to 6.25 millitesla at each end of the coil, and drops toward zero outside."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A coil of $N = 500$ turns over $\ell = 10$ cm, with radius $a = 1$ cm, carries $I = 2$ A.
:::
:::{step} The long-solenoid field comes from the turns per meter, $n = 5000\ \text{m}^{-1}$.
$$\mu_0 nI = (4\pi\times10^{-7})(5000)(2) = 12.6\ \text{mT}$$
:::
:::{step} With $\ell^2 + 4a^2 = 0.0104\ \text{m}^2$, the finite length lowers the field at the center by 2%.
:class: result
$$\class{q2}{B(0)} = 12.6 \times \frac{0.10}{\sqrt{0.0104}} = \class{q2}{12.3\ \text{mT}}$$
:::
:::{takeaway}
At each end the field is $6.25$ mT. Both values are more than a hundred times the Earth's field of about $50\ \mu\text{T}$.
:::

:::{admonition} Worked example — a laboratory solenoid
:class: tip
A coil of $N = 500$ turns is wound over $\ell = 10$ cm on a form of radius
$a = 1$ cm and carries $I = 2$ A. The turns per meter are
$n = 500/0.10 = 5000\ \text{m}^{-1}$, so the long-solenoid field is

$$H = nI = 5000 \times 2 = 10{,}000\ \text{A/m}, \qquad B = \mu_0 H = 4\pi\times10^{-7} \times 10^4 = 12.6\ \text{mT}$$

The coil is ten radii long, so the center field is smaller by the factor from
the finite-solenoid formula:

$$B(0) = 12.6 \times \frac{0.10}{\sqrt{0.10^2 + 4 \times 0.01^2}} = 12.6 \times 0.981 = 12.3\ \text{mT}$$

At either end, the field is $6.25$ mT, about half of $\mu_0 nI$. The figure
plots the field along the axis, with the center value in teal. Both
numbers are hundreds of times the Earth's field of about $50\ \mu\text{T}$,
which is why a small coil can align a compass, or a phone's magnetometer, at
several centimeters.
:::
::::

::::{frame} The Toroid
:class: big-figure

:::{present}
<img src="../../viz/img/L30-toroid.svg"
     alt="Top view of a toroid, with the turns coming out of the page along the inner edge of the core and going into it along the outer edge. A circular Amperian path C of radius rho lies inside the core, with H running counterclockwise along it. A dotted circle in the hole and a dotted circle outside the toroid each enclose no net current."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **toroid** is a solenoid bent into a ring of $N$ turns. Rotating it changes nothing, so $\class{q2}{\mathbf{H}}$ runs along $\hat{\boldsymbol{\phi}}$.
:::
:::{step} The path $\class{q1}{C}$ is a circle of radius $\rho$ in the core.
$$\oint_{\class{q1}{C}} \class{q2}{\mathbf{H}}\cdot d\mathbf{l} = 2\pi\rho\ H_\phi$$
:::
:::{step} Each turn crosses the disk inside $C$ once, along its right-hand normal, so the circle encloses $NI$.
$$\class{q2}{\mathbf{H}} = \hat{\boldsymbol{\phi}}\ \frac{NI}{2\pi\rho}$$
:::
:::{step} A circle in the hole encloses no turns, and one outside encloses each turn twice, in opposite directions, so $\mathbf{H} = 0$ there.
:class: result
:::
:::{takeaway}
The field stays inside the core, so a toroidal inductor neither leaks flux into nearby circuits nor picks it up from them.
:::

A **toroid** is a solenoid bent into a ring: $N$ turns wound around a
donut-shaped core. Rotating the toroid about its axis leaves it unchanged,
so $\mathbf{H}$ depends only on $\rho$ and, by the same argument as for the
line current, points along $\hat{\boldsymbol{\phi}}$. The Amperian path is a
circle of radius $\rho$ inside the core, drawn in purple and traveled
counterclockwise, so that by the right-hand rule its normal points out of the
page. Each turn crosses the flat disk inside
that circle once, along the inner edge of the core, where the current comes
out of the page, so the circle encloses a
current $NI$ and $\mathbf{H}$, in teal, runs counterclockwise. The two dotted circles in the figure enclose no net current: the
one in the hole encloses no turns, and the one outside the whole toroid
encloses each turn twice, once going up and once coming down. The field exists only inside the
core.

The field inside falls off as $1/\rho$ across the core. For $N = 200$ turns
carrying $0.5$ A, at $\rho = 2$ cm, it is $200 \times 0.5/(2\pi \times 0.02) = 796$
A/m, or $1.00$ mT in air. Because a toroid keeps its field inside the core,
transformers and inductors on toroidal cores neither leak flux into nearby
circuits nor pick it up from them.
::::

::::{frame} Inductance Per Meter of a Coax
:::{present}
<img src="../../viz/img/L30-coax-flux.svg"
     alt="A long section of a coaxial line cut along its axis, with current I to the right in the inner conductor and back to the left in the shield. A rectangle S of length l spans the gap between the conductors above the axis, and B comes out of the page through it, with more flux symbols near the inner conductor."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} **Inductance** is the flux through a circuit per unit of current, $L = \Phi/I$, in henries.
:::
:::{step} The circuit's flux crosses the strip $\class{q1}{S}$. With the right thumb along $I$, the fingers give $\class{q2}{\mathbf{B}}$ out of the page, normal to it.
$$\class{q2}{\mathbf{B}} = \mu\mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{\mu I}{2\pi\rho}$$
:::
:::{step} The area element is $d\rho\ dz$. The $z$ integral gives $\ell$, and the $\rho$ integral gives a logarithm.
$$\Phi = \int_0^{\ell}\!\!\int_a^b \frac{\mu I}{2\pi\rho}\ d\rho\ dz = \frac{\mu I \ell}{2\pi}\ln\frac{b}{a}$$
:::
:::{step} Dividing by $I$ and by $\ell$ gives the $L'$ that Lesson 6 quoted.
:class: result
$$L' = \frac{\Phi}{I\ell} = \frac{\mu}{2\pi}\ln\frac{b}{a}$$
:::

The **inductance** of a circuit is the magnetic flux through the circuit per
unit of current, $L = \Phi/I$, in henries. Lesson 33's Faraday's law turns a
changing flux into the voltage $d\Phi/dt = L\ dI/dt$ around the circuit, the
same form as the $L'\ \partial i/\partial t$ term in Lesson 3's telegrapher's
equations, which is why the flux per amp is the line's inductance. For a coax, the circuit is the
current path out along the inner conductor and back along the shield, and the
flux that links it crosses the flat strip $S$ between the two conductors, outlined in purple
in the figure for a length $\ell$. Between the conductors
$\mathbf{B} = \mu\mathbf{H}$ points along $\hat{\boldsymbol{\phi}}$: with the
right thumb along the current in the inner conductor, the fingers come out of
the page above the axis, normal to the strip. The figure draws
$\mathbf{B}$ as teal dots, denser where $B = \mu I/(2\pi\rho)$ is larger, near
the inner conductor. The area element of the strip is
$d\rho\ dz$, so the flux is a double integral:

$$\begin{aligned} \Phi &= \int_S \mathbf{B}\cdot d\mathbf{s} = \int_0^{\ell}\!\!\int_a^b \frac{\mu I}{2\pi\rho}\ d\rho\ dz = \frac{\mu I \ell}{2\pi}\ln\frac{b}{a} \\ L' &= \frac{\Phi}{I\ell} = \frac{\mu}{2\pi}\ln\frac{b}{a} \end{aligned}$$

The $z$ integral gives $\ell$
and the $\rho$ integral gives $\ln(b/a)$. Dividing by $I$ and by $\ell$ gives
the inductance per meter. This is the $L'$ that Lesson 6 quoted.

We left out the flux inside the inner conductor, which adds an **internal
inductance** at DC. There $H = I\rho/(2\pi a^2)$, from the coax frame. The
flux through a strip of width $d\rho$ at radius $\rho$ circles only the
current inside that radius, which is the fraction $\rho^2/a^2$ of $I$. The
rest of the current flows outside that ring of flux, and the flux does not
link it. The inductance is the flux linked per unit of current, so we multiply
each strip's flux by the fraction of the current it links:

$$L'_\text{int} = \frac{1}{I}\int_0^a \frac{\mu I\rho}{2\pi a^2}\ \frac{\rho^2}{a^2}\ d\rho = \frac{\mu}{2\pi a^4}\ \frac{a^4}{4} = \frac{\mu}{8\pi} = 50\ \text{nH/m}$$

That is 19% of the 259 nH/m below, and it does not depend on the radius. At
the frequencies where we use a coax as a transmission line, the skin effect of
Lesson 27 confines the current to the conductor surfaces, the field inside the
inner conductor vanishes, and $L'$ above is the whole inductance.
::::

::::{frame} RG-58 Line Constants
:class: chain

:::{step} RG-58 has $a = 0.405$ mm, $b = 1.475$ mm, and $\mu = \mu_0$. The result matches Lesson 6.
$$L' = \frac{4\pi\times10^{-7}}{2\pi}\ln\frac{1.475}{0.405} = 259\ \text{nH/m}$$
:::
:::{step} Lesson 25 derived the capacitance per meter from Gauss's law, with $\epsilon_r = 2.25$.
$$C' = \frac{2\pi\epsilon}{\ln(b/a)} = 96.8\ \text{pF/m}$$
:::
:::{step} The telegrapher's equations of Lessons 3 through 5 combine the two into the characteristic impedance.
$$Z_0 = \sqrt{\frac{L'}{C'}} = \sqrt{\frac{259\times10^{-9}}{96.8\times10^{-12}}} = 51.7\ \Omega$$
:::
:::{step} The geometry cancels from the product $L'C' = \mu\epsilon$, so the phase velocity depends on the dielectric alone.
:class: result
$$v_p = \frac{1}{\sqrt{L'C'}} = \frac{c}{\sqrt{\epsilon_r}} = 2.00\times10^{8}\ \text{m/s}$$
:::
:::{takeaway}
$L'$ and $C'$ now follow from the cable's dimensions and its dielectric alone. Lesson 27 found $G'$ the same way.
:::

RG-58 has $a = 0.405$ mm, $b = 1.475$ mm, and a polyethylene dielectric with
$\mu_r = 1$ and $\epsilon_r = 2.25$. The ratio of the radii is 3.642, and its
logarithm is 1.293, the same number Lesson 25 used. That gives

$$L' = \frac{4\pi\times10^{-7}}{2\pi}\ln\frac{1.475}{0.405} = 2\times10^{-7} \times 1.293 = 259\ \text{nH/m}$$

matching Lesson 6. Lesson 25 derived the capacitance per
meter, $C' = 2\pi\epsilon/\ln(b/a) = 96.8$ pF/m, from Gauss's law, and
Lesson 27 derived the conductance per meter, $G' = 2\pi\sigma/\ln(b/a)$, from
the leakage current through the dielectric. The
telegrapher's equations of Lessons 3 through 5 combine $L'$ and $C'$ into the
characteristic impedance and the phase velocity, and both values now follow
from the cable's dimensions and materials alone.

The product of the two formulas is

$$L'C' = \frac{\mu}{2\pi}\ln\frac{b}{a} \cdot \frac{2\pi\epsilon}{\ln(b/a)} = \mu\epsilon$$

so the geometry cancels from the phase velocity, $v_p = 1/\sqrt{\mu\epsilon} = c/\sqrt{\epsilon_r}$,
which depends only on the dielectric. The ratio keeps the geometry:

$$Z_0 = \sqrt{\frac{L'}{C'}} = \sqrt{\frac{\mu\ln(b/a)/(2\pi)}{2\pi\epsilon/\ln(b/a)}} = \frac{1}{2\pi}\sqrt{\frac{\mu}{\epsilon}}\ \ln\frac{b}{a} = \frac{\eta}{2\pi}\ln\frac{b}{a}$$

Here $\eta = \sqrt{\mu/\epsilon}$ is the wave impedance of the dielectric that
Lesson 6 quoted, $377/\sqrt{2.25} = 251\ \Omega$ for polyethylene, and
$251 \times 1.293/(2\pi) = 51.7\ \Omega$ again. A cable's impedance is set by
the ratio of its radii and its dielectric.
::::

::::{frame} Example Problem: A Parallel-Plate Line
:::{present}
Two plates of width $w = 20$ mm, $d = 1$ mm apart in air, carry $I = 1$ A in opposite directions, uniform across the width. Treat each as an infinite sheet. Find $\mathbf{H}$ between and outside the plates, and $L'$.

<img src="../../viz/img/L30-plates-problem.svg"
     alt="Cross section of two parallel plates of width w, a distance d apart. The top plate carries its current out of the page and the bottom plate carries the same current into the page."
     style="max-width: 640px; width: 100%; display: block; margin: 0 auto;">
:::

:::{admonition} Example problem — solution
:class: tip
We use the coordinates of this lesson's current sheet, as in the figure: $x$
out of the page, $y$ to the right, and $z$ up. The top plate lies in
the plane $z = d$ and carries its current along $+\hat{\mathbf{x}}$, and the
bottom plate lies in $z = 0$ and carries the same current along
$-\hat{\mathbf{x}}$. Spread uniformly over the width, each current is a surface
current density

$$J_s = \frac{I}{w} = \frac{1}{0.020} = 50\ \text{A/m}$$

The width $w$ is 20 times the spacing $d$, so at points between the plates and
close to them we can treat each plate as an infinite sheet, and the field is
the sum of two sheet fields. A sheet carrying $+\hat{\mathbf{x}}\ J_s$ gives
$-\hat{\mathbf{y}}\ J_s/2$ above itself and $+\hat{\mathbf{y}}\ J_s/2$ below.
The bottom plate carries the opposite current, so its two fields have the
opposite signs.

| Region | Top plate | Bottom plate | Sum |
| :-- | :-- | :-- | :-- |
| Above both, $z > d$ | $-\hat{\mathbf{y}}\ J_s/2$ | $+\hat{\mathbf{y}}\ J_s/2$ | $0$ |
| Between, $0 < z < d$ | $+\hat{\mathbf{y}}\ J_s/2$ | $+\hat{\mathbf{y}}\ J_s/2$ | $+\hat{\mathbf{y}}\ J_s$ |
| Below both, $z < 0$ | $+\hat{\mathbf{y}}\ J_s/2$ | $-\hat{\mathbf{y}}\ J_s/2$ | $0$ |

Between the plates the two fields add, and outside they cancel:

$$\begin{aligned} \mathbf{H} &= \hat{\mathbf{y}}\ J_s = \hat{\mathbf{y}}\ 50\ \text{A/m} \\ B &= \mu_0 H = 4\pi\times10^{-7} \times 50 = 62.8\ \mu\text{T} \end{aligned}$$

For the inductance we follow the coax frame. The circuit is the current path
out along one plate and back along the other, and the flux that links it
crosses the strip between the plates. The strip has length $\ell$ along $x$
and height $d$ along $z$, and its normal $\hat{\mathbf{y}}$ points along
$\mathbf{B}$. The field is uniform over the strip, so

$$\begin{aligned} \Phi &= \int_0^{\ell}\!\!\int_0^{d} \mu_0 J_s\ dz\ dx = \mu_0\ \frac{I}{w}\ d\ \ell \\ L' &= \frac{\Phi}{I\ell} = \frac{\mu_0 d}{w} = 4\pi\times10^{-7} \times \frac{1}{20} = 62.8\ \text{nH/m} \end{aligned}$$

As for the coax, the field stays between the conductors, and $L'$ depends
only on the geometry and $\mu$. The result neglects the field that bulges out
at the edges of the plates, so it holds only when $w$ is much larger than $d$.
:::
::::

::::{frame} The Laws of Static Fields
:::{present}
| Law | Integral form | Point form | Lesson |
| :-- | :-- | :-- | :-: |
| Gauss's law | $\oint_S \mathbf{D}\cdot d\mathbf{s} = Q_\text{encl}$ | $\nabla\cdot\mathbf{D} = \rho_v$ | 20–21 |
| Gauss's law for magnetism | $\oint_S \mathbf{B}\cdot d\mathbf{s} = 0$ | $\nabla\cdot\mathbf{B} = 0$ | 28 |
| Faraday's law, static | $\oint_C \mathbf{E}\cdot d\mathbf{l} = 0$ | $\nabla\times\mathbf{E} = 0$ | 22 |
| Ampere's law | $\oint_C \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$ | $\nabla\times\mathbf{H} = \mathbf{J}$ | 29 |
:::

With Ampere's law in place, we have all four of Maxwell's equations for fields
that do not change with time. Two describe the electric field and two the
magnetic field, and each comes in an integral form, used with symmetry to find
a field, and a point form, used to find the sources from a known field. In
statics the two halves never mix: charges make the electric field, currents
make the magnetic field, and neither field appears in the other's equations.
Module 4 lets the fields change with time. Faraday's law gains a term in
$\partial\mathbf{B}/\partial t$, Ampere's law gains one in
$\partial\mathbf{D}/\partial t$, and the two fields, each sustaining the other,
propagate together as an electromagnetic wave.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Coaxial line | $\mathbf{H}$ between the conductors only | $\frac{I}{2\pi\rho}$ for $a < \rho < b$; zero outside |
| Current sheet | Surface current density $J_s$ in A/m (Lesson 28) | $H = J_s/2$, at every distance |
| Long solenoid | $n = N/\ell$ turns per meter | $H = nI$ inside; zero outside |
| Finite solenoid | Center of a coil of length $\ell$ | $nI\ \ell/\sqrt{\ell^2 + 4a^2}$; ends near $nI/2$ once $\ell/a > 4$ |
| Toroid | Field confined to the core | $H = \frac{NI}{2\pi\rho}$ |
| Inductance | Flux per unit current | $L = \Phi/I$ |
| Coax $L'$ | Flux between the conductors | $\frac{\mu}{2\pi}\ln\frac{b}{a}$; RG-58: $259$ nH/m |
| Internal $L'$ | Flux inside the inner conductor, DC only | $\mu/(8\pi) = 50$ nH/m |
| RG-58 $Z_0$ | $\sqrt{L'/C'} = (\eta/2\pi)\ln(b/a)$ | $51.7\ \Omega$, $v_p = 2.00\times10^8$ m/s |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L30_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L30_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 31**: magnetic materials, and the field on both sides of a boundary.
- **Lesson 32**: the Magnetostatics Lab.
:::

Today Ampere's law gave the fields of the coax, the current sheet, the
solenoid, and the toroid, and the coaxial field gave the inductance per meter
that finishes the derivation of $Z_0$ begun in Lesson 6. Every case so far has
had one material throughout. Lesson 31 introduces magnetic materials, with
$\mu_r$ much larger than 1, and derives the conditions that $\mathbf{H}$ and
$\mathbf{B}$ satisfy where two materials meet, the magnetic counterpart of
Lesson 24. Lesson 32 is the Magnetostatics Lab.

Before Lesson 31, read sections 7.10 through 7.14 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
