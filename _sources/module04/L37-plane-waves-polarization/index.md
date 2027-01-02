---
frame_view: true
---

# L37 - Uniform Plane Waves and Polarization

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Uniform Plane Waves and Polarization</h1>

<div class="title-rule"></div>

Today we find the fields of a uniform plane wave and the path its electric field traces.

Module 4: Dynamic Fields · Lesson 37

<div class="title-hero"><img src="../../viz/img/L37-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '9'; counter-reset: lo 1">
  <li>I can articulate what a Uniform Plane Wave (UPW) is and describe key properties that relate the electric and magnetic field.</li>
  <li>I can calculate the electric and magnetic fields for a UPW.</li>
  <li>I can articulate the concept of polarization and determine the polarization for various UPWs.</li>
</ol>

:::{depth}
Lessons 35 and 36 reduced Maxwell's equations in a source-free region to the
wave equation for the electric field and solved it. Today we take the simplest
solution, the **uniform plane wave**, and work out everything about it: which
way its fields point, how the magnetic field follows from the electric field,
and the ratio of their magnitudes, the **intrinsic impedance** $\eta$. The
second half of the lesson follows the tip of the electric field vector through
one period at a fixed point. The path it traces, a line, a circle, or an
ellipse, is the wave's **polarization**, and an antenna receives a wave well
only when its own polarization matches.
:::
::::

::::{frame} Where We Were
:::{present}
| Lessons 35 and 36, lossless and source-free | |
| :-- | :-- |
| Faraday's law | $\nabla\times\widetilde{\mathbf{E}} = -j\omega\mu\ \widetilde{\mathbf{H}}$ |
| Ampere–Maxwell law | $\nabla\times\widetilde{\mathbf{H}} = j\omega\epsilon\ \widetilde{\mathbf{E}}$ |
| A field along $\hat{\mathbf{x}}$ that varies along $z$ | $\widetilde{E}_x = E_0^+ e^{-j\beta z} + E_0^- e^{+j\beta z}$ |
| Phase constant | $\beta = \omega\sqrt{\mu\epsilon}$ |
:::

Lesson 35 wrote Faraday's law and the Ampere–Maxwell law in phasor form for a region with
no charge, no current, and no loss, and combined them into the vector wave
equation, the Helmholtz equation for $\widetilde{\mathbf{E}}$. The same steps
give the same equation for $\widetilde{\mathbf{H}}$. Lesson 36 solved it and
extended the solution to a lossy medium, where $j\beta$ becomes
$\gamma = \alpha + j\beta$ and the wave decays. Today we stay in a lossless
medium, with real $\mu$ and $\epsilon$, and the phasor convention of Lesson 2:
a field $\mathbf{E}(t) = \text{Re}\left[\widetilde{\mathbf{E}}\ e^{j\omega t}\right]$.
::::

::::{frame} Plane Wavefronts
:class: figure-first

:::{present}
<img src="../../viz/img/L37-wavefronts.svg"
     alt="Circular wavefronts spreading from a small source, with a small square patch far from the source; an enlarged view of the patch shows the fronts there are nearly straight and parallel, with the direction of travel k-hat perpendicular to them"
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **wavefront** is a surface of constant phase. A small source radiates $\class{q2}{\text{fronts}}$ that are spheres.
:::
:::{step} Far from the source, a small $\class{q1}{\text{patch}}$ of a front is nearly flat. A wave with flat fronts is a **plane wave**.
:::
:::{step} If the field is the same all over each front, the wave is **uniform**. It travels along $\hat{\mathbf{k}}$, perpendicular to the fronts.
:class: result
:::

A **wavefront** is a surface on which the field has the same phase. A small
source radiates **spherical** wavefronts, and a long line source radiates
**cylindrical** ones. Far from the source, the radius of a spherical front is
so large that over the region we care about, the size of an antenna or a
window, the front is nearly flat. The figure draws the fronts in teal and
one such patch in purple, and enlarges the patch on the right.
A wave with flat fronts is a **plane wave**. If, in addition, the magnitude
and phase of the field are the same at every point of each front, the wave is
a **uniform plane wave**. The direction of travel, the unit vector
$\hat{\mathbf{k}}$, is perpendicular to the fronts. A real wave is never
exactly uniform, but the uniform plane wave describes the field near any
receiver that is many wavelengths from the transmitter, and it is the wave
Lessons 38 through 40 send into a boundary.
::::

::::{frame} The Fields Are Transverse
:class: chain

:::{step} We point $z$ along the direction of travel. The fronts are planes of constant $z$, so nothing varies with $x$ or $y$.
$$\frac{\partial}{\partial x} = \frac{\partial}{\partial y} = 0$$
:::
:::{step} A changing electric field creates a magnetic field that curls around it. The $z$ component of that curl holds only $x$ and $y$ derivatives.
$$\hat{\mathbf{z}}\cdot\left(\nabla\times\widetilde{\mathbf{H}}\right) = \frac{\partial\widetilde{H}_y}{\partial x} - \frac{\partial\widetilde{H}_x}{\partial y} = j\omega\epsilon\ \widetilde{E}_z$$
:::
:::{step} Both derivatives are zero, so the electric field has no component along the direction of travel.
$$0 = j\omega\epsilon\ \widetilde{E}_z \quad\Longrightarrow\quad \widetilde{E}_z = 0$$
:::
:::{step} The $z$ component of Faraday's law gives the same result for the magnetic field.
:class: result
$$\widetilde{H}_z = 0$$
:::
:::{takeaway}
Both fields lie in the plane of the wavefront: a uniform plane wave is **transverse**.
:::

We point $z$ along the direction of travel, so the wavefronts are planes of
constant $z$ and every derivative with respect to $x$ or $y$ is zero. The $z$
component of the Ampere–Maxwell law contains only $x$ and $y$ derivatives of
$\widetilde{\mathbf{H}}$, so its left side vanishes and $\widetilde{E}_z = 0$.
The $z$ component of Faraday's law gives $\widetilde{H}_z = 0$ in the same
way. Both fields lie in the plane of the wavefront: a uniform plane wave is
**transverse**. What remains is the one-dimensional problem Lesson 36 solved,

$$\widetilde{E}_x(z) = E_0^+\ e^{-j\beta z} + E_0^-\ e^{+j\beta z}$$

a forward and a backward wave with $v_p = \omega/\beta = 1/\sqrt{\mu\epsilon}$
and $\lambda = 2\pi/\beta$. Today we keep both waves and find the magnetic
field that goes with each.
::::

::::{frame} H from Faraday's Law
:class: math-under

:::{present}
<img src="../../viz/img/L37-two-waves.svg"
     alt="Two sets of three arrows on x, y, z axes. For the wave toward plus z, E points along x, H points along plus y, and the direction of travel k-hat points along plus z. For the wave toward minus z, E still points along x, H points along minus y, and k-hat points along minus z."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A changing magnetic field creates an electric field that curls around it, so the curl of $\class{q2}{\widetilde{\mathbf{E}}}$ gives $\class{q1}{\widetilde{\mathbf{H}}}$.
