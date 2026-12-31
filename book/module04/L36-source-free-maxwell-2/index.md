---
frame_view: true
---

# L36 - Plane-Wave Solutions and Lossy Media

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Plane-Wave Solutions and Lossy Media</h1>

<div class="title-rule"></div>

Today we solve the Helmholtz equation, then add conductivity and find how fast a wave decays.

Module 4: Dynamic Fields · Lesson 36

<div class="title-hero"><img src="../../viz/img/L36-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '9'">
  <li>I understand the process of decoupling and finding solutions for Maxwell's equations for dynamic fields.</li>
</ol>

:::{depth}
Lesson 35 decoupled Maxwell's equations in a lossless, source-free region into
the Helmholtz equation for each field. Today we solve it for a field that
varies along one direction only, and the solution is the same pair of
traveling waves Lesson 4 found on the transmission line. Then we put the
conductivity $\sigma$ back. Conduction current makes the permittivity complex,
the phase constant becomes a complex **propagation constant**
$\gamma = \alpha + j\beta$, and the wave decays as it travels. We derive
$\alpha$ and $\beta$ exactly, simplify them for a low-loss dielectric and for a
good conductor, and derive the **skin depth** that Lesson 27 quoted.
:::
::::

::::{frame} Where We Were
:::{present}
| Lesson 35, lossless and source-free | |
| :-- | :-- |
| Helmholtz equation | $\nabla^2\widetilde{\mathbf{E}} + \beta^2\widetilde{\mathbf{E}} = 0$ |
| Phase constant | $\beta = \omega\sqrt{\mu\epsilon}$ |
| Each of $\widetilde{E}_x$, $\widetilde{E}_y$, $\widetilde{E}_z$ | obeys the same scalar equation |
:::

Lesson 35 wrote Maxwell's equations with phasors, removed the sources and the
conductivity, and took the curl of Faraday's law to eliminate
$\widetilde{\mathbf{H}}$. The result is the Helmholtz equation above, and the
magnetic field obeys the same equation with the same $\beta$. The vector
Laplacian acts on each Cartesian component separately, so the Helmholtz
equation is three scalar equations of the same form, one for each of
$\widetilde{E}_x$, $\widetilde{E}_y$, and $\widetilde{E}_z$. Today we solve
one of them.
::::

::::{frame} A Field That Varies Along z
:class: math-under

:::{present}
<img src="../../viz/img/L36-plane.svg"
     alt="Axes with x up, z to the right, and y out of the page. Three parallel planes of constant z stand along the z axis. On each plane three arrows of E point along x and are identical; from plane to plane the arrows change length, and on the third plane they point down."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We look for the simplest field: $\class{q2}{\widetilde{\mathbf{E}}}$ points along $\hat{\mathbf{x}}$ and depends only on $z$, so it is the same over each plane $\class{q1}{z = \text{constant}}$.
:::
:::{step} Its divergence, $\partial\widetilde{E}_x/\partial x$, is zero, because $\widetilde{E}_x$ does not change along $x$. A region with no charge allows this field.
:::
:::{step} The Laplacian keeps only its $z$ term, which is an ordinary second derivative.
$$\nabla^2\class{q2}{\widetilde{\mathbf{E}}} = \hat{\mathbf{x}}\ \frac{d^2\widetilde{E}_x}{dz^2}$$
:::
:::{step} The Helmholtz equation becomes the ordinary differential equation Lesson 4 solved for the voltage on a lossless line.
:class: result
$$\frac{d^2\widetilde{E}_x}{dz^2} + \beta^2\widetilde{E}_x = 0$$
:::

We look for the simplest field the equation allows. We let the electric field
point along $\hat{\mathbf{x}}$ and depend only on $z$,
$\widetilde{\mathbf{E}} = \hat{\mathbf{x}}\ \widetilde{E}_x(z)$, so it is the
same at every point of each plane $z = $ constant. The figure draws three of
those planes in purple and the field on them in teal: the arrows on one plane
are identical, and they change only from plane to plane. First we check that
a charge-free region permits this field: its divergence is $\partial\widetilde{E}_x/\partial x$,
which is zero because $\widetilde{E}_x$ does not depend on $x$, so it
satisfies $\nabla\cdot\widetilde{\mathbf{E}} = 0$. The Laplacian of
$\widetilde{E}_x$ then has only its $z$ term, and because $\widetilde{E}_x$
depends on $z$ alone, that term is an ordinary second derivative. The vector
equation reduces to one ordinary differential equation, the same one Lesson 4
solved for the voltage on a lossless line.
::::

::::{frame} The General Solution
:class: chain

:::{step} We try an exponential, as Lesson 4 did.
$$\widetilde{E}_x = A e^{sz}$$
:::
:::{step} Substituting and dividing out $A e^{sz}$, which is never zero, leaves the characteristic equation.
$$s^2 + \beta^2 = 0$$
:::
:::{step} Its two roots are imaginary.
$$s = \pm j\beta$$
:::
:::{step} The equation is linear and second order, so the general solution is the sum of both exponentials, each with its own complex constant.
:class: result
$$\widetilde{E}_x(z) = E_0^+ e^{-j\beta z} + E_0^- e^{+j\beta z}$$
:::
:::{takeaway}
This is the solution Lesson 4 found for the voltage on a lossless line, with $E_0^+$ and $E_0^-$ in place of $V_0^+$ and $V_0^-$.
:::

