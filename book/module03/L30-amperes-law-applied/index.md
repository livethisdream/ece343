---
frame_view: true
---

# L30 - Ampere's Law Applied

::::{frame}
:class: title-frame

<div class="course-mark">ECE 343 · Spring 2027</div>

<h1 class="frame-title">Ampere's Law Applied</h1>

<div class="title-rule"></div>

Today we find the field inside a coax, a solenoid, and a toroid, and derive the inductance per meter of a coaxial line.

Lesson 30 · Module 3: Magnetostatics · Maj Ellis · Dr. Neil Rogers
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

1. Symmetry fixes the direction of $\mathbf{H}$.
2. Choose a path where $\mathbf{H}$ is tangent and constant, or perpendicular.
3. Evaluate both sides and solve for $H$.
:::

Lesson 29 showed that the circulation of $\mathbf{H}$ around any closed path
equals the current through it, with the direction of travel and the positive
direction of current tied together by the right-hand rule. The law gives the
field only when symmetry tells us the direction of $\mathbf{H}$ and lets us
pick an **Amperian path** on which $\mathbf{H}$ is either tangent with a
constant magnitude or perpendicular. For a line current that path was a
circle, and the result was $H = I/(2\pi\rho)$. Every case today follows the
same three steps; only the symmetry and the path change.
::::

::::{frame} The Coaxial Line
:::{present}
<img src="../../viz/img/L30-coax.svg"
     alt="Cross section of a coaxial line with current out of the page in the inner conductor and into the page in the shield, dashed Amperian circles inside the inner conductor, between the conductors, and outside the shield, and a plot of H against radius: rising linearly inside a, falling as one over rho between a and b, and zero beyond b"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
$$H_\phi = \begin{cases} \dfrac{I\rho}{2\pi a^2}, & \rho < a \\ \dfrac{I}{2\pi\rho}, & a < \rho < b \\ 0, & \rho > b \end{cases}$$
:::

A coaxial line carries a current $I$ along $+\hat{\mathbf{z}}$ in its inner
conductor, of radius $a$, and the same current back along $-\hat{\mathbf{z}}$
in its shield, of radius $b$. We treat the shield as a thin tube. The line has
the symmetry of the line current in Lesson 29, so $\mathbf{H}$ points along
$\hat{\boldsymbol{\phi}}$ and depends only on $\rho$, and the Amperian path is a
circle of radius $\rho$: $2\pi\rho\ H_\phi = I_\text{encl}$. Only the current
enclosed changes from one region to the next.

- **Inside the inner conductor**, $\rho < a$: at DC the current is uniform, and
  the circle encloses $I\rho^2/a^2$, exactly as for the round wire of
  Lesson 29.
- **Between the conductors**, $a < \rho < b$: the circle encloses $I$, and the
  field is that of a line current.
- **Outside the shield**, $\rho > b$: the circle encloses $I - I = 0$, and the
  field is zero.

The magnetic field, like the electric field of Lesson 20, is nonzero only
inside the cable. At high frequency the current crowds into a thin layer at
the outer surface of the inner conductor, the skin effect that Lesson 27
defined, with a skin depth of $6.6\ \mu$m in copper at 100 MHz. The field
inside the inner conductor then disappears, while the field between the
conductors stays the same because the circle still encloses $I$.
::::

::::{frame} Worked Example: The Field in RG-58
:::{present}
$I = 1$ A, $a = 0.405$ mm, $b = 1.475$ mm:

$$\begin{aligned} H(a) &= \frac{1}{2\pi \times 0.405\times10^{-3}} = 393\ \text{A/m} \\ H(b) &= H(a)\ \frac{a}{b} = 108\ \text{A/m} \end{aligned}$$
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

Outside the shield the field is zero, so a coax carrying 1 A does not deflect
a compass held against its jacket, while a single wire carrying 1 A gives
$20\ \mu\text{T}$ at 1 cm, from Lesson 29's example scaled by a tenth.
:::
::::