:::
:::{step} With $\class{q2}{\widetilde{\mathbf{E}}}$ along $\hat{\mathbf{x}}$ and changing only along $z$, the curl has only a $\hat{\mathbf{y}}$ component.
$$\nabla\times\class{q2}{\widetilde{\mathbf{E}}} = \hat{\mathbf{y}}\ \frac{d\widetilde{E}_x}{dz} = -j\omega\mu\ \class{q1}{\widetilde{\mathbf{H}}}$$
:::
:::{step} Differentiating the forward and backward waves brings down $-j\beta$ and $+j\beta$, and dividing by $-j\omega\mu$ gives $\class{q1}{\widetilde{\mathbf{H}}}$.
$$\class{q1}{\widetilde{\mathbf{H}}} = \hat{\mathbf{y}}\ \frac{\beta}{\omega\mu}\left(E_0^+ e^{-j\beta z} - E_0^- e^{+j\beta z}\right)$$
:::
:::{step} $\class{q1}{\widetilde{\mathbf{H}}}$ points along $\hat{\mathbf{y}}$, and the backward wave enters with a minus sign, as the backward current did in Lesson 5.
:class: result
:::
:::{takeaway}
In each wave, turning the right hand's fingers from $\mathbf{E}$ toward $\mathbf{H}$ points the thumb along the direction of travel.
:::

We take the electric field along $\hat{\mathbf{x}}$; a $\hat{\mathbf{y}}$
component behaves the same way and adds by superposition. The curl in
rectangular coordinates (Lesson 17) is

$$\begin{aligned} \nabla\times\widetilde{\mathbf{E}} = {} & \hat{\mathbf{x}}\left(\frac{\partial\widetilde{E}_z}{\partial y} - \frac{\partial\widetilde{E}_y}{\partial z}\right) \\ & + \hat{\mathbf{y}}\left(\frac{\partial\widetilde{E}_x}{\partial z} - \frac{\partial\widetilde{E}_z}{\partial x}\right) \\ & + \hat{\mathbf{z}}\left(\frac{\partial\widetilde{E}_y}{\partial x} - \frac{\partial\widetilde{E}_x}{\partial y}\right) \end{aligned}$$

With only $\widetilde{E}_x$, and no variation with $x$ or $y$, only the
$\hat{\mathbf{y}}$ term survives. Differentiating the two waves brings down
$-j\beta$ and $+j\beta$, and dividing Faraday's law by $-j\omega\mu$ gives the
magnetic field:

$$\begin{aligned} \nabla\times\widetilde{\mathbf{E}} &= \hat{\mathbf{y}}\ \frac{d\widetilde{E}_x}{dz} \\ &= -\hat{\mathbf{y}}\ j\beta E_0^+ e^{-j\beta z} + \hat{\mathbf{y}}\ j\beta E_0^- e^{+j\beta z} \\ &= -j\omega\mu\ \widetilde{\mathbf{H}} \\ \widetilde{\mathbf{H}} &= \hat{\mathbf{y}}\ \frac{\beta}{\omega\mu}\left(E_0^+ e^{-j\beta z} - E_0^- e^{+j\beta z}\right) \end{aligned}$$

The magnetic field points along $\hat{\mathbf{y}}$, perpendicular to both
$\widetilde{\mathbf{E}}$ and the direction of travel, and the backward wave
enters with a minus sign, as the backward current did on the line in
Lesson 5. The figure draws the result for each wave, with
$\widetilde{\mathbf{E}}$ in teal and $\widetilde{\mathbf{H}}$ in purple. In
the forward wave $\widetilde{\mathbf{H}}$ points along $+\hat{\mathbf{y}}$,
and in the backward wave it points along $-\hat{\mathbf{y}}$. In both, when
we point the fingers of the right hand along $\mathbf{E}$ and curl them toward
$\mathbf{H}$, the thumb points along the direction of travel.
::::

::::{frame} Intrinsic Impedance
:class: chain

:::{step} The forward wave's magnetic field has amplitude $H_0^+ = \beta E_0^+/\omega\mu$. The ratio of the two amplitudes is the **intrinsic impedance**, in ohms.
$$\eta = \frac{E_0^+}{H_0^+} = \frac{\omega\mu}{\beta}$$
:::
:::{step} Substituting $\beta = \omega\sqrt{\mu\epsilon}$ leaves only the constants of the medium.
$$\eta = \frac{\omega\mu}{\omega\sqrt{\mu\epsilon}} = \sqrt{\frac{\mu}{\epsilon}}$$
:::
:::{step} Free space has $\eta_0$, close to $120\pi\ \Omega$. A dielectric with $\mu = \mu_0$ lowers it by $\sqrt{\epsilon_r}$: polyethylene, with $\epsilon_r = 2.25$, has $\eta = 251\ \Omega$.
:class: result
$$\eta_0 = \sqrt{\frac{\mu_0}{\epsilon_0}} = 376.7\ \Omega, \qquad \eta = \frac{\eta_0}{\sqrt{\epsilon_r}}$$
:::
:::{takeaway}
$\eta$ is to the fields what $Z_0$ is to a line: each backward wave enters the magnetic field, or the current, with a minus sign.
:::

The ratio of the electric to the magnetic field in the forward wave is the
**intrinsic impedance** of the medium, in ohms. This derives the wave
impedance Lesson 6 quoted and Lesson 30 used. It plays the role $Z_0$ plays on
a line: the magnetic field and the line current

$$\begin{aligned} \widetilde{\mathbf{H}} &= \hat{\mathbf{y}}\ \frac{E_0^+e^{-j\beta z} - E_0^-e^{+j\beta z}}{\eta} \\ \widetilde{I} &= \frac{V_0^+e^{-j\beta z} - V_0^-e^{+j\beta z}}{Z_0} \end{aligned}$$

match term for term, the second from Lesson 5. In free space
$\eta_0 = 376.7\ \Omega$, often rounded to $377\ \Omega$ or written
$120\pi\ \Omega$. In polyethylene, with $\epsilon_r = 2.25$,
$\eta = 251\ \Omega$, the $\eta$ in Lesson 30's
$Z_0 = (\eta/2\pi)\ln(b/a)$ for RG-58.

In a lossy medium the same steps run with $e^{-\gamma z}$ in place of
$e^{-j\beta z}$. The derivative brings down $-\gamma$, Faraday's law gives
$\widetilde{H}_y = \gamma E_0^+ e^{-\gamma z}/(j\omega\mu)$, and with Lesson 36's
$\gamma^2 = j\omega\mu(\sigma + j\omega\epsilon)$,

$$\eta = \frac{j\omega\mu}{\gamma} = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\epsilon}}$$

which is complex: the magnetic field lags the electric field. With
$\sigma = 0$ it reduces to $\sqrt{\mu/\epsilon}$.
::::

::::{frame} E, H, and the Direction of Travel
:class: math-under