We solve it as Lesson 4 did. A trial solution $A e^{sz}$ has second
derivative $s^2 A e^{sz}$; substituting and dividing out $A e^{sz}$, which is
never zero, leaves the characteristic equation $s^2 + \beta^2 = 0$. Its roots
are $s = \pm j\beta$. The equation is linear and second order, so the general
solution is the sum of the two exponentials, each with its own complex
constant. We name the constants $E_0^+$ and $E_0^-$ by the direction each
wave travels, which the next frame shows. A source somewhere outside the
region sets $E_0^+$, and a boundary that reflects part of the wave sets
$E_0^-$, the subject of Lesson 38.
::::

::::{frame} Phase Velocity and Wavelength
:class: figure-first

:::{present}
<img src="../../viz/img/L36-travel.svg"
     alt="Each term of the field at two instants, side by side. A crest of the first term has moved toward plus z at the phase velocity, and the distance between two of its crests is one wavelength. A crest of the second term has moved toward minus z."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Multiplying by $e^{j\omega t}$ and taking the real part turns the first term into a cosine that travels toward $+z$.
$$\class{q2}{\left\vert E_0^+\right\vert\cos\left(\omega t - \beta z + \phi^+\right)}$$
:::
:::{step} The second term travels toward $-z$ at the same speed.
$$\class{q1}{\left\vert E_0^-\right\vert\cos\left(\omega t + \beta z + \phi^-\right)}$$
:::
:::{step} A crest moves at the **phase velocity**, and at a fixed instant the field repeats every **wavelength**.
:class: result
$$v_p = \frac{\omega}{\beta} = \frac{1}{\sqrt{\mu\epsilon}}, \qquad \lambda = \frac{2\pi}{\beta}$$
:::
:::{takeaway}
The field is the same everywhere on each plane of constant $z$, so each term is a **uniform plane wave**.
:::

We return to the time domain by multiplying by $e^{j\omega t}$ and taking the
real part, with $E_0^\pm = \left\vert E_0^\pm\right\vert e^{j\phi^\pm}$:

$$\begin{aligned} E_x(z,t) &= \left\vert E_0^+\right\vert\cos\left(\omega t - \beta z + \phi^+\right) \\ &+ \left\vert E_0^-\right\vert\cos\left(\omega t + \beta z + \phi^-\right) \end{aligned}$$

The figure draws each term at $t = 0$, faded, and a short time later. As in
Lesson 4, a point of constant phase on the first term, in teal, moves toward
$+z$ at the **phase velocity** $\omega/\beta$, and the second term, in purple,
moves toward $-z$ at the same speed. Substituting
$\beta = \omega\sqrt{\mu\epsilon}$ gives $v_p = 1/\sqrt{\mu\epsilon}$, the
speed Lesson 35 read from the wave equation. At a fixed instant, the field
repeats every $2\pi/\beta$ in $z$, which is the **wavelength**. Because the
field is the same everywhere on each plane of constant $z$, each term is a
**uniform plane wave**. Lesson 37 finds its magnetic field and its
polarization.
::::

::::{frame} Conductivity Makes ε Complex
:class: chain

:::{step} Where current flows, $\mathbf{H}$ curls. The region now conducts, so Lesson 27's conduction current $\sigma\widetilde{\mathbf{E}}$ joins the displacement current.
$$\nabla\times\widetilde{\mathbf{H}} = \sigma\widetilde{\mathbf{E}} + j\omega\epsilon\widetilde{\mathbf{E}}$$
:::
:::{step} Both terms are proportional to $\widetilde{\mathbf{E}}$, so we factor out $j\omega$.
$$\nabla\times\widetilde{\mathbf{H}} = j\omega\left(\epsilon - j\frac{\sigma}{\omega}\right)\widetilde{\mathbf{E}}$$
:::
:::{step} We collect what is left into the **complex permittivity** $\epsilon_c$.
:class: result
$$\nabla\times\widetilde{\mathbf{H}} = j\omega\epsilon_c\widetilde{\mathbf{E}}, \qquad \epsilon_c = \epsilon - j\frac{\sigma}{\omega}$$
:::
:::{takeaway}
The law has its lossless form with $\epsilon_c$ in place of $\epsilon$, so every step of Lesson 35 still applies.
:::

Now we let the region conduct. It still contains no free charge, because
Lesson 33 showed that charge placed inside a conductor decays in the
relaxation time $\tau_r = \epsilon/\sigma$, so
$\nabla\cdot\widetilde{\mathbf{E}} = 0$ still holds. The electric field now
drives a conduction current $\widetilde{\mathbf{J}} = \sigma\widetilde{\mathbf{E}}$,
Lesson 27's point form of Ohm's law, and the Ampere–Maxwell law gains that
term. Both terms on the right are proportional to $\widetilde{\mathbf{E}}$, so
we factor out $j\omega$ and collect the rest into a **complex permittivity**
$\epsilon_c$. The Ampere–Maxwell law then has exactly its lossless form with
$\epsilon_c$ in place of $\epsilon$, and every step of Lesson 35 still applies.
::::