::::{frame} An Infinite Sheet of Current
:::{present}
<img src="../../viz/img/L30-sheet.svg"
     alt="Edge view of a sheet of current coming out of the page, with H pointing one way above the sheet and the opposite way below it, and a rectangular Amperian path of width w crossing the sheet"
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
$$\begin{aligned} \oint_C \mathbf{H}\cdot d\mathbf{l} &= \underbrace{\vert\mathbf{H}\vert\ w}_\text{top} + \underbrace{\vert\mathbf{H}\vert\ w}_\text{bottom} + \underbrace{0}_\text{sides} = J_s w \\ \mathbf{H} &= \mp\hat{\mathbf{y}}\ \frac{J_s}{2} \quad (z \gtrless 0) \end{aligned}$$
:::

An infinite sheet in the plane $z = 0$ carries the surface current density of
Lesson 28, $\mathbf{J}_s = \hat{\mathbf{x}}\ J_s$, in amperes per meter of
width. In the figure, $x$ points out of the page, $y$ to the right, and $z$
up. Each strip of the sheet is a line current along $\hat{\mathbf{x}}$, so by
the Biot-Savart law $\mathbf{H}$ has no $x$ component, and the strip at the
origin gives $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$
at a point above it. Two strips at $\pm y$ give $z$ components
that cancel, so $\mathbf{H}$ has no $z$ component either. Sliding the sheet in
$x$ or $y$ leaves it unchanged, so $\mathbf{H}$ depends at most on $z$, and
reflecting the picture through the sheet shows that $\mathbf{H}$ has the same
magnitude on both sides and opposite directions.

The matching path is a rectangle of width $w$ that crosses the sheet,
traversed counterclockwise as drawn, so that by the right-hand rule its normal
points out of the page, along the current. The top runs along
$-\hat{\mathbf{y}}$, the same direction as $\mathbf{H}$ above the sheet, and
the bottom runs along $+\hat{\mathbf{y}}$, the same direction as $\mathbf{H}$
below it, so each contributes $\vert\mathbf{H}\vert\ w$; along the sides,
$\mathbf{H}$ is perpendicular and contributes nothing. The rectangle encloses a width $w$ of the sheet, or a
current $J_s w$. The width cancels, and so does the height of the rectangle:
the field of an infinite sheet of current is the same at every distance from
it, $J_s/2$, just as the electric field of a sheet of charge in Lesson 20 was
$\rho_s/(2\epsilon)$, pointing along $-\hat{\mathbf{y}}$ above the sheet and
$+\hat{\mathbf{y}}$ below it.
::::

::::{frame} The Long Solenoid
:::{present}
<img src="../../viz/img/L30-solenoid.svg"
     alt="Side section of a long solenoid with turns coming out of the page along the top and going in along the bottom, H pointing along the axis inside, and a rectangular Amperian path with one long side inside the coil and one outside"
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
$$\begin{aligned} \oint_C \mathbf{H}\cdot d\mathbf{l} &= H_z w + 0 + 0 + 0 = nwI \\ \mathbf{H} &= \hat{\mathbf{z}}\ nI = \hat{\mathbf{z}}\ \frac{NI}{\ell} \end{aligned}$$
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
neglect next to $nI$. So $\mathbf{H}$ points along the axis. Next we show that
the field outside is zero. The lower faint rectangle in the figure has both
long sides outside the coil and encloses no current. The field is axial, so
its short sides are perpendicular to the field and contribute nothing. The
contributions of the two long sides must then cancel, which requires the same
field along both, wherever they sit. The field far from the coil is zero, so
the field everywhere outside is zero. The faint rectangle inside the coil
encloses no current either, and the same argument shows that the field inside
is the same at every radius.

Now we take a rectangle with one long side of length $w$ inside the coil
and one outside, as in the figure. The inside side contributes $H_z w$, the
outside side contributes nothing because the field there is zero, and the
short sides are perpendicular to the field inside and lie in zero field
outside. The rectangle encloses $nw$ turns, each carrying $I$. The length
$w$ cancels, and the field inside is $nI$. The right-hand rule sets its
direction: curl the fingers with the current in the turns, and the thumb
points along $\mathbf{H}$.
::::