:::{present}
<img src="../../viz/img/L37-fields.svg"
     alt="A snapshot of a plane wave traveling along z: the electric field E oscillates along x, the magnetic field H oscillates along y in phase with it, and the arrow k-hat points along z, with one wavelength marked"
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The forward wave has $\class{q2}{\mathbf{E}}$ along $\hat{\mathbf{x}}$, $\class{q1}{\mathbf{H}}$ along $\hat{\mathbf{y}}$, and $\hat{\mathbf{k}} = \hat{\mathbf{z}}$. Since $\hat{\mathbf{z}}\times\hat{\mathbf{x}} = \hat{\mathbf{y}}$, one rule gives $\class{q1}{\mathbf{H}}$.
$$\class{q1}{\widetilde{\mathbf{H}}} = \frac{1}{\eta}\ \hat{\mathbf{k}}\times\class{q2}{\widetilde{\mathbf{E}}}$$
:::
:::{step} The rule holds for any direction of travel, because we could have named any axis $z$. Crossing it with $\hat{\mathbf{k}}$ gives the reverse.
$$\class{q2}{\widetilde{\mathbf{E}}} = -\eta\ \hat{\mathbf{k}}\times\class{q1}{\widetilde{\mathbf{H}}}$$
:::
:::{step} Point the right hand's fingers along $\class{q2}{\mathbf{E}}$ and curl them toward $\class{q1}{\mathbf{H}}$: the thumb points along $\hat{\mathbf{k}}$.
:::
:::{step} In a lossless medium $\eta$ is real, so $\class{q2}{\mathbf{E}}$ and $\class{q1}{\mathbf{H}}$ are in phase: they peak at the same points.
:class: result
:::

The forward wave has $\widetilde{\mathbf{E}}$ along $\hat{\mathbf{x}}$,
$\widetilde{\mathbf{H}}$ along $\hat{\mathbf{y}}$, and
$\hat{\mathbf{k}} = \hat{\mathbf{z}}$, and $\hat{\mathbf{z}}\times\hat{\mathbf{x}} = \hat{\mathbf{y}}$,
so $\widetilde{\mathbf{H}} = (1/\eta)\ \hat{\mathbf{k}}\times\widetilde{\mathbf{E}}$.
The backward wave checks the rule: with $\hat{\mathbf{k}} = -\hat{\mathbf{z}}$,
$(1/\eta)(-\hat{\mathbf{z}}\times\hat{\mathbf{x}})\ E_0^- = -\hat{\mathbf{y}}\ E_0^-/\eta$,
the minus sign of the previous frame. The rule holds for any direction of
travel, because we could have chosen any axis as $z$. Crossing both sides with
$\hat{\mathbf{k}}$ and using the identity

$$\hat{\mathbf{k}}\times\left(\hat{\mathbf{k}}\times\widetilde{\mathbf{E}}\right) = \hat{\mathbf{k}}\left(\hat{\mathbf{k}}\cdot\widetilde{\mathbf{E}}\right) - \widetilde{\mathbf{E}}$$

with $\hat{\mathbf{k}}\cdot\widetilde{\mathbf{E}} = 0$ for a transverse wave,
gives the second form. Three facts follow: $\mathbf{E}$, $\mathbf{H}$, and
$\hat{\mathbf{k}}$ are mutually perpendicular; $\mathbf{E}\times\mathbf{H}$
points along $\hat{\mathbf{k}}$; and in a lossless medium $\mathbf{E}$ and
$\mathbf{H}$ are in phase, so they reach their peaks at the same points, as
the figure shows, with $\mathbf{E}$ in teal and $\mathbf{H}$ in purple. The
right hand gives the direction: with the fingers along $\mathbf{E}$, curling
toward $\mathbf{H}$, the thumb points along $\hat{\mathbf{k}}$. Lesson 38 derives $\mathbf{E}\times\mathbf{H}$ as the power
per unit area the wave carries.
::::

::::{frame} Worked Example: A Wave in Polyethylene
:::{present}
<img src="../../viz/img/L37-ex-plus.svg"
     alt="Three arrows on x, y, z axes: E points along x, the direction of travel k-hat points along plus z, and H points along plus y."
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A 1 GHz wave travels along $+z$ in polyethylene, with $\epsilon_r = 2.25$ and $\mu = \mu_0$.
$$\class{q2}{\mathbf{E}} = \hat{\mathbf{x}}\ 10\cos\left(2\pi\times10^9\ t - \beta z\right)\ \text{V/m}$$
:::
:::{step} The phase constant is $\omega\sqrt{\epsilon_r}/c$, so the wavelength $2\pi/\beta$ is $0.200$ m.
$$\beta = \frac{2\pi\times10^9\times1.5}{3.00\times10^8} = 31.4\ \text{rad/m}$$
:::
:::{step} The intrinsic impedance is $\eta = 376.7/1.5 = 251\ \Omega$, and $\hat{\mathbf{z}}\times\hat{\mathbf{x}} = \hat{\mathbf{y}}$ puts $\class{q1}{\mathbf{H}}$ along $\hat{\mathbf{y}}$.
:::
:::{step} $\class{q1}{\mathbf{H}}$ has the same phase as $\class{q2}{\mathbf{E}}$, with an amplitude of $10/251$ A/m.
:class: result
$$\class{q1}{\mathbf{H}} = \hat{\mathbf{y}}\ 39.8\cos\left(2\pi\times10^9\ t - 31.4z\right)\ \text{mA/m}$$
:::
:::{takeaway}
A 10 V/m field, which is strong for a received signal, comes with only 40 mA/m, because $\eta$ is hundreds of ohms.
:::

:::{admonition} Worked example — the fields of a 1 GHz wave in polyethylene
:class: tip
A 1 GHz uniform plane wave travels along $+z$ in polyethylene, the dielectric
of RG-58, with $\epsilon_r = 2.25$ and $\mu = \mu_0$. Its electric field is
$\mathbf{E} = \hat{\mathbf{x}}\ 10\cos(2\pi\times10^9\ t - \beta z)$ V/m. The
phase constant is

$$\begin{aligned} \beta &= \omega\sqrt{\mu_0\epsilon_0\epsilon_r} = \frac{\omega\sqrt{\epsilon_r}}{c} \\ &= \frac{2\pi\times10^9\times1.5}{3.00\times10^8} = 31.4\ \text{rad/m} \end{aligned}$$

so $\lambda = 2\pi/\beta = 0.200$ m and $v_p = \omega/\beta = 2.00\times10^8$ m/s,
two-thirds of the free-space values. The intrinsic impedance is
$\eta = 376.7/1.5 = 251\ \Omega$. With
$\hat{\mathbf{k}} = \hat{\mathbf{z}}$, the magnetic field is
$(1/\eta)\ \hat{\mathbf{z}}\times\hat{\mathbf{x}}\ 10 = \hat{\mathbf{y}}\ 10/251$, so

$$\mathbf{H} = \hat{\mathbf{y}}\ 39.8\cos\left(2\pi\times10^9\ t - 31.4z\right)$$

in milliamperes per meter. The figure draws the three directions, with
$\mathbf{E}$ in teal and $\mathbf{H}$ in purple.