::::{frame} The Loss Tangent
:class: math-under

:::{present}
<img src="../../viz/img/L36-loss-angle.svg"
     alt="The complex plane. The complex permittivity is an arrow from the origin to a point with real part epsilon and imaginary part minus sigma over omega, so it lies below the real axis by the angle delta c."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Factoring $\epsilon$ out of $\epsilon_c$ leaves the ratio $\sigma/(\omega\epsilon)$.
$$\epsilon_c = \epsilon\left(1 - j\frac{\sigma}{\omega\epsilon}\right)$$
:::
:::{step} That ratio is the **loss tangent**, the tangent of the angle $\class{q1}{\delta_c}$ by which $\epsilon_c$ lies below the real axis.
$$\tan\class{q1}{\delta_c} = \frac{\sigma}{\omega\epsilon}$$
:::
:::{step} It compares two currents: the conduction current density $\sigma E$ over the displacement current density $\omega\epsilon E$.
:::
:::{step} Polyethylene has $\tan\delta_c = 2\times10^{-4}$ at any frequency. Copper at 100 MHz has $\sigma/(\omega\epsilon_0) = 1.0\times10^{10}$ (Lesson 33).
:class: result
:::

Factoring $\epsilon$ out of the complex permittivity leaves the ratio
$\sigma/(\omega\epsilon)$, the magnitude of the conduction current density
$\sigma E$ divided by the magnitude of the displacement current density
$\omega\epsilon E$. It is the **loss tangent** that Lesson 5 used for
polyethylene, the tangent of the angle by which $\epsilon_c$ lies below the
real axis. The figure draws $\epsilon_c$ in the complex plane, with real part
$\epsilon$ and imaginary part $-\sigma/\omega$, and marks that angle in
purple. Lesson 5 wrote the angle $\delta$; from here on we write it
$\delta_c$, for the angle of $\epsilon_c$, so that $\delta$ alone means the
skin depth later in this lesson. Datasheets usually give a dielectric's loss as
$\tan\delta_c$, and Lesson 27 turned that into the equivalent conductivity
$\sigma = \omega\epsilon\tan\delta_c$, $2.5\ \mu$S/m for polyethylene at
100 MHz. Lesson 33 compared the two currents in copper and found conduction
current larger by ten orders of magnitude.
::::

::::{frame} The Propagation Constant
:class: chain

:::{step} Lesson 35's decoupling, with $\epsilon_c$ in place of $\epsilon$, gives the Helmholtz equation with a complex constant.
$$\nabla^2\widetilde{\mathbf{E}} + \omega^2\mu\epsilon_c\ \widetilde{\mathbf{E}} = 0$$
:::
:::{step} We name that constant $-\gamma^2$.
$$\nabla^2\widetilde{\mathbf{E}} - \gamma^2\widetilde{\mathbf{E}} = 0$$
:::
:::{step} Substituting $\epsilon_c$ puts the conductivity beside $j\omega\epsilon$.
$$\gamma^2 = -\omega^2\mu\epsilon_c = j\omega\mu\left(\sigma + j\omega\epsilon\right)$$
:::
:::{step} Lesson 4's line has the same form: $j\omega\mu$ is in the place of the series impedance, and $\sigma$ is in the place of $G'$.
:class: result
$$\gamma^2 = \left(R' + j\omega L'\right)\left(G' + j\omega C'\right)$$
:::
:::{takeaway}
We take the root $\gamma = \alpha + j\beta$ with $\alpha \ge 0$ and $\beta > 0$. With $\sigma = 0$ it is $j\omega\sqrt{\mu\epsilon}$, the lossless result.
:::

Repeating Lesson 35's decoupling with $\epsilon_c$ in place of $\epsilon$
gives the Helmholtz equation with $\omega^2\mu\epsilon_c$ in place of
$\beta^2$. That constant is now complex, so we write it as $-\gamma^2$, with

$$\begin{aligned} \gamma^2 &= -\omega^2\mu\epsilon_c = j\omega\mu\ j\omega\epsilon_c \\ &= j\omega\mu\left(\sigma + j\omega\epsilon\right) \end{aligned}$$

This is the same form as the line's $\gamma^2$ in Lesson 4: $j\omega\mu$ plays
the series impedance with no series resistance, and $\sigma + j\omega\epsilon$
plays the shunt admittance, with $\sigma$ in the place of $G'$. Lesson 27
found the same correspondence for the coax, $G'/C' = \sigma/\epsilon$. We take
the root $\gamma = \alpha + j\beta$ with $\alpha \ge 0$ and $\beta > 0$. With
$\sigma = 0$, $\gamma = j\omega\sqrt{\mu\epsilon}$, the lossless result.
::::

::::{frame} The Wave Decays as It Travels
:class: big-figure