::::{frame} A Solenoid of Finite Length
:::{present}
<img src="../../viz/img/L30-finite-solenoid.svg"
     alt="Side section of a solenoid from minus l over 2 to l over 2, with a shaded slice of thickness dz prime at z prime holding n dz prime turns, a field point z on the axis, and the distance u equals z minus z prime between them"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

$$\begin{aligned} H_z(z) &= \int_{-\ell/2}^{\ell/2} \frac{nI a^2\ dz'}{2\left[a^2 + (z - z')^2\right]^{3/2}} \\ &= \frac{nI}{2}\left[\frac{z + \ell/2}{\sqrt{(z + \ell/2)^2 + a^2}} - \frac{z - \ell/2}{\sqrt{(z - \ell/2)^2 + a^2}}\right] \end{aligned}$$
:::

Ampere's law gave the field of an infinitely long solenoid. A real coil has
ends, and to see how long it must be for $nI$ to hold, we add up loops.
Lesson 28 found the field on the axis of a single loop of radius $a$ carrying
$I$, at a distance $u$ from its plane: $H = Ia^2/[2(a^2 + u^2)^{3/2}]$. A slice
of the solenoid of thickness $dz'$ at position $z'$ holds $n\ dz'$ turns, and
its distance from the field point is $u = z - z'$, as in the figure. Summing
the loop field over every slice gives the first line. We substitute
$u = z - z'$, so that $dz' = -du$. The limits $z' = -\ell/2$ and
$z' = \ell/2$ become $u = z + \ell/2$ and $u = z - \ell/2$, and the minus
sign reverses their order, so the integral runs from $u = z - \ell/2$ up to
$u = z + \ell/2$. It is a standard form,

$$\int \frac{a^2\ du}{(a^2 + u^2)^{3/2}} = \frac{u}{\sqrt{a^2 + u^2}}$$

which differentiating the right side confirms. Its value at the upper limit,
$u = z + \ell/2$, minus its value at the lower limit, $u = z - \ell/2$, gives
the second line. At the center, $z = 0$, the result is
$nI\ \ell/\sqrt{\ell^2 + 4a^2}$, which goes to $nI$ as $\ell/a$ grows. At
either end, $z = \pm\ell/2$, it goes to $nI/2$. Two long coils placed end to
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

The widget plots the finite-solenoid formula along the axis, in units of the
long-solenoid value $nI$, with the coil drawn above the plot on the same
horizontal scale. The dashed line marks $nI$. Start at $\ell/a = 4$: the
center reaches 0.894 of $nI$, and the end, marked by the second dot, reaches
0.485. Lengthen the coil, and the plateau widens and rises toward $nI$; at
$\ell/a = 10$ the center is 0.981, 2% below $nI$. Once $\ell/a$ is above about
4, the end stays near one half; at $\ell/a = 1$ it is 0.354. Shorten the coil to $\ell/a = 1$, and the center falls to
0.447: a short, wide coil is closer to a single loop than to a solenoid, and
Ampere's law no longer gives its field.
::::

::::{frame} Worked Example: A Laboratory Solenoid
:::{present}
$N = 500$, $\ell = 10$ cm, $a = 1$ cm, $I = 2$ A:

$$\begin{aligned} nI &= \frac{500}{0.10} \times 2 = 10{,}000\ \text{A/m}, \qquad \mu_0 nI = 12.6\ \text{mT} \\ B(0) &= 12.6\ \text{mT} \times \frac{0.10}{\sqrt{0.10^2 + 4\times0.01^2}} = 12.3\ \text{mT} \end{aligned}$$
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

At either end, the field is $6.25$ mT, about half of $\mu_0 nI$. Both
numbers are hundreds of times the Earth's field of about $50\ \mu\text{T}$,
which is why a small coil can align a compass, or a phone's magnetometer, at
several centimeters.
:::
::::

::::{frame} The Toroid
:::{present}
<img src="../../viz/img/L30-toroid.svg"
     alt="Top view of a toroid with N turns, current out of the page along the inner edge and into the page along the outer edge, and a dashed circular Amperian path of radius rho inside the core with H along it"
     style="max-width: 300px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