The magnetic field is small in amperes per meter because $\eta$ is large: a
10 V/m field, which is strong for a received signal, comes with only 40 mA/m.
:::
::::

::::{frame} Worked Example: A Wave Traveling Along −z
:::{present}
<img src="../../viz/img/L37-ex-minus.svg"
     alt="Three arrows on x, y, z axes: E points along y, the direction of travel k-hat points along minus z, and H points along plus x."
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} This wave is in free space. Its phase $\omega t + \beta z$ stays constant as $z$ decreases, so it travels along $-z$.
$$\class{q2}{\mathbf{E}} = \hat{\mathbf{y}}\ 5\cos\left(6\pi\times10^8\ t + \beta z\right)\ \text{V/m}$$
:::
:::{step} It is a 300 MHz wave, so $\beta = \omega/c$ and $\lambda = 1.00$ m.
$$\beta = \frac{6\pi\times10^8}{3.00\times10^8} = 6.28\ \text{rad/m}$$
:::
:::{step} With $\hat{\mathbf{k}} = -\hat{\mathbf{z}}$, the cross product puts $\class{q1}{\mathbf{H}}$ along $+\hat{\mathbf{x}}$.
$$\hat{\mathbf{k}}\times\hat{\mathbf{y}} = -\hat{\mathbf{z}}\times\hat{\mathbf{y}} = \hat{\mathbf{x}}$$
:::
:::{step} The amplitude is $5/376.7$ A/m.
:class: result
$$\class{q1}{\mathbf{H}} = \hat{\mathbf{x}}\ 13.3\cos\left(6\pi\times10^8\ t + 6.28z\right)\ \text{mA/m}$$
:::
:::{takeaway}
As a check, turning the right hand's fingers from $\mathbf{E}$ toward $\mathbf{H}$ points the thumb along $-\hat{\mathbf{z}}$. $\mathbf{H}$ along $-\hat{\mathbf{x}}$ belongs to a wave along $+z$.
:::

:::{admonition} Worked example — the magnetic field of a backward wave
:class: tip
The phase $\omega t + \beta z$ stays constant when $z$ decreases as $t$
increases, so this 300 MHz wave travels along $-z$ and
$\hat{\mathbf{k}} = -\hat{\mathbf{z}}$. In free space
$\beta = \omega/c = 6.28$ rad/m and $\lambda = 1.00$ m. The cross product is
$-\hat{\mathbf{z}}\times\hat{\mathbf{y}} = \hat{\mathbf{x}}$, and
$5/376.7 = 13.3$ mA/m, so

$$\mathbf{H} = \hat{\mathbf{x}}\ 13.3\cos\left(6\pi\times10^8\ t + 6.28z\right)$$

in milliamperes per meter.

As a check, $\mathbf{E}\times\mathbf{H}$ points along
$\hat{\mathbf{y}}\times\hat{\mathbf{x}} = -\hat{\mathbf{z}}$, the direction of
travel. The figure draws the three vectors, with $\mathbf{E}$ in teal and
$\mathbf{H}$ in purple: curling the fingers of the right hand from
$\mathbf{E}$ toward $\mathbf{H}$ points the thumb along $-\hat{\mathbf{z}}$. Taking $\mathbf{H}$ along $-\hat{\mathbf{x}}$, the answer for a wave
along $+z$, is the most common error in this kind of problem.
:::
::::

::::{frame} Polarization
:class: math-under

:::{present}
<img src="../../viz/img/L37-components.svg"
     alt="The x-y plane with the wave coming out of the page. An arrow E x along the x axis and an arrow E y along the y axis add to the arrow E, whose tip lies on a faint closed path around the origin."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A wave along $+z$ can have an $\class{q1}{x\ \text{component}}$ and a $\class{q2}{y\ \text{component}}$, each with its own amplitude and phase.
:::
:::{step} Only the phase difference $\Delta\phi = \phi_y - \phi_x$ matters, because a common phase only shifts the origin of time.
$$\widetilde{\mathbf{E}} = \left(\class{q1}{\hat{\mathbf{x}}\ E_{x0}} + \class{q2}{\hat{\mathbf{y}}\ E_{y0}\ e^{j\Delta\phi}}\right)e^{-j\beta z}$$
:::
:::{step} At $z = 0$ the two components are cosines in time, and their sum is $\mathbf{E}$.
$$\mathbf{E}(0,t) = \class{q1}{\hat{\mathbf{x}}\ E_{x0}\cos\omega t} + \class{q2}{\hat{\mathbf{y}}\ E_{y0}\cos\left(\omega t + \Delta\phi\right)}$$
:::
:::{step} The **polarization** is the path the tip of $\mathbf{E}$ traces at one fixed point as time passes.
:class: result
:::
:::{takeaway}
A receiving antenna responds only to the part of the field that matches its own polarization.
:::

A uniform plane wave along $+z$ can have both an $x$ and a $y$ component, each
with its own amplitude, $E_{x0} \ge 0$ and $E_{y0} \ge 0$, and its own phase. Only the difference of the two phases
matters, because a common phase only shifts the origin of time, so we factor
out the phase $\phi_x$ of the $x$ component and keep the phase difference
$\Delta\phi = \phi_y - \phi_x$. We write it $\Delta\phi$ because Lesson 36
used $\delta$ for the skin depth. The **polarization** of the wave is the path the
tip of $\mathbf{E}$ traces at one fixed point as time passes, viewed in the
plane of the wavefront. Every point on the $z$ axis traces the same path,
shifted in time, so we watch the plane $z = 0$. The figure looks at that
plane with the wave coming out of the page. It draws the $x$ component in
purple, the $y$ component in teal, their sum $\mathbf{E}$ in blue, and the
path of the tip as a faint curve.

Polarization matters in practice because a receiving antenna responds only to
the part of the incoming field that matches its own polarization. If
$\hat{\mathbf{e}}_w$ is the unit polarization vector of the wave, the phasor
$\widetilde{\mathbf{E}}$ divided by its length, and $\hat{\mathbf{e}}_a$ is
that of the antenna, the received voltage is proportional to

$$\left\vert \hat{\mathbf{e}}_a^{*}\cdot\hat{\mathbf{e}}_w \right\vert$$

An antenna along $\hat{\mathbf{y}}$ receives nothing from a wave along
$\hat{\mathbf{x}}$, because $\hat{\mathbf{y}}\cdot\hat{\mathbf{x}} = 0$.
ECE 444 develops this match for real antennas.
::::

::::{frame} The Tip Traces an Ellipse
:class: chain

:::{step} To find the path, we eliminate time. The $x$ component gives $\cos\omega t$.
$$\cos\omega t = \frac{E_x}{E_{x0}}$$
:::
:::{step} We expand the $y$ component with the angle-sum identity.
$$\frac{E_y}{E_{y0}} = \cos\omega t\cos\Delta\phi - \sin\omega t\sin\Delta\phi$$
:::
:::{step} We substitute $\cos\omega t$ and move that term to the left.
$$\frac{E_y}{E_{y0}} - \frac{E_x}{E_{x0}}\cos\Delta\phi = -\sin\omega t\sin\Delta\phi$$
:::
:::{step} We square both sides and replace $\sin^2\omega t$ with $1 - (E_x/E_{x0})^2$.
:class: result
$$\frac{E_x^2}{E_{x0}^2} - \frac{2E_xE_y}{E_{x0}E_{y0}}\cos\Delta\phi + \frac{E_y^2}{E_{y0}^2} = \sin^2\Delta\phi$$
:::
:::{takeaway}
The curve is quadratic and stays inside $\vert E_x\vert \le E_{x0}$ and $\vert E_y\vert \le E_{y0}$, so it is an **ellipse**.
:::