:::{present}
<img src="../../viz/img/L36-decaying-wave.svg"
     alt="A snapshot of the electric field against depth z for a wave traveling in plus z in a lossy medium: a cosine inside a dashed envelope, the magnitude of E zero plus times e to the minus alpha z, that falls to 1 over e of its starting value at one skin depth delta. A dimension line marks one wavelength between two crests."
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The characteristic equation now has the roots $s = \pm\gamma$. We keep the wave toward $+z$ and split its exponential.
$$\widetilde{E}_x = E_0^+ e^{-\gamma z} = E_0^+ e^{-\alpha z}e^{-j\beta z}$$
:::
:::{step} In the time domain, a $\class{q2}{\text{cosine}}$ travels at $\omega/\beta$ inside an $\class{q1}{\text{envelope}}$ that shrinks with depth.
$$E_x = \class{q1}{\left\vert E_0^+\right\vert e^{-\alpha z}}\class{q2}{\cos\left(\omega t - \beta z + \phi^+\right)}$$
:::
:::{step} The **attenuation constant** $\alpha$ sets how fast the envelope falls. It reaches $1/e$ of its starting value at the **skin depth** $\class{q1}{\delta}$.
:class: result
$$\class{q1}{\delta} = \frac{1}{\alpha}$$
:::

The general solution has the form of Lesson 4's lossy line,
$\widetilde{E}_x = E_0^+ e^{-\gamma z} + E_0^- e^{+\gamma z}$, by the same
characteristic equation with $s = \pm\gamma$. Splitting $e^{-\gamma z}$ into
$e^{-\alpha z}e^{-j\beta z}$ and returning to the time domain, the forward
wave is

$$E_x(z,t) = \left\vert E_0^+\right\vert e^{-\alpha z}\cos\left(\omega t - \beta z + \phi^+\right)$$

a cosine that travels toward $+z$ at $\omega/\beta$ inside an envelope
that shrinks as $e^{-\alpha z}$. The figure is a snapshot at $t = 0$, with
the field in teal and the envelope in purple. The
attenuation constant $\alpha$ sets how fast the envelope falls, and the
distance $1/\alpha$, where it reaches $1/e$ of its starting value, is the
skin depth $\delta$. The wavelength is still $2\pi/\beta$, the distance
between two crests. In this example the wave completes two cycles in one
skin depth. In a good conductor the wave completes less than one-sixth of a
cycle in that distance, as the Skin Depth frame shows.
::::

::::{frame} Solving for α and β
:class: chain

:::{step} We square $\gamma = \alpha + j\beta$ and set it equal to the $\gamma^2$ of the medium.
$$\alpha^2 - \beta^2 + j2\alpha\beta = -\omega^2\mu\epsilon + j\omega\mu\sigma$$
:::
:::{step} The real parts are equal, and so are the imaginary parts.
$$\alpha^2 - \beta^2 = -\omega^2\mu\epsilon, \qquad 2\alpha\beta = \omega\mu\sigma$$
:::
:::{step} Substituting $\beta = \omega\mu\sigma/2\alpha$ into the first and multiplying by $\alpha^2$ gives a quadratic in $\alpha^2$.
$$\left(\alpha^2\right)^2 + \omega^2\mu\epsilon\ \alpha^2 - \frac{\omega^2\mu^2\sigma^2}{4} = 0$$
:::
:::{step} $\alpha^2$ must be positive, so we keep the plus root and take its square root. Here $p = \sigma/(\omega\epsilon)$, the loss tangent.
$$\alpha = \omega\sqrt{\frac{\mu\epsilon}{2}}\left[\sqrt{1 + p^2} - 1\right]^{1/2}$$
:::
:::{step} Then $\beta^2 = \alpha^2 + \omega^2\mu\epsilon$ turns the $-1$ into $+1$.
:class: result
$$\beta = \omega\sqrt{\frac{\mu\epsilon}{2}}\left[\sqrt{1 + p^2} + 1\right]^{1/2}$$
:::

We expand $\left(\alpha + j\beta\right)^2 = \alpha^2 - \beta^2 + j2\alpha\beta$,
set it equal to $\gamma^2 = -\omega^2\mu\epsilon + j\omega\mu\sigma$, and match
the real and imaginary parts:
$\alpha^2 - \beta^2 = -\omega^2\mu\epsilon$ and $2\alpha\beta = \omega\mu\sigma$.
The second gives $\beta = \omega\mu\sigma/2\alpha$. Substituting it into the
first and multiplying by $\alpha^2$,

$$\left(\alpha^2\right)^2 + \omega^2\mu\epsilon\ \alpha^2 - \frac{\omega^2\mu^2\sigma^2}{4} = 0$$

which is a quadratic in $\alpha^2$. Writing $p = \sigma/(\omega\epsilon)$
for the loss tangent, its roots are

$$\alpha^2 = \frac{\omega^2\mu\epsilon}{2}\left[-1 \pm \sqrt{1 + p^2}\right]$$

and $\alpha^2$ must be positive, so we keep the plus sign. Then
$\beta^2 = \alpha^2 + \omega^2\mu\epsilon$ adds $2$ inside the bracket,
turning $-1$ into $+1$. Taking the square root of each,

$$\begin{aligned} \alpha &= \omega\sqrt{\frac{\mu\epsilon}{2}}\left[\sqrt{1 + p^2} - 1\right]^{1/2} \\ \beta &= \omega\sqrt{\frac{\mu\epsilon}{2}}\left[\sqrt{1 + p^2} + 1\right]^{1/2} \end{aligned}$$