$$\begin{aligned} \text{inside the core:}& \quad 2\pi\rho\ H_\phi = NI \ \Rightarrow\  \mathbf{H} = \hat{\boldsymbol{\phi}}\ \frac{NI}{2\pi\rho} \\ \text{outside the core:}& \quad 2\pi\rho\ H_\phi = 0 \ \Rightarrow\  \mathbf{H} = 0 \end{aligned}$$
:::

A **toroid** is a solenoid bent into a ring: $N$ turns wound around a
donut-shaped core. Rotating the toroid about its axis leaves it unchanged,
so $\mathbf{H}$ depends only on $\rho$ and, by the same argument as for the
line current, points along $\hat{\boldsymbol{\phi}}$. The Amperian path is a
circle of radius $\rho$ inside the core. Each turn crosses the flat disk inside
that circle once, along the inner edge of the core, so the circle encloses a
current $NI$. The two dotted circles in the figure enclose no net current: the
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
     alt="A long section of a coaxial line with current one way in the inner conductor and back in the shield, and a rectangle of length l between the conductors that the magnetic flux crosses"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{present}
$$\begin{aligned} \Phi &= \int_S \mathbf{B}\cdot d\mathbf{s} = \int_0^{\ell}\!\!\int_a^b \frac{\mu I}{2\pi\rho}\ d\rho\ dz = \frac{\mu I \ell}{2\pi}\ln\frac{b}{a} \\ L' &= \frac{\Phi}{I\ell} = \frac{\mu}{2\pi}\ln\frac{b}{a} \end{aligned}$$
:::

The **inductance** of a circuit is the magnetic flux through the circuit per
unit of current, $L = \Phi/I$, in henries. Lesson 33's Faraday's law turns a
changing flux into the voltage $d\Phi/dt = L\ dI/dt$ around the circuit, the
same form as the $L'\ \partial i/\partial t$ term in Lesson 3's telegrapher's
equations, which is why the flux per amp is the line's inductance. For a coax, the circuit is the
current path out along the inner conductor and back along the shield, and the
flux that links it crosses the flat strip between the two conductors, shown
in the figure for a length $\ell$, with the flux symbols denser where $B$ is
larger, near the inner conductor. Between the conductors
$\mathbf{B} = \mu\mathbf{H}$ points along $\hat{\boldsymbol{\phi}}$, normal to
the strip, with $B = \mu I/(2\pi\rho)$. The area element of the strip is
$d\rho\ dz$, so the flux is a double integral: the $z$ integral gives $\ell$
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
:::{present}
$$\begin{aligned} L' &= \frac{4\pi\times10^{-7}}{2\pi}\ln\frac{1.475}{0.405} = 2\times10^{-7} \times 1.293 = 259\ \text{nH/m} \\ Z_0 &= \sqrt{\frac{L'}{C'}} = \sqrt{\frac{259\times10^{-9}}{96.8\times10^{-12}}} = 51.7\ \Omega \\ v_p &= \frac{1}{\sqrt{L'C'}} = 2.00\times10^{8}\ \text{m/s} \end{aligned}$$
:::

RG-58 has $a = 0.405$ mm, $b = 1.475$ mm, and a polyethylene dielectric with
$\mu_r = 1$ and $\epsilon_r = 2.25$. The ratio of the radii is 3.642, and its
logarithm is 1.293, the same number Lesson 25 used. That gives
$L' = 259$ nH/m, matching Lesson 6. Lesson 25 derived the capacitance per
meter, $C' = 2\pi\epsilon/\ln(b/a) = 96.8$ pF/m, from Gauss's law. The
telegrapher's equations of Lessons 3 through 5 combine the two into the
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

::::{frame} Board Problem: A Parallel-Plate Line
:::{present}
Two plates of width $w = 20$ mm, $d = 1$ mm apart in air, carry $I = 1$ A in opposite directions, uniform across the width. Treat each as an infinite sheet. Find $\mathbf{H}$ between and outside the plates, and $L'$.
:::

:::{admonition} Board problem — solution
:class: tip
We use the coordinates of this lesson's current sheet. The top plate lies in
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

::::{frame} Where This Is Going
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