To find the path, we eliminate time. From the $x$ component,
$\cos\omega t = E_x/E_{x0}$. Expanding the $y$ component,

$$\begin{aligned} \frac{E_y}{E_{y0}} &= \cos\omega t\cos\Delta\phi \\ &\quad - \sin\omega t\sin\Delta\phi \\ \frac{E_y}{E_{y0}} - \frac{E_x}{E_{x0}}\cos\Delta\phi &= -\sin\omega t\sin\Delta\phi \end{aligned}$$

Squaring the left side gives three terms, and on the right
$\sin^2\omega t = 1 - (E_x/E_{x0})^2$:

$$\begin{aligned} &\left(\frac{E_y}{E_{y0}}\right)^2 - 2\ \frac{E_x}{E_{x0}}\ \frac{E_y}{E_{y0}}\cos\Delta\phi + \left(\frac{E_x}{E_{x0}}\right)^2\cos^2\Delta\phi \\ &\quad = \left[1 - \left(\frac{E_x}{E_{x0}}\right)^2\right]\sin^2\Delta\phi \end{aligned}$$

Moving the last term to the left combines $\cos^2\Delta\phi + \sin^2\Delta\phi = 1$
on $(E_x/E_{x0})^2$ and gives

$$\begin{aligned} &\left(\frac{E_x}{E_{x0}}\right)^2 - 2\ \frac{E_x}{E_{x0}}\ \frac{E_y}{E_{y0}}\cos\Delta\phi \\ &\quad + \left(\frac{E_y}{E_{y0}}\right)^2 = \sin^2\Delta\phi \end{aligned}$$

It is a quadratic curve that stays inside
$\vert E_x\vert \le E_{x0}$ and $\vert E_y\vert \le E_{y0}$, which makes it an
**ellipse**.
::::

::::{frame} Three Polarizations
:class: compare

:::{step} **Linear**: $\sin\Delta\phi = 0$, so $\Delta\phi$ is $0$ or $180°$. The right side is zero, and the tip moves along a line.
<img src="../../viz/img/L37-pol-linear.svg"
     alt="The x-y plane with the wave coming out of the page. The tip of E moves back and forth along a straight line through the origin at 45 degrees.">

$$\frac{E_y}{E_{y0}} = \pm\frac{E_x}{E_{x0}}$$
:::
:::{step} **Circular**: the amplitudes both equal $E_0$ and $\Delta\phi = \pm 90°$, so the middle term vanishes.
<img src="../../viz/img/L37-pol-circular.svg"
     alt="The tip of E traces a circle around the origin, with arrowheads showing the sense of rotation.">

$$E_x^2 + E_y^2 = E_0^2$$
:::
:::{step} **Elliptical**: every other case. The two amplitudes and $\Delta\phi$ set the shape and the tilt of the ellipse.
:class: result
<img src="../../viz/img/L37-pol-elliptical.svg"
     alt="The tip of E traces an ellipse tilted at minus 45 degrees, with arrowheads showing the sense of rotation.">
:::
:::{takeaway}
The **axial ratio**, the major axis over the minor axis, is 1 for a circle and infinite for a line.
:::

Two special cases follow directly from the equation of the ellipse:

- **Linear** polarization, when $\sin\Delta\phi = 0$ ($\Delta\phi = 0$ or $180°$):
  the right side is zero, and the equation factors into
  $\left(E_x/E_{x0} - E_y/E_{y0}\right)^2 = 0$ for $\Delta\phi = 0$, with a
  plus sign for $180°$. The tip moves back and forth along a line tilted at
  $+\arctan(E_{y0}/E_{x0})$ from the $x$ axis for $\Delta\phi = 0$ and at
  $-\arctan(E_{y0}/E_{x0})$ for $180°$.
  The wave $\mathbf{E} = \hat{\mathbf{x}}\ E_{x0}\cos(\omega t - \beta z)$
  (along $x$) and a wave with equal components and $\Delta\phi = 0$ (at $45°$)
  are both linear. A wave with only one component is always linear.
- **Circular** polarization, when $E_{x0} = E_{y0} = E_0$ and
  $\cos\Delta\phi = 0$ ($\Delta\phi = \pm 90°$): the equation becomes
  $E_x^2 + E_y^2 = E_0^2$, a circle of radius $E_0$.

Every other case is **elliptical**. Each panel draws the path of the tip, in
blue, for a wave coming out of the page: a linear wave with equal components
and $\Delta\phi = 0$, a circular wave, and an elliptical wave with equal
amplitudes and $\Delta\phi = 135°$. The **axial ratio** of the ellipse is the
length of its major axis divided by the length of its minor axis. A circle
has an axial ratio of 1, and a line has an infinite one.
::::

::::{frame} Handedness
:class: big-figure

:::{present}
<img src="../../viz/img/L37-handedness.svg"
     alt="Two circles in the x-y plane with the wave coming out of the page. On the right-hand circle the tip starts on the x axis at t equals 0 and is on the positive y axis at T over 4, turning counterclockwise. On the left-hand circle it is on the negative y axis at T over 4, turning clockwise"
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} **Handedness** is the way the tip turns. Point the right thumb along $\hat{\mathbf{k}}$, the direction of travel.
:::
:::{step} If the fingers curl the way $\mathbf{E}$ turns in time, the wave is **right-hand**; otherwise it is **left-hand**.
:::
:::{step} Both waves here come out of the page, so right-hand is counterclockwise as drawn.
:::
:::{step} This product is positive for counterclockwise rotation about $+\hat{\mathbf{z}}$. Along $+z$, $\sin\Delta\phi < 0$ is right-hand.
:class: result
$$\hat{\mathbf{z}}\cdot\left(\mathbf{E}\times\frac{d\mathbf{E}}{dt}\right) = -\omega E_{x0}E_{y0}\sin\Delta\phi$$
:::
:::{takeaway}
For a wave along $-z$ the thumb reverses, so the same rotation has the opposite name. Read the direction of travel first.
:::

The tip can trace a circle or an ellipse in either direction, and the
direction is the wave's **handedness**. This course uses the IEEE convention: point the
right thumb along the direction of travel $\hat{\mathbf{k}}$; if the fingers
curl the way $\mathbf{E}$ turns in time at a fixed point, the wave is
**right-hand** polarized, and otherwise it is **left-hand** polarized. For a
wave coming out of the page, toward the viewer, right-hand means
counterclockwise as the viewer sees it. The figure draws both cases for a
wave along $+z$, with the tip marked at $t = 0$ and at $T/4$. The cross product of $\mathbf{E}$ with
its rate of change points along the axis the tip turns about. With
$E_x = E_{x0}\cos\omega t$ and $E_y = E_{y0}\cos(\omega t + \Delta\phi)$,