Both depend on the material only through $\mu$,
$\epsilon$, and the loss tangent $p$.
::::

::::{frame} Two Limits
:class: big-figure

:::{present}
<img src="../../viz/img/L36-regimes.svg"
     alt="Log-log plot of alpha and beta, each divided by omega root mu epsilon, against sigma over omega epsilon from 0.0001 to 100000. Beta is flat at one below a ratio of one and rises above it; alpha rises in proportion to the ratio below one, along the dashed low-loss limit, and far above one alpha and beta merge on the dashed good-conductor limit. Markers show polyethylene at 0.0002, seawater at 1 gigahertz at 0.89, and seawater at 10 kilohertz at 89,000; a label with an arrow pointing up and to the right says that copper at 100 megahertz lies off the plot"
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The plot shows the exact $\class{q1}{\alpha}$ and $\class{q2}{\beta}$, each divided by the lossless $\omega\sqrt{\mu\epsilon}$, against the loss tangent.
:::
:::{step} Below about $0.1$, $\class{q2}{\beta}$ keeps its lossless value and $\class{q1}{\alpha}$ grows in proportion to $\sigma$. The material is a **low-loss dielectric**.
:::
:::{step} Far above one, $\class{q1}{\alpha}$ and $\class{q2}{\beta}$ merge and grow as $\sqrt{\sigma}$. The material is a **good conductor**.
:::
:::{step} Near a ratio of one, only the exact formulas apply.
:class: result
:::

The figure plots the exact $\alpha$, in purple, and $\beta$, in teal, each
divided by its lossless
value $\omega\sqrt{\mu\epsilon}$, against the loss tangent. Below a ratio of
about $0.1$, $\beta$ stays at its lossless value and $\alpha$ grows in
proportion to $\sigma$: the material is a **low-loss dielectric**. Far above a
ratio of one, $\alpha$ and $\beta$ approach each other and grow as the square
root of $\sigma$: the material is a **good conductor**. At a ratio of $10$ they
still differ by 10%, and at $100$ by 1%. Near a ratio of one, only the exact
formulas apply. The dashed lines are the two approximations the next frames
derive. The markers place three materials on the same axis: polyethylene at
any frequency, seawater at 1 GHz near a ratio of one, and seawater at 10 kHz
far into the conductor regime. Copper at 100 MHz, with a ratio of
$10^{10}$, lies off the plot, up and to the right along the merged curves.
::::

::::{frame} The Low-Loss Limit
:class: chain

:::{step} We factor the lossless $j\omega\sqrt{\mu\epsilon}$ out of $\gamma$.
$$\gamma = j\omega\sqrt{\mu\epsilon}\sqrt{1 - j\frac{\sigma}{\omega\epsilon}}$$
:::
:::{step} For $\sigma/(\omega\epsilon) \ll 1$, the binomial approximation $\sqrt{1 + x} \approx 1 + x/2$ is enough.
$$\gamma \approx j\omega\sqrt{\mu\epsilon}\left(1 - j\frac{\sigma}{2\omega\epsilon}\right)$$
:::
:::{step} We multiply out the second term. It is real, so it is $\alpha$.
$$j\omega\sqrt{\mu\epsilon}\left(-j\frac{\sigma}{2\omega\epsilon}\right) = \frac{\sigma}{2}\sqrt{\frac{\mu}{\epsilon}}$$
:::
:::{step} The imaginary part keeps its lossless value.
:class: result
$$\alpha \approx \frac{\sigma}{2}\sqrt{\frac{\mu}{\epsilon}}, \qquad \beta \approx \omega\sqrt{\mu\epsilon}$$
:::
:::{takeaway}
To first order, a little loss makes the wave decay but does not change its speed.
:::

We factor the lossless $j\omega\sqrt{\mu\epsilon}$ out of $\gamma$, which
leaves $\sqrt{1 - j\sigma/(\omega\epsilon)}$. When the loss tangent is small,
the first two terms of the binomial expansion are enough. Multiplying out the
second term,

$$j\omega\sqrt{\mu\epsilon}\left(-j\frac{\sigma}{2\omega\epsilon}\right) = \frac{\sigma}{2}\frac{\sqrt{\mu\epsilon}}{\epsilon} = \frac{\sigma}{2}\sqrt{\frac{\mu}{\epsilon}}$$

is real, so it is $\alpha$, and the imaginary part keeps its lossless value. To first
order, a little loss makes the wave decay but does not change its speed. The
factor $\sqrt{\mu/\epsilon}$ has units of ohms; Lesson 37 derives it as the
**intrinsic impedance** $\eta$ of the medium. The result has the form of Lesson 5's dielectric
term on a low-loss line, $G'Z_0/2$, with $\sigma$ for $G'$ and $\eta$ for
$Z_0$.
::::

::::{frame} Worked Example: Loss in Polyethylene
:class: compare

:::{step} At 100 MHz, polyethylene, with $\epsilon_r = 2.25$ and $\tan\delta_c = 2\times10^{-4}$, has $\sigma = 2.50\times10^{-6}$ S/m and $\sqrt{\mu_0/\epsilon} = 251\ \Omega$.
<img src="../../viz/img/L36-ex-wave.svg"
     alt="A plane wave traveling to the right through a block of polyethylene.">

$$\alpha = \frac{\sigma}{2}\sqrt{\frac{\mu_0}{\epsilon}} = 3.14\times10^{-4}\ \text{Np/m}$$
:::
:::{step} Lesson 5's dielectric term for RG-58, a line filled with the same polyethylene, uses $G' = 1.217\times10^{-5}$ S/m and $Z_0 = 51.67\ \Omega$.
:class: result
<img src="../../viz/img/L36-ex-line.svg"
     alt="The cross-section of RG-58 coaxial line: an inner conductor, polyethylene, and the shield.">

$$\frac{G'Z_0}{2} = 3.14\times10^{-4}\ \text{Np/m}$$
:::
:::{takeaway}
The two agree, because the line's dielectric loss is the loss of the wave traveling through its polyethylene: 2.73 dB per kilometer.
:::

:::{admonition} Worked example — the dielectric loss of RG-58
:class: tip
The polyethylene in RG-58 has $\sigma/(\omega\epsilon) = \tan\delta_c = 2\times10^{-4}$,
so the low-loss limit applies. Its equivalent conductivity at 100 MHz is
$\sigma = 2\pi\times10^8\times2.25\times8.854\times10^{-12}\times2\times10^{-4} = 2.50\times10^{-6}$ S/m,
and $\sqrt{\mu_0/2.25\epsilon_0} = 376.7/1.5 = 251\ \Omega$. The attenuation
constant is

$$\alpha = \frac{2.50\times10^{-6}\times251}{2} = 3.14\times10^{-4}\ \text{Np/m}$$

With Lesson 5's conversion of
$8.686$ dB per neper, that is
$8.686\times3.14\times10^{-4}\times1000 = 2.73$ dB per kilometer.

Lesson 5 gave the dielectric term of a low-loss line's attenuation as
$G'Z_0/2$, with $G' = \omega C'\tan\delta_c = 1.22\times10^{-5}$ S/m and
$Z_0 = 51.7\ \Omega$ for RG-58. Carrying one more digit in each,
$G' = 1.217\times10^{-5}$ S/m and $Z_0 = 51.67\ \Omega$, the line's own
constants give

$$\frac{G'Z_0}{2} = \frac{1.217\times10^{-5}\times51.67}{2} = 3.14\times10^{-4}\ \text{Np/m}$$

The two results agree because the line's dielectric loss is the loss of the
wave traveling through its polyethylene. The exact formula gives
$3.14\times10^{-4}$ Np/m and $\beta = 3.144$ rad/m, the lossless value of
Lesson 35, to four figures.
:::
::::

::::{frame} The Good-Conductor Limit
:class: math-under

:::{present}
<img src="../../viz/img/L36-root-j.svg"
     alt="The upper half of the unit circle in the complex plane. The number j points straight up, at 90 degrees. Its square root points at 45 degrees, pi over 4, with real part and imaginary part each equal to 1 over root 2."
     style="max-width: 370px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For $\sigma/(\omega\epsilon) \gg 1$, conduction current dominates, so we drop $j\omega\epsilon$ beside $\sigma$, and $\gamma \approx \sqrt{j\omega\mu\sigma}$.
:::
:::{step} $j$ sits at $90^\circ$ on the unit circle, so $\class{q1}{\sqrt{j}}$ sits at $45^\circ$, with equal real and imaginary parts.
$$\class{q1}{\sqrt{j}} = e^{j\pi/4} = \frac{1 + j}{\sqrt{2}}$$
:::
:::{step} The real and imaginary parts of $\gamma$ are therefore equal. With $\omega = 2\pi f$, each is $\sqrt{\pi f\mu\sigma}$.
$$\alpha = \beta \approx \sqrt{\frac{\omega\mu\sigma}{2}} = \sqrt{\pi f\mu\sigma}$$
:::
:::{step} $\beta$ now depends on $\sigma$ and grows as $\sqrt{f}$, so the phase velocity changes with frequency inside a conductor.
:class: result
:::

In a good conductor the conduction current is much larger than the
displacement current, so $\sigma + j\omega\epsilon \approx \sigma$ and
$\gamma^2 \approx j\omega\mu\sigma$. The square root of $j$ is $e^{j\pi/4}$,
because $j = e^{j\pi/2}$, and

$$\begin{aligned} \gamma &\approx \sqrt{j\omega\mu\sigma} = \sqrt{\omega\mu\sigma}\ e^{j\pi/4} \\ e^{j\pi/4} &= \cos 45^\circ + j\sin 45^\circ = \frac{1 + j}{\sqrt{2}} \end{aligned}$$

The figure draws $j$ and its square root, in purple, on the unit circle. The
real and imaginary parts of $\gamma$ are therefore equal, and with
$\omega = 2\pi f$, each is $\sqrt{\pi f\mu\sigma}$. The phase constant is no
longer $\omega\sqrt{\mu\epsilon}$: it depends on $\sigma$ and grows only as
$\sqrt{f}$, so the phase velocity $\omega/\beta$ changes with frequency inside
a conductor.
::::

::::{frame} Skin Depth
:class: big-figure

:::{present}
<img src="../../viz/img/L36-skin.svg"
     alt="A snapshot of the field against depth inside a good conductor. The dashed envelope falls to 1 over e at one skin depth delta. The field crosses zero before two skin depths and is too small to see by one wavelength, which is 2 pi times delta."
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **skin depth** $\class{q1}{\delta}$ is the distance over which the field amplitude falls by $1/e$.
$$\class{q1}{\delta} = \frac{1}{\alpha} = \frac{1}{\sqrt{\pi f\mu\sigma}}$$
:::
:::{step} In a good conductor $\alpha = \beta$, so $\class{q1}{\delta} = \lambda/2\pi$. The $\class{q2}{\text{field}}$ is gone in less than one wavelength.
:::
:::{step} Copper has $\sigma = 5.8\times10^7$ S/m and $\mu = \mu_0$, so $\delta = 6.61\ \mu$m at 100 MHz and $8.53$ mm at 60 Hz.
:class: result
:::
:::{takeaway}
The current density $\sigma\widetilde{\mathbf{E}}$ decays with the field, so the current flows in a layer about $\delta$ thick.
:::

The **skin depth** is the distance over which the field amplitude falls by
$1/e$. In a good conductor $\alpha = \beta$, so one skin depth is also
$1/\beta = \lambda/2\pi$: the field decays to $1/e$ in less than a sixth of a
wavelength and is effectively gone after a few skin depths. The figure draws
that wave, in teal, and its envelope, in purple, on one axis of depth: at one
wavelength, $2\pi\delta$, the envelope has fallen to $e^{-2\pi} = 0.2\%$ of its
starting value. For copper,
$\sigma = 5.8\times10^7$ S/m and $\mu = \mu_0$, so at 100 MHz

$$\begin{aligned} \delta &= \frac{1}{\sqrt{\pi\times10^8\times4\pi\times10^{-7}\times5.8\times10^7}} \\ &= 6.61\ \mu\text{m} \end{aligned}$$

This derives the skin depth that Lesson 27 quoted. The current density
$\widetilde{\mathbf{J}} = \sigma\widetilde{\mathbf{E}}$ decays with the field,
so the current flows in a layer about $\delta$ thick, which is why Lesson 27
computed the resistance of RG-58's center conductor from an area of
$2\pi a\delta$. At 60 Hz the skin depth in copper is $8.53$ mm, which is why
large power conductors gain little from copper deeper than about a centimeter.
::::

::::{frame} Which Limit Applies
:class: compare

:::{step} Polyethylene has $\sigma/(\omega\epsilon) = 2\times10^{-4}$ at any frequency. It is low-loss, and its $\class{q1}{\text{envelope}}$ stays flat over many wavelengths.
<img src="../../viz/img/L36-case-low.svg"
     alt="Two wavelengths of the field in polyethylene. The envelope is flat: the wave does not visibly decay.">
:::
:::{step} Seawater, with $\sigma = 4$ S/m and $\epsilon_r = 81$, has a ratio of $0.89$ at 1 GHz. Neither limit holds, and the exact formula gives $\class{q1}{\delta} = 1.29$ cm.
<img src="../../viz/img/L36-case-mid.svg"
     alt="Two wavelengths of the field in seawater at 1 gigahertz. The envelope falls to 1 over e at a skin depth of about 0.4 wavelength, and the wave is nearly gone after two wavelengths.">
:::
:::{step} At 10 kHz the same seawater has a ratio of $8.9\times10^{4}$. It is a good conductor, with $\class{q1}{\delta} = 2.52$ m.
:class: result
<img src="../../viz/img/L36-case-cond.svg"
     alt="Two wavelengths of the field in seawater at 10 kilohertz. The envelope falls to 1 over e at a skin depth of about one-sixth of a wavelength, and the wave is gone within the first wavelength.">
:::
:::{takeaway}
The ratio depends on frequency, so one material can fall in either limit. Compute $\sigma/(\omega\epsilon)$ before using either one.
:::

| Material | $f$ | $\sigma/(\omega\epsilon)$ | Behavior |
| :-- | :-- | :-- | :-- |
| Polyethylene | any | $2\times10^{-4}$ | low-loss |
| Seawater | 10 kHz | $8.9\times10^{4}$ | conductor, $\delta = 2.52$ m |
| Seawater | 1 GHz | $0.89$ | neither, $\delta = 1.29$ cm |
| Copper | 100 MHz | $1.0\times10^{10}$ | conductor, $\delta = 6.61\ \mu$m |

The same material can fall in either limit, because the ratio depends on
frequency. Each panel draws two wavelengths of the wave, in teal, with its
envelope, in purple, to that material's own ratio of $\alpha$ to $\beta$.
Seawater, with $\sigma = 4$ S/m and $\epsilon_r = 81$, is a good
conductor at 10 kHz, where its skin depth is $2.52$ m. That depth is why
communication with a submerged submarine uses very low frequencies: a signal at
higher frequency cannot reach a useful depth. At 1 GHz the ratio is $0.89$, so
neither approximation holds, and the exact formula gives
$\alpha = 77.4$ Np/m, a skin depth of $1.29$ cm. The good-conductor formula
would give $0.80$ cm there, wrong by a factor of $1.6$. Before using either
limit, compute $\sigma/(\omega\epsilon)$.
::::

::::{frame} Example Problem: A Material Between the Limits
:::{present}
A 2.45 GHz wave enters a moist material modeled with $\epsilon_r = 52$, $\mu = \mu_0$, and $\sigma = 2$ S/m.

Find $\alpha$, $\beta$, the skin depth, and the fraction of the field amplitude left 2 cm in.
:::

:::{admonition} Example problem — solution
:class: tip
First we find which limit applies. The angular frequency, the product
$\omega\epsilon$, and the loss tangent are

$$\begin{aligned} \omega &= 2\pi \times 2.45\times10^9 = 1.539\times10^{10}\ \text{rad/s} \\ \omega\epsilon &= 1.539\times10^{10} \times 52 \times 8.854\times10^{-12} = 7.09\ \text{S/m} \\ p = \frac{\sigma}{\omega\epsilon} &= \frac{2}{7.09} = 0.282 \end{aligned}$$

The Two Limits frame puts the low-loss limit below a ratio of about $0.1$ and
the good-conductor limit far above one. A ratio of $0.282$ lies between them,
so we use the exact formulas. The factor outside the brackets is

$$\omega\sqrt{\frac{\mu\epsilon}{2}} = \frac{\omega}{c}\sqrt{\frac{\epsilon_r}{2}} = \frac{1.539\times10^{10}}{2.998\times10^8}\sqrt{26} = 261.8\ \text{m}^{-1}$$

and the square root inside them is

$$\sqrt{1 + p^2} = \sqrt{1.0796} = 1.0391$$

The attenuation and phase constants follow:

$$\begin{aligned} \alpha &= 261.8\left[1.0391 - 1\right]^{1/2} = 261.8 \times 0.1976 = 51.7\ \text{Np/m} \\ \beta &= 261.8\left[1.0391 + 1\right]^{1/2} = 261.8 \times 1.428 = 373.9\ \text{rad/m} \end{aligned}$$

The skin depth and the wavelength in the material are

$$\begin{aligned} \delta &= \frac{1}{\alpha} = \frac{1}{51.7} = 1.93\ \text{cm} \\ \lambda &= \frac{2\pi}{\beta} = \frac{2\pi}{373.9} = 1.68\ \text{cm} \end{aligned}$$

against a wavelength of 12.2 cm in air. After 2 cm the amplitude has fallen
by the factor

$$e^{-\alpha z} = e^{-51.7 \times 0.02} = e^{-1.03} = 0.355$$

so 35.5% of the field amplitude remains. We compare $\beta$ with its lossless
value:

$$\omega\sqrt{\mu\epsilon} = 261.8\sqrt{2} = 370.3\ \text{rad/m}$$

The conductivity raises $\beta$ by 1%, and it produces all of $\alpha$.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| 1D Helmholtz | $\widetilde{\mathbf{E}} = \hat{\mathbf{x}}\ \widetilde{E}_x(z)$ | $\widetilde{E}_x = E_0^+e^{-j\beta z} + E_0^-e^{+j\beta z}$ |
| Phase velocity, wavelength | Lossless medium | $v_p = 1/\sqrt{\mu\epsilon}$, $\lambda = 2\pi/\beta$ |
| Complex permittivity | Conduction current folded into $\epsilon$ | $\epsilon_c = \epsilon - j\sigma/\omega$ |
| Loss tangent | Conduction over displacement current | $\tan\delta_c = \sigma/(\omega\epsilon)$ |
| Propagation constant | $\gamma = \alpha + j\beta$ | $\gamma^2 = j\omega\mu(\sigma + j\omega\epsilon)$ |
| Low-loss limit | $\sigma/(\omega\epsilon) \ll 1$ | $\alpha \approx (\sigma/2)\sqrt{\mu/\epsilon}$, $\beta \approx \omega\sqrt{\mu\epsilon}$ |
| Good-conductor limit | $\sigma/(\omega\epsilon) \gg 1$ | $\alpha = \beta \approx \sqrt{\pi f\mu\sigma}$ |
| Skin depth | $1/\alpha$ | $\delta = 1/\sqrt{\pi f\mu\sigma}$; copper at 100 MHz, $6.61\ \mu$m |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L36_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L36_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 37**: the magnetic field of a uniform plane wave and the intrinsic impedance $\eta$.
- **Lesson 37**: polarization, the direction the electric field traces in time.
:::

Today we solved the Helmholtz equation for a field that varies only along $z$
and found a pair of traveling waves. Adding conductivity made the propagation
constant complex, and the two limits of the exact result cover dielectrics and
conductors, including the skin depth of a conductor. Lesson 37 uses Faraday's
law to find the magnetic field that travels with each wave, which defines the
**intrinsic impedance** $\eta$, the field's counterpart of $Z_0$. It then lets
the electric field have both $x$ and $y$ components and asks what direction
the field points as time goes on, which is the wave's **polarization**.

Before Lesson 37, read sections 9.4 through 9.6 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