$$\begin{aligned} &\hat{\mathbf{z}}\cdot\left(\mathbf{E}\times\frac{d\mathbf{E}}{dt}\right) \\ &= E_x\frac{dE_y}{dt} - E_y\frac{dE_x}{dt} \\ &= -\omega E_{x0}E_{y0}\left[\sin(\omega t + \Delta\phi)\cos\omega t \right. \\ &\qquad \left. - \cos(\omega t + \Delta\phi)\sin\omega t\right] \\ &= -\omega E_{x0}E_{y0}\sin\Delta\phi \end{aligned}$$

The result does not depend on time, so the tip turns the same way all period.
When it is positive, the tip turns counterclockwise about $+\hat{\mathbf{z}}$,
and a wave along $+z$ is right-hand. For a wave along $-z$ the thumb reverses,
and the same rotation is left-hand. Some optics texts use the opposite
convention, so always state which one you use.
::::

::::{frame} Circular Polarization
:class: math-under

:::{present}
<img src="../../viz/img/L37-circular.svg"
     alt="Left: the x-y plane with the wave coming out of the page. The field points along x at t equals 0 and along y at T over 4, and its tip turns counterclockwise around a circle. Right: E x and E y against time over one period; E x is a cosine and E y is a sine, which peaks a quarter period later."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} With equal amplitudes and $\Delta\phi = -90°$, $\class{q1}{E_x} = E_0\cos\omega t$ and $\class{q2}{E_y} = E_0\sin\omega t$: $\class{q2}{E_y}$ peaks a quarter period after $\class{q1}{E_x}$.
:::
:::{step} The tip turns from $x$ toward $y$, counterclockwise about $+z$. Along $+z$ that is right-hand, and $e^{-j90°} = -j$ gives the phasor.
$$\widetilde{\mathbf{E}}_R = E_0\left(\hat{\mathbf{x}} - j\hat{\mathbf{y}}\right)e^{-j\beta z}$$
:::
:::{step} With $\Delta\phi = +90°$, $\class{q2}{E_y}$ leads, the tip turns clockwise, and the wave is left-hand.
:class: result
$$\widetilde{\mathbf{E}}_L = E_0\left(\hat{\mathbf{x}} + j\hat{\mathbf{y}}\right)e^{-j\beta z}$$
:::
:::{takeaway}
GPS signals are right-hand circular. A right-hand antenna receives the whole signal, a left-hand antenna none of it, and a linear antenna half the power.
:::

With $E_{x0} = E_{y0} = E_0$ and $\Delta\phi = -90°$, the field at $z = 0$ is
$\hat{\mathbf{x}}\ E_0\cos\omega t + \hat{\mathbf{y}}\ E_0\sin\omega t$. At
$t = 0$ the tip is on the $x$ axis, and a quarter period later it is on the
$+y$ axis: it turns from $x$ toward $y$, counterclockwise about $+z$, and the
wave is right-hand circularly polarized. The phasor factor $e^{-j90°} = -j$
gives the compact form $\hat{\mathbf{x}} - j\hat{\mathbf{y}}$. The figure
draws this wave: on the left, the field at $t = 0$, when it is all $x$
component, in purple, and at $T/4$, when it is all $y$ component, in teal; on
the right, the two components against time, where $E_y$ peaks a quarter
period after $E_x$. The two waves

$$\begin{aligned} \mathbf{E}_3 &= \hat{\mathbf{x}}\ E_0\cos(\omega t - \beta z) \\ &\quad + \hat{\mathbf{y}}\ E_0\cos(\omega t - \beta z + 90°) \\ \mathbf{E}_4 &= \hat{\mathbf{x}}\ E_0\cos(\omega t - \beta z - 90°) \\ &\quad + \hat{\mathbf{y}}\ E_0\cos(\omega t - \beta z) \end{aligned}$$

both have $\Delta\phi = +90°$, so both are left-hand. At $z = 0$, $\mathbf{E}_3$
goes from $\hat{\mathbf{x}}\ E_0$ at $t = 0$ to $-\hat{\mathbf{y}}\ E_0$ at
$T/4$, and $\mathbf{E}_4$ from $\hat{\mathbf{y}}\ E_0$ to
$\hat{\mathbf{x}}\ E_0$: both turn clockwise about $+z$.

Satellite navigation signals, including GPS, are right-hand circularly
polarized, and the match from the Polarization frame shows how much of that
signal a receiver of each handedness collects. With
$\hat{\mathbf{e}}_R = (\hat{\mathbf{x}} - j\hat{\mathbf{y}})/\sqrt{2}$ and
$\hat{\mathbf{e}}_L = (\hat{\mathbf{x}} + j\hat{\mathbf{y}})/\sqrt{2}$,

$$\begin{aligned} \hat{\mathbf{e}}_R^{*}\cdot\hat{\mathbf{e}}_R &= \frac{(\hat{\mathbf{x}} + j\hat{\mathbf{y}})\cdot(\hat{\mathbf{x}} - j\hat{\mathbf{y}})}{2} = 1 \\ \hat{\mathbf{e}}_L^{*}\cdot\hat{\mathbf{e}}_R &= \frac{(\hat{\mathbf{x}} - j\hat{\mathbf{y}})\cdot(\hat{\mathbf{x}} - j\hat{\mathbf{y}})}{2} = 0 \\ \hat{\mathbf{x}}\cdot\hat{\mathbf{e}}_R &= \frac{1}{\sqrt{2}} \end{aligned}$$

A right-hand antenna receives the whole signal, an ideal left-hand antenna
receives none of it, and a linear antenna receives $1/\sqrt{2}$ of the
voltage, half the power, from either handedness.
::::

::::{frame} Worked Example: An Elliptical Wave
:class: big-figure

:::{present}
<img src="../../viz/img/L37-ellipse.svg"
     alt="The ellipse traced by the tip of E for the example, with its long axis along the line y equals minus x. Points mark t equals 0 at (0, 0.71), T/4 at (1, minus 0.71), T/2 at (0, minus 0.71), and 3T/4 at (minus 1, 0.71). Arrows show the tip moving clockwise. Dashed lines mark the semi-major axis, 1.31, along y equals minus x, and the semi-minor axis, 0.54, along y equals x"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} This wave travels along $+z$. Both amplitudes are 1, and $\Delta\phi = 45° - (-90°) = 135°$.
$$\begin{aligned} \mathbf{E} = {} & \hat{\mathbf{x}}\cos\left(\omega t - \beta z - 90°\right) \\ & + \hat{\mathbf{y}}\cos\left(\omega t - \beta z + 45°\right) \end{aligned}$$
:::
:::{step} Neither $\sin\Delta\phi$ nor $\cos\Delta\phi$ is zero, so the path is an ellipse.
:::
:::{step} At $z = 0$ the tip passes $(0, 0.71)$, $(1, -0.71)$, $(0, -0.71)$, and $(-1, 0.71)$, a quarter period apart: clockwise about $+z$.
:::
:::{step} $\sin 135° > 0$ for travel along $+z$, so the wave is **left-hand elliptical**. Its semi-axes are $1.31$ and $0.54$, an axial ratio of $2.41$.
:class: result
:::

| $t$ | $0$ | $T/4$ | $T/2$ | $3T/4$ |
| :-- | :-: | :-: | :-: | :-: |
| $(E_x, E_y)$ | $(0, 0.71)$ | $(1, -0.71)$ | $(0, -0.71)$ | $(-1, 0.71)$ |

The wave is
$\mathbf{E} = \hat{\mathbf{x}}\cos\left(\omega t - \beta z - 90°\right) + \hat{\mathbf{y}}\cos\left(\omega t - \beta z + 45°\right)$,
and the table gives its field at $z = 0$ at four instants. Both amplitudes
are 1. The phase difference is
$\Delta\phi = 45° - (-90°) = 135°$. Since $\sin\Delta\phi \neq 0$ and
$\cos\Delta\phi \neq 0$, the path is an ellipse, and $\sin 135° > 0$ makes the
wave left-hand for travel along $+z$: the table shows the tip moving clockwise
about $+z$. With equal amplitudes the ellipse equation,

$$E_x^2 - 2E_xE_y\cos\Delta\phi + E_y^2 = \sin^2\Delta\phi$$

does not change when we swap $E_x$ and $E_y$, so the axes of the ellipse lie
along the lines $y = x$ and $y = -x$. On the line $y = -x$, with $E_y = -E_x$,

$$\begin{aligned} E_x^2\left(2 + 2\cos\Delta\phi\right) &= \sin^2\Delta\phi \\ \vert\mathbf{E}\vert^2 = 2E_x^2 &= \frac{\sin^2\Delta\phi}{1 + \cos\Delta\phi} \\ &= 1 - \cos\Delta\phi = 1.71 \end{aligned}$$

and on $y = x$ the same steps give $\vert\mathbf{E}\vert^2 = 1 + \cos\Delta\phi = 0.29$.
The major axis is along $y = -x$, at $-45°$, with half-length $1.31$; the
minor half-length is $0.54$; and the **axial ratio**, major over minor, is
$1.31/0.54 = 2.41$. The figure plots the four points of the table, the sense
of rotation, and the two semi-axes as dashed lines.
::::

::::{frame} Explore: Polarization
:class: viz-frame

:::{present}
<iframe src="../../viz/polarization.html"
        width="100%" height="485"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Path of the tip of the electric field of a plane wave, set by the two amplitudes and their phase difference"
        data-autosize>
</iframe>
:::

The widget plots the field at $z = 0$ for the amplitudes $E_{x0}$ and $E_{y0}$
and the phase difference $\Delta\phi$ you set. The left panel shows
$\mathbf{E}$, its two components, the full path of its tip, and the part of
the path traced in the last quarter period; the right panel shows $E_x$, in
purple, and $E_y$, in teal, against time over one period. The readouts give the polarization, the
handedness by the IEEE convention, the axial ratio, and the tilt of the major
axis from the $x$ axis. It opens on right-hand circular polarization. Set
$\Delta\phi = 135°$ to see the elliptical example. The widget sets
$\phi_x = 0$, where the example has $\phi_x = -90°$, so the widget's clock
starts a quarter period after the table's: its $t = 0$ point, $(1, -0.71)$, is
the table's $T/4$ point. Then slide $\Delta\phi$ through zero: the ellipse collapses to a line and reopens with the opposite
handedness. The **Wave along −z** switch reverses the direction of travel and
the handedness, with the same path.
::::

::::{frame} Worked Example: A Circular Wave Along −z
:::{present}
<img src="../../viz/img/L37-ex-circular.svg"
     alt="The x-y plane with the wave going into the page. The field points along x at t equals 0 and along y at T over 4, so its tip turns counterclockwise around a circle. A dashed arc outside the circle shows the fingers of the right hand curling clockwise."
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The phase $\omega t + \beta z$ means this wave travels along $-z$: into the page, with $\hat{\mathbf{k}} = -\hat{\mathbf{z}}$.
$$\begin{aligned} \mathbf{E} = {} & \class{q1}{\hat{\mathbf{x}}\ 2\cos\left(\omega t + \beta z\right)} \\ & + \class{q2}{\hat{\mathbf{y}}\ 2\sin\left(\omega t + \beta z\right)}\ \ \text{V/m} \end{aligned}$$
:::
:::{step} Since $\sin\theta = \cos(\theta - 90°)$, the amplitudes are equal and $\Delta\phi = -90°$: the polarization is circular.
:::
:::{step} At $z = 0$ the field is $\class{q1}{\hat{\mathbf{x}}\ 2}$ at $t = 0$ and $\class{q2}{\hat{\mathbf{y}}\ 2}$ at $T/4$. The tip turns counterclockwise as drawn.
:::
:::{step} The right thumb points into the page, so the fingers curl clockwise, opposite to the tip. The wave is **left-hand circular**.
:class: result
:::
:::{takeaway}
The phasor is $2\left(\hat{\mathbf{x}} - j\hat{\mathbf{y}}\right)e^{+j\beta z}$. The factor $\hat{\mathbf{x}} - j\hat{\mathbf{y}}$ means right-hand along $+z$ and left-hand along $-z$.
:::

:::{admonition} Worked example — the handedness of a backward wave
:class: tip
The wave is
$\mathbf{E} = \hat{\mathbf{x}}\ 2\cos\left(\omega t + \beta z\right) + \hat{\mathbf{y}}\ 2\sin\left(\omega t + \beta z\right)$ V/m.
The phase $\omega t + \beta z$ tells us the wave travels along $-z$. Writing
the sine as a cosine, $2\sin(\omega t + \beta z) = 2\cos(\omega t + \beta z - 90°)$,
so the amplitudes are equal and $\Delta\phi = -90°$: the polarization is circular.
At $z = 0$ the field is $\hat{\mathbf{x}}\ 2$ at $t = 0$ and $\hat{\mathbf{y}}\ 2$
at $T/4$, so the tip turns from $x$ toward $y$, counterclockwise about
$+\hat{\mathbf{z}}$. The wave travels along $-\hat{\mathbf{z}}$, so the right
thumb points along $-z$, and the right-hand fingers curl clockwise about
$+\hat{\mathbf{z}}$, opposite to the tip. The figure looks at the plane
$z = 0$ from the $+z$ side, so the wave goes into the page: the field is
purple at $t = 0$ and teal at $T/4$, the tip turns counterclockwise, and the
dashed arc shows the fingers curling clockwise. The wave is **left-hand
circularly polarized**. Its phasor is
$\widetilde{\mathbf{E}} = 2\left(\hat{\mathbf{x}} - j\hat{\mathbf{y}}\right)e^{+j\beta z}$:
the factor $\hat{\mathbf{x}} - j\hat{\mathbf{y}}$ that means right-hand for a
wave along $+z$ means left-hand here, so the direction of travel must always
be read first.
:::
::::

::::{frame} Example Problem: From H to E and Its Polarization
:::{present}
A 1.5 GHz wave in a dielectric with $\epsilon_r = 4$ and $\mu = \mu_0$ has

$$\widetilde{\mathbf{H}} = 20\left(\hat{\mathbf{x}} - j\hat{\mathbf{y}}\right)e^{-j\beta z}\ \ \text{mA/m}$$

Find $\beta$, $\eta$, $\widetilde{\mathbf{E}}$, and the polarization.
:::

:::{admonition} Example problem — solution
:class: tip
The phase factor $e^{-j\beta z}$ shows that the wave travels along $+z$, so
$\hat{\mathbf{k}} = \hat{\mathbf{z}}$. The phase constant, the intrinsic
impedance, and the wavelength are

$$\begin{aligned} \beta &= \frac{\omega\sqrt{\epsilon_r}}{c} = \frac{2\pi \times 1.5\times10^9 \times 2}{3.00\times10^8} = 62.8\ \text{rad/m} \\ \eta &= \frac{\eta_0}{\sqrt{\epsilon_r}} = \frac{376.7}{2} = 188.4\ \Omega \\ \lambda &= \frac{2\pi}{\beta} = 0.100\ \text{m} \end{aligned}$$

We find the electric field from the second form of this lesson's direction
rule, with $\hat{\mathbf{z}}\times\hat{\mathbf{x}} = \hat{\mathbf{y}}$ and
$\hat{\mathbf{z}}\times\hat{\mathbf{y}} = -\hat{\mathbf{x}}$:

$$\begin{aligned} \widetilde{\mathbf{E}} &= -\eta\ \hat{\mathbf{k}}\times\widetilde{\mathbf{H}} \\ &= -188.4 \times 0.020\ \hat{\mathbf{z}}\times\left(\hat{\mathbf{x}} - j\hat{\mathbf{y}}\right)e^{-j\beta z} \\ &= -3.77\left(\hat{\mathbf{y}} + j\hat{\mathbf{x}}\right)e^{-j\beta z} \\ &= 3.77\left(-j\hat{\mathbf{x}} - \hat{\mathbf{y}}\right)e^{-j62.8z}\ \ \text{V/m} \end{aligned}$$

The two components of $\widetilde{\mathbf{E}}$ have the same amplitude,
3.77 V/m. The $x$ component carries the factor $-j = e^{-j90^\circ}$, so
$\phi_x = -90^\circ$, and the $y$ component carries the factor
$-1 = e^{j180^\circ}$, so $\phi_y = 180^\circ$. The phase difference is

$$\Delta\phi = \phi_y - \phi_x = 180^\circ - (-90^\circ) = 270^\circ$$

which is the same angle as $-90^\circ$. Equal amplitudes and
$\Delta\phi = -90^\circ$, for a wave along $+z$, make the wave **right-hand
circularly polarized**. Factoring $-j$ out of both components gives the same
result,

$$\widetilde{\mathbf{E}} = -j\ 3.77\left(\hat{\mathbf{x}} - j\hat{\mathbf{y}}\right)e^{-j\beta z}\ \ \text{V/m}$$

which is the right-hand form multiplied by a constant phase.

The magnetic field has the same factor $\hat{\mathbf{x}} - j\hat{\mathbf{y}}$,
so $\mathbf{H}$ turns the same way as $\mathbf{E}$. The two fields are still in
phase, as this lesson found for a lossless medium. The direction rule links $E_x$ to
$H_y$ and $E_y$ to $-H_x$, and each linked pair has the same phase: $E_x$ and
$H_y$ both carry the factor $-j$, and $E_y$ and $-H_x$ both carry the factor
$-1$. At every instant $\mathbf{H} = (1/\eta)\ \hat{\mathbf{k}}\times\mathbf{E}$,
so $\mathbf{H}$ points $90^\circ$ around from $\mathbf{E}$, from $x$ toward
$y$, and the two vectors rotate together.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Uniform plane wave | Same field over each flat wavefront | $\widetilde{E}_z = \widetilde{H}_z = 0$: transverse |
| Forward wave | $\widetilde{\mathbf{E}} = \hat{\mathbf{x}}\ E_0^+ e^{-j\beta z}$ | $\beta = \omega\sqrt{\mu\epsilon}$, $v_p = 1/\sqrt{\mu\epsilon}$ |
| Intrinsic impedance | $E_0^+/H_0^+$ | $\eta = \sqrt{\mu/\epsilon}$; $\eta_0 = 376.7\ \Omega$; lossy: $j\omega\mu/\gamma$ |
| Field directions | $\mathbf{E} \perp \mathbf{H} \perp \hat{\mathbf{k}}$ | $\widetilde{\mathbf{H}} = (1/\eta)\ \hat{\mathbf{k}}\times\widetilde{\mathbf{E}}$ |
| Polarization | Path of the tip of $\mathbf{E}$ at a fixed point | Ellipse, set by $E_{x0}$, $E_{y0}$, $\Delta\phi = \phi_y - \phi_x$ |
| Linear | $\sin\Delta\phi = 0$ | Tilt $\pm\arctan(E_{y0}/E_{x0})$ |
| Circular | $E_{x0} = E_{y0}$, $\Delta\phi = \pm 90°$ | Along $+z$: $\hat{\mathbf{x}} - j\hat{\mathbf{y}}$ right-hand, $\hat{\mathbf{x}} + j\hat{\mathbf{y}}$ left-hand |
| Handedness (IEEE) | Right thumb along $\hat{\mathbf{k}}$, fingers with the rotation | Along $+z$: $\sin\Delta\phi < 0$ right-hand; reversed along $-z$ |
| Axial ratio | Major over minor axis | 1 for circular, infinite for linear |
| Polarization match | Received voltage $\propto \vert\hat{\mathbf{e}}_a^{*}\cdot\hat{\mathbf{e}}_w\vert$ | Cross-polarized: 0; linear antenna, circular wave: $1/\sqrt{2}$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L37_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L37_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 38**: a plane wave meets a boundary head-on, and $\eta_1$ and $\eta_2$ set the reflected and transmitted waves.
- **Lessons 39–40**: the same boundary at an angle, where polarization decides the result.
:::

Today we found that a uniform plane wave carries perpendicular electric and
magnetic fields, in the ratio $\eta$, along a direction perpendicular to
both, and that the path of its electric field sets its polarization. Lesson 38
sends this wave into a boundary between two media at normal incidence. The
boundary conditions of Lessons 24 and 31 then give a reflection coefficient
built from $\eta_1$ and $\eta_2$ the way Lesson 6 built $\Gamma$ from $Z_0$
and $Z_L$. Lessons 39 and 40 tilt the wave, and there the two linear
polarizations, with $\mathbf{E}$ in the plane of incidence or perpendicular
to it, reflect differently.

Before Lesson 38, read sections 5.6 and 5.7 of Ellingson, *Electromagnetics*,
Vol. 2.
::::
