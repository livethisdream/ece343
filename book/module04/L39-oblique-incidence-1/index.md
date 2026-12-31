---
frame_view: true
---

# L39 - Oblique Incidence I

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Oblique Incidence I</h1>

<div class="title-rule"></div>

Today we find where a plane wave goes, and how much of it reflects, when it meets a boundary at an angle.

Module 4: Dynamic Fields · Lesson 39

<div class="title-hero"><img src="../../viz/img/L39-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '9'; counter-reset: lo 4">
  <li>I can determine the reflection and transmission of UPW at a boundary for Transverse Electric (TE) and Transverse Magnetic (TM) waves, using boundary conditions.</li>
</ol>

:::{depth}
Lesson 38 sent a uniform plane wave straight at a flat boundary and found the
reflection and transmission coefficients from the boundary conditions of
Lessons 24 and 31. Today the wave arrives at an angle. The same boundary
conditions now decide two things. They fix the directions of the reflected and
transmitted waves, which gives the law of reflection and Snell's law. They
also fix the amplitudes, but the answer depends on how the electric field is
oriented, so we split every wave into two cases. Today we work the
**transverse electric** (TE) case in full; Lesson 40 works the transverse
magnetic (TM) case and the two angles that make oblique incidence useful.
:::
::::

::::{frame} Where We Were
:::{present}
At a boundary with no surface current or charge, the tangential fields match:

$$\begin{aligned} \hat{\mathbf{n}}\times\left(\widetilde{\mathbf{E}}_1 - \widetilde{\mathbf{E}}_2\right) &= 0 \\ \hat{\mathbf{n}}\times\left(\widetilde{\mathbf{H}}_1 - \widetilde{\mathbf{H}}_2\right) &= 0 \end{aligned}$$

At normal incidence (Lesson 38):

$$\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}, \qquad \tau = 1 + \Gamma$$
:::

Lesson 24 showed that the tangential electric field is continuous across any
boundary, and Lesson 31 showed the same for the tangential magnetic field
when no surface current flows, which is the case at a boundary between two
dielectrics. As before, $\hat{\mathbf{n}}$ is the unit normal from medium 2
into medium 1. Lesson 37 found that a uniform plane wave in a lossless
material has its electric and magnetic fields perpendicular to each other and
to the direction of travel, with magnitudes in the ratio of the **intrinsic
impedance** $\eta = \sqrt{\mu/\epsilon}$, which it derived. Lesson 38 applied the two boundary
conditions to a wave that meets the boundary head-on. The **reflection
coefficient** $\Gamma$ is the ratio of the reflected electric field to the
incident one at the boundary, and the **transmission coefficient** $\tau$ is
the same ratio for the transmitted field. Both have the form of Lesson 6's
load reflection coefficient, with the intrinsic impedances in place of the
load and line impedances. Lesson 38 also derived, from Poynting's theorem,
the time-average power a plane wave carries per unit area,
$\vert E_0\vert^2/(2\eta)$ along its direction of travel; today we use it to
find how the power divides at an angle.
::::

::::{frame} A Wave at an Angle
:class: math-under

:::{present}
<img src="../../viz/img/L39-geometry.svg"
     alt="A flat boundary between medium 1 above and medium 2 below, with the normal drawn dashed; the incident ray arrives at angle theta i from the normal, the reflected ray leaves at theta r, and the transmitted ray continues into medium 2 at theta t, bent toward the normal; axes x along the boundary, z down into medium 2, and y out of the page"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The boundary is the plane $z = 0$, with medium 1 at $z < 0$. We measure every angle from the normal.
:::
:::{step} A plane wave that travels along the unit vector $\hat{\mathbf{k}}$ has the phase $\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}$, which is constant on planes perpendicular to $\hat{\mathbf{k}}$.
$$\widetilde{\mathbf{E}} = \mathbf{E}_0\ e^{-j\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}}$$
:::
:::{step} The incident direction and the normal define the **plane of incidence**. We choose the $x$ axis so that it is the $xz$ plane.
:class: result
$$\hat{\mathbf{k}}_i = \hat{\mathbf{x}}\sin\class{q1}{\theta_i} + \hat{\mathbf{z}}\cos\class{q1}{\theta_i}$$
:::
:::{takeaway}
The reflected and transmitted angles, $\theta_r$ and $\theta_t$, are unknowns for now. The boundary conditions set them.
:::

We put the boundary in the plane $z = 0$, with medium 1 at $z < 0$ and
medium 2 at $z > 0$, so $\hat{\mathbf{n}} = -\hat{\mathbf{z}}$. The figure
draws medium 1 on top, so $z$ points down the page and $y$ points out of it. A
plane wave that travels in the direction of the unit vector $\hat{\mathbf{k}}$
has the phase $\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}$ at the point
$\mathbf{r} = \hat{\mathbf{x}}x + \hat{\mathbf{y}}y + \hat{\mathbf{z}}z$. When
$\hat{\mathbf{k}} = \hat{\mathbf{z}}$ this is the familiar $\beta z$ of
Lesson 37; for any other direction, the surfaces of constant phase are still
planes perpendicular to $\hat{\mathbf{k}}$. Here $\beta = \omega\sqrt{\mu\epsilon}$
is the phase constant of the material the wave is in. We measure each angle
from the normal, and the figure marks the three angles in purple. The incident
direction and the normal together define the
**plane of incidence**; we choose the $x$ axis so that this is the $xz$ plane,
which makes the incident direction
$\hat{\mathbf{k}}_i = \hat{\mathbf{x}}\sin\theta_i + \hat{\mathbf{z}}\cos\theta_i$.
The reflected wave travels back into medium 1 with
$\hat{\mathbf{k}}_r = \hat{\mathbf{x}}\sin\theta_r - \hat{\mathbf{z}}\cos\theta_r$,
and the transmitted wave travels into medium 2 with
$\hat{\mathbf{k}}_t = \hat{\mathbf{x}}\sin\theta_t + \hat{\mathbf{z}}\cos\theta_t$.
The two new angles, $\theta_r$ and $\theta_t$, are unknowns for now; the
boundary conditions will set them.
::::

::::{frame} TE and TM
:class: compare

:::{step} In a **transverse electric** (TE) wave, $\class{q2}{\widetilde{\mathbf{E}}}$ points along $\hat{\mathbf{y}}$, out of the page, and $\class{q1}{\widetilde{\mathbf{H}}}$ lies in the plane of incidence.
<img src="../../viz/img/L39-te.svg"
     alt="The boundary and its three rays. On the incident ray the electric field points out of the page, drawn as a circle with a dot, and the magnetic field lies in the plane of the page, perpendicular to the ray, pointing down and to the left.">
:::
:::{step} In a **transverse magnetic** (TM) wave, $\class{q1}{\widetilde{\mathbf{H}}}$ points along $\hat{\mathbf{y}}$ and $\class{q2}{\widetilde{\mathbf{E}}}$ lies in the plane of incidence.
<img src="../../viz/img/L39-tm.svg"
     alt="The same boundary and rays. On the incident ray the magnetic field points out of the page, drawn as a circle with a dot, and the electric field lies in the plane of the page, perpendicular to the ray, pointing up and to the right.">
:::
:::{step} Any plane wave is the sum of a TE part and a TM part. The boundary conditions are linear, so we solve each separately.
:class: result
:::
:::{takeaway}
The two parts reflect by different amounts. Today we work the TE case, and Lesson 40 works the TM case.
:::

The electric field of a plane wave is perpendicular to $\hat{\mathbf{k}}$,
which leaves it two directions to point in. One is $\hat{\mathbf{y}}$,
perpendicular to the plane of incidence and therefore parallel to the
boundary. We call that wave **transverse electric**, because its electric
field is transverse to the plane of incidence. The other direction lies in
the plane of incidence; then the magnetic field points along $\hat{\mathbf{y}}$,
and we call the wave **transverse magnetic**. The two figures draw the
incident wave's electric field in teal and its magnetic field in purple; a
circle with a dot is a field that points out of the page. Any uniform plane
wave, whatever
its polarization in Lesson 37's sense, is the sum of a TE wave and a TM wave
with the same $\hat{\mathbf{k}}$. Because the boundary conditions and
Maxwell's equations are linear, we can find the reflection of each part
separately and add the results; the two parts reflect by different amounts.
Lesson 38's wave fits this scheme. At normal incidence any plane that holds
$\hat{\mathbf{z}}$ is a plane of incidence, and choosing the $yz$ plane
makes its $\hat{\mathbf{x}}$-directed electric field perpendicular to that
plane, so Lesson 38's wave is a TE wave.
::::

::::{frame} Phase Matching
:::{present}
<img src="../../viz/img/L39-phase-drift.svg"
     alt="Two plots against distance along the boundary. Top, rates differ: the incident term in medium 1 and the transmitted term in medium 2 agree at x equals zero, then drift apart, with the gap between them shaded. Bottom, rates match: the two curves lie on top of each other everywhere"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} On the boundary, $z = 0$, each phase is $\beta x\sin\theta$. The tangential field $\widetilde{E}_y$ must match at every $x$.
$$\begin{aligned} &\class{q1}{E_0\ e^{-j\beta_1 x\sin\theta_i}} + \Gamma_\text{TE}E_0\ e^{-j\beta_1 x\sin\theta_r} \\ &= \class{q2}{\tau_\text{TE}E_0\ e^{-j\beta_2 x\sin\theta_t}} \end{aligned}$$
:::
:::{step} Each term varies along $x$ at its own rate. Two terms with different rates agree at $x = 0$ and then drift apart.
:::
:::{step} The condition holds at every $x$ only if all three rates are equal, which is **phase matching**.
:class: result
$$\beta_1\sin\theta_i = \beta_1\sin\theta_r = \beta_2\sin\theta_t$$
:::

Before we find any amplitudes, the boundary conditions already restrict the
angles. We write the three electric fields of a TE wave with the incident
amplitude $E_0$ and the unknown amplitudes $\Gamma_\text{TE}E_0$ and
$\tau_\text{TE}E_0$, and evaluate their phases on the boundary. At $z = 0$
the phase $\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}$ reduces to
$\beta x\sin\theta$, because the $z$ term vanishes. The tangential electric
field must match at every point of the boundary, so the equation in the frame
must hold for every value of $x$, not only at the origin. Each term is an
exponential in $x$ with its own rate. A sum of exponentials with different
rates cannot equal a third exponential at every $x$. The figure plots the real
part of two of the terms, the incident term in purple and the transmitted
term in teal, for a
case where the transmitted rate is 1.3 times the incident rate: the two terms
agree at $x = 0$, then move in and out of phase, and the shaded gap shows
where they cannot balance. Any two terms with different rates drift apart in
the same way, the reflected term included. The incident term is not zero, so
the equation can hold only if all three terms vary along the boundary at the
same rate, as in the lower plot. That requirement is
**phase matching**: the three waves must have the same phase variation along
the boundary, which gives

$$\beta_1\sin\theta_i = \beta_1\sin\theta_r = \beta_2\sin\theta_t$$

The same argument applied to the TM wave, or to the magnetic field, gives the
same result, because the exponents are the same.
::::

::::{frame} Reflection and Snell's Law
:class: chain

:::{step} Phase matching sets the rates of the reflected and transmitted waves equal to the rate of the incident wave.
$$\beta_1\sin\theta_i = \beta_1\sin\theta_r = \beta_2\sin\theta_t$$
:::
:::{step} The first equality has the same $\beta_1$ on both sides, which gives the **law of reflection**.
$$\theta_r = \theta_i$$
:::
:::{step} We write each phase constant with the **refractive index** $n = \sqrt{\mu_r\epsilon_r} = c/v_p$.
$$\beta = \omega\sqrt{\mu\epsilon} = \frac{\omega}{c}\sqrt{\mu_r\epsilon_r} = \frac{\omega}{c}\ n$$
:::
:::{step} The factor $\omega/c$ cancels from the second equality, which leaves **Snell's law**.
:class: result
$$n_1\sin\theta_i = n_2\sin\theta_t$$
:::
:::{takeaway}
Both laws hold for either polarization, because they come from the exponents alone.
:::

The first equality in phase matching, $\beta_1\sin\theta_i = \beta_1\sin\theta_r$,
gives $\theta_r = \theta_i$: the **law of reflection**. For the second, we write
$\beta = \omega\sqrt{\mu\epsilon} = (\omega/c)\sqrt{\mu_r\epsilon_r}$ and define
the **refractive index** $n = \sqrt{\mu_r\epsilon_r}$, the ratio of the speed of
light in free space to the phase velocity in the material. The factor
$\omega/c$ is common to both sides and cancels, which leaves **Snell's law**,
$n_1\sin\theta_i = n_2\sin\theta_t$. Neither law refers to the direction of
the fields, so both hold for the TE wave and for the TM wave.
::::

::::{frame} Wavefronts Meet at the Boundary
:class: figure-first

:::{present}
<img src="../../viz/img/L39-phase-match.svg"
     alt="Wavefronts of the incident wave in medium 1 and of the transmitted wave in medium 2 meet the boundary at the same points, marked by dots a distance d apart; the fronts are one wavelength apart in each medium, and the transmitted fronts are closer together and tilted, so the transmitted wave travels closer to the normal"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each line is a wavefront, one wavelength from the next. The incident fronts cross the boundary a distance $\class{q1}{d}$ apart.
$$\class{q1}{d} = \frac{\lambda_1}{\sin\theta_i}$$
:::
:::{step} Phase matching makes the transmitted fronts cross at the same points, so they have the same spacing.
$$\frac{\lambda_1}{\sin\theta_i} = \frac{\lambda_2}{\sin\theta_t}$$
:::
:::{step} Medium 2 has the shorter wavelength, so its fronts tilt to keep the spacing, and the wave travels closer to the normal.
:class: result
:::

The figure shows what phase matching
means. Each line is a wavefront, a surface of constant phase, drawn one
wavelength apart along its ray. A wavefront of the incident wave crosses the
boundary at a point, and a wavefront of the transmitted wave must cross at the
same point; the figure marks the crossings in purple. Along the boundary the
incident crossings are
$d = \lambda_1/\sin\theta_i$ apart, and the transmitted crossings must have the
same spacing, $\lambda_2/\sin\theta_t$. With $\lambda = 2\pi/\beta$, that
equality is phase matching again. Medium 2 has the shorter wavelength, so its
fronts tilt to keep
the spacing, and the transmitted wave travels closer to the normal. Going
from air, $n_1 = 1$, into acrylic, $n_2 = 1.49$, at $\theta_i = 45^\circ$,
Snell's law gives $\sin\theta_t = \sin 45^\circ/1.49 = 0.4746$, so
$\theta_t = 28.33^\circ$.
::::

::::{frame} TE Electric Fields
:class: big-figure

:::{present}
<img src="../../viz/img/L39-te-e.svg"
     alt="The boundary and its three rays, with the angles theta i, theta i, and theta t from the normal. The electric field of each wave, E i, E r, and E t, points out of the page, drawn as a circle with a dot on its ray."
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each $\class{q2}{\widetilde{\mathbf{E}}}$ points along $\hat{\mathbf{y}}$, out of the page. The reflected and transmitted amplitudes are the unknowns $\Gamma_\text{TE}E_0$ and $\tau_\text{TE}E_0$.
$$\begin{aligned} \class{q2}{\widetilde{\mathbf{E}}_i} &= \hat{\mathbf{y}}\ E_0\ e^{-j\psi_i} \\ \class{q2}{\widetilde{\mathbf{E}}_r} &= \hat{\mathbf{y}}\ \Gamma_\text{TE}E_0\ e^{-j\psi_r} \\ \class{q2}{\widetilde{\mathbf{E}}_t} &= \hat{\mathbf{y}}\ \tau_\text{TE}E_0\ e^{-j\psi_t} \end{aligned}$$
:::
:::{step} Each phase is its wave's $\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}$, and the reflected wave already uses $\theta_r = \theta_i$.
:class: result
$$\begin{aligned} \psi_i &= \beta_1\left(x\sin\theta_i + z\cos\theta_i\right) \\ \psi_r &= \beta_1\left(x\sin\theta_i - z\cos\theta_i\right) \\ \psi_t &= \beta_2\left(x\sin\theta_t + z\cos\theta_t\right) \end{aligned}$$
:::

Each electric field points along $\hat{\mathbf{y}}$, out of the page in the
figure, where a teal circle with a dot marks it on its ray. The incident
amplitude is $E_0$, and we write the unknown amplitudes
as $\Gamma_\text{TE}E_0$ and $\tau_\text{TE}E_0$. The phases are the
$\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}$ of each wave, with the directions
$\hat{\mathbf{k}}_i$, $\hat{\mathbf{k}}_r$, and $\hat{\mathbf{k}}_t$ of the
first frame. We have already used
$\theta_r = \theta_i$, so the reflected phase differs from the incident one
only in the sign of its $z$ term. The figure draws each field for positive
$\Gamma_\text{TE}$ and $\tau_\text{TE}$; a negative coefficient reverses that
wave's two fields together. Each magnetic field lies in the plane of the page,
perpendicular to its ray, and the next frame finds it.
::::

::::{frame} TE Magnetic Fields
:class: big-figure

:::{present}
<img src="../../viz/img/L39-te-fields.svg"
     alt="The boundary and its three rays, with the electric field of each wave pointing out of the page and each magnetic field in the plane of the page, perpendicular to its ray; the incident and transmitted magnetic fields point down and to the left, and the reflected wave's magnetic field points down and to the right, with its component along the boundary reversed"
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each wave obeys Lesson 37's relation. With the right hand's fingers along $\hat{\mathbf{k}}$, curling toward $\class{q2}{\widetilde{\mathbf{E}}}$, the thumb points along $\class{q1}{\widetilde{\mathbf{H}}}$.
$$\class{q1}{\widetilde{\mathbf{H}}} = \frac{1}{\eta}\ \hat{\mathbf{k}}\times\class{q2}{\widetilde{\mathbf{E}}}$$
:::
:::{step} For the incident wave, the cross product points down the page and to the left.
$$\hat{\mathbf{k}}_i\times\hat{\mathbf{y}} = \hat{\mathbf{z}}\sin\theta_i - \hat{\mathbf{x}}\cos\theta_i$$
:::
:::{step} The reflected $\hat{\mathbf{k}}_r$ has $-\hat{\mathbf{z}}\cos\theta_i$, which reverses the $x$ component. Each field keeps its phase factor $e^{-j\psi}$.
:class: result
$$\begin{aligned} \eta_1\class{q1}{\widetilde{\mathbf{H}}_i} &= E_0\left(-\hat{\mathbf{x}}\cos\theta_i + \hat{\mathbf{z}}\sin\theta_i\right) \\ \eta_1\class{q1}{\widetilde{\mathbf{H}}_r} &= \Gamma_\text{TE}E_0\left(\hat{\mathbf{x}}\cos\theta_i + \hat{\mathbf{z}}\sin\theta_i\right) \\ \eta_2\class{q1}{\widetilde{\mathbf{H}}_t} &= \tau_\text{TE}E_0\left(-\hat{\mathbf{x}}\cos\theta_t + \hat{\mathbf{z}}\sin\theta_t\right) \end{aligned}$$
:::

Each magnetic field comes from Lesson 37's relation for a plane wave,
$\widetilde{\mathbf{H}} = \hat{\mathbf{k}}\times\widetilde{\mathbf{E}}/\eta$,
with the wave's own direction and intrinsic impedance, and it carries the same
phase factor as its electric field. The right-hand rule gives its direction:
with the fingers of the right hand along $\hat{\mathbf{k}}$, curling toward
$\widetilde{\mathbf{E}}$, the thumb points along $\widetilde{\mathbf{H}}$. The
figure draws each electric field in teal and each magnetic field in purple.
For the incident wave,

$$\begin{aligned} \hat{\mathbf{k}}_i\times\hat{\mathbf{y}} &= \left(\hat{\mathbf{x}}\sin\theta_i + \hat{\mathbf{z}}\cos\theta_i\right)\times\hat{\mathbf{y}} \\ &= \hat{\mathbf{z}}\sin\theta_i - \hat{\mathbf{x}}\cos\theta_i \end{aligned}$$

using $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$ and
$\hat{\mathbf{z}}\times\hat{\mathbf{y}} = -\hat{\mathbf{x}}$. In the figure
$+\hat{\mathbf{z}}$ is down the page and $-\hat{\mathbf{x}}$ is to the left,
so the incident magnetic field points down and to the left. The reflected
wave's direction has $-\hat{\mathbf{z}}\cos\theta_i$ in place of
$+\hat{\mathbf{z}}\cos\theta_i$, which flips the sign of its $x$ component, so
the reflected magnetic field points down and to the right. The transmitted
wave uses $\theta_t$, $\beta_2$, and $\eta_2$. In full, the three magnetic
fields are

$$\begin{aligned} \widetilde{\mathbf{H}}_i &= \frac{E_0}{\eta_1}\left(-\hat{\mathbf{x}}\cos\theta_i + \hat{\mathbf{z}}\sin\theta_i\right)e^{-j\psi_i} \\ \widetilde{\mathbf{H}}_r &= \frac{\Gamma_\text{TE}E_0}{\eta_1}\left(\hat{\mathbf{x}}\cos\theta_i + \hat{\mathbf{z}}\sin\theta_i\right)e^{-j\psi_r} \\ \widetilde{\mathbf{H}}_t &= \frac{\tau_\text{TE}E_0}{\eta_2}\left(-\hat{\mathbf{x}}\cos\theta_t + \hat{\mathbf{z}}\sin\theta_t\right)e^{-j\psi_t} \end{aligned}$$
::::

::::{frame} TE Boundary Conditions
:class: math-under

:::{present}
<img src="../../viz/img/L39-te-bc.svg"
     alt="The fields beside the boundary. In medium 1 the incident and reflected electric fields point out of the page, and in medium 2 so does the transmitted one. Each magnetic field is a thin arrow, with its component along the boundary drawn as a bold arrow: the incident and transmitted components point toward minus x and the reflected component points toward plus x."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Phase matching makes every exponential on the boundary the same, so it divides out of both conditions.
:::
:::{step} $\class{q2}{\widetilde{\mathbf{E}}}$ has only its tangential $y$ component: the incident and reflected fields together equal the transmitted field.
$$1 + \Gamma_\text{TE} = \tau_\text{TE}$$
:::
:::{step} Only the $x$ component of $\class{q1}{\widetilde{\mathbf{H}}}$, the bold arrow, is tangential. The reflected one points the other way.
:class: result
$$\frac{\cos\theta_i}{\eta_1}\left(1 - \Gamma_\text{TE}\right) = \frac{\cos\theta_t}{\eta_2}\ \tau_\text{TE}$$
:::
:::{takeaway}
The two conditions are two equations in the two unknowns, $\Gamma_\text{TE}$ and $\tau_\text{TE}$.
:::

The tangential components at the boundary are the $x$ and $y$ components. The
electric field has only a $y$ component, and it must be the same on both
sides: the incident and reflected fields add in medium 1 and equal the
transmitted field in medium 2. Dividing by $E_0$ gives the first equation. The
magnetic field has a tangential $x$ component and a normal $z$ component, and
only the $x$ component enters this condition. The figure draws each magnetic
field as a thin purple arrow and its $x$ component as a bold one. In medium 1
it is
$-E_0\cos\theta_i/\eta_1$ from the incident wave plus
$\Gamma_\text{TE}E_0\cos\theta_i/\eta_1$ from the reflected wave; in medium 2
it is $-\tau_\text{TE}E_0\cos\theta_t/\eta_2$. Setting them equal and dividing
by $-E_0$ gives the second equation. Phase matching makes every exponential on
the boundary equal to the same $e^{-j\beta_1 x\sin\theta_i}$, so it divides out
and the two equations hold at every $x$.
::::

::::{frame} The TE Coefficients
:class: chain

:::{step} We substitute $1 + \Gamma_\text{TE}$ for $\tau_\text{TE}$ in the second condition and multiply by $\eta_1\eta_2$, with $a = \eta_2\cos\theta_i$ and $b = \eta_1\cos\theta_t$.
$$a\left(1 - \Gamma_\text{TE}\right) = b\left(1 + \Gamma_\text{TE}\right)$$
:::
:::{step} We expand both sides and collect the $\Gamma_\text{TE}$ terms.
$$a - b = \left(a + b\right)\Gamma_\text{TE}$$
:::
:::{step} Dividing by $a + b$ gives the reflection coefficient.
$$\Gamma_\text{TE} = \frac{a - b}{a + b} = \frac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t}$$
:::
:::{step} Adding one gives the transmission coefficient.
:class: result
$$\tau_\text{TE} = 1 + \Gamma_\text{TE} = \frac{2a}{a + b} = \frac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_i + \eta_1\cos\theta_t}$$
:::
:::{takeaway}
We find $\theta_t$ from Snell's law first, and then each coefficient is a number.
:::

The first condition gives $\tau_\text{TE}$ in terms of $\Gamma_\text{TE}$, so
we substitute $1 + \Gamma_\text{TE}$ for $\tau_\text{TE}$ in the second and
multiply both sides by $\eta_1\eta_2$. That gives the first line, with one
unknown, where we write $a = \eta_2\cos\theta_i$ and
$b = \eta_1\cos\theta_t$ to keep the algebra short. Expanding both sides gives

$$a - a\Gamma_\text{TE} = b + b\Gamma_\text{TE}$$

and collecting the $\Gamma_\text{TE}$ terms on one side and dividing gives the
reflection coefficient. Adding one and putting the sum over the common
denominator gives the transmission coefficient. In full,

$$\begin{aligned} \Gamma_\text{TE} &= \frac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t} \\ \tau_\text{TE} &= \frac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_i + \eta_1\cos\theta_t} \end{aligned}$$

We find $\theta_t$ first from Snell's law, and then each coefficient is a
number.
::::

::::{frame} Two Checks
:class: compare

:::{step} At normal incidence, $\theta_i = \theta_t = 0$, both cosines are one, and $\Gamma_\text{TE}$ becomes Lesson 38's $\Gamma$.
<img src="../../viz/img/L39-check-normal.svg"
     alt="Normal incidence: the incident ray travels straight down the normal to the boundary, the reflected ray travels straight back up, and the transmitted ray continues straight down.">

$$\Gamma_\text{TE} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$
:::
:::{step} At grazing incidence with $n_2 > n_1$, $\cos\theta_i$ goes to zero while $\cos\theta_t$ stays positive.
:class: result
<img src="../../viz/img/L39-check-grazing.svg"
     alt="Grazing incidence: the incident ray arrives almost along the boundary, at an angle theta i near 90 degrees from the normal, and the reflected ray leaves almost along the boundary on the other side; the transmitted ray is drawn faint.">

$$\Gamma_\text{TE} \to \frac{-\eta_1\cos\theta_t}{\eta_1\cos\theta_t} = -1$$
:::
:::{takeaway}
At grazing incidence the wave reflects completely, which is why a road or a lake looks like a mirror at a low angle.
:::

At normal incidence, Snell's law gives $\theta_t = 0$, both cosines are one,
and the TE coefficients reduce to Lesson 38's,
$\Gamma = (\eta_2 - \eta_1)/(\eta_2 + \eta_1)$. They must: at normal
incidence the plane of incidence is not defined, so the TE and TM cases
describe the same wave, and Lesson 40 shows that $\Gamma_\text{TM}$, with its
sign convention, also reduces to Lesson 38's $\Gamma$. At the
other extreme, a wave arrives at grazing incidence, traveling almost along the
boundary. When the second medium has the larger index, $n_2 > n_1$, Snell's
law keeps $\theta_t$ below $90^\circ$, so $\cos\theta_t$ stays positive while
$\cos\theta_i$ goes to zero, and the wave reflects completely with its
electric field reversed. This is why a smooth surface such as a road or a
lake looks like a mirror when we view it at a low angle. When the second
medium has the smaller index, the wave reflects completely before it reaches
grazing incidence, which is the total internal reflection of Lesson 40.
::::

::::{frame} Reflection Against Angle
:class: big-figure

:::{present}
<img src="../../viz/img/L39-gamma-te.svg"
     alt="Plot of the TE reflection coefficient, from minus 0.197 at normal incidence to minus one at grazing incidence, and the TE transmission coefficient, from 0.803 to zero, against the angle of incidence for air into acrylic"
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A nonmagnetic material has $\eta = \eta_0/n$, so acrylic, with $n_2 = 1.49$, has $\eta_2 = 252.8\ \Omega$.
:::
:::{step} At normal incidence from air, $\class{q1}{\Gamma_\text{TE}} = -0.197$ and $\class{q2}{\tau_\text{TE}} = 0.803$.
:::
:::{step} $\class{q1}{\Gamma_\text{TE}}$ stays negative and grows in magnitude to $-1$ at grazing incidence, while $\class{q2}{\tau_\text{TE}}$ falls to zero.
:class: result
:::
:::{takeaway}
Going into a larger refractive index, the reflected electric field points opposite the incident one at every angle, as it did at normal incidence in Lesson 38.
:::

The plot shows both TE coefficients for a wave in air striking acrylic, the
reflection coefficient in purple and the transmission coefficient in teal. For a
nonmagnetic material, $\eta = \eta_0/n$, so acrylic has
$\eta_2 = 376.7/1.49 = 252.8\ \Omega$. At normal incidence
$\Gamma_\text{TE} = -0.197$, and $\vert\Gamma_\text{TE}\vert$ grows steadily
with angle until the wave reflects completely at grazing incidence. The
reflection coefficient stays negative and real at every angle: going into a
material with a larger refractive index, the reflected electric field is
reversed with respect to the incident one, as it was at normal incidence in
Lesson 38. The transmission coefficient falls from $0.803$ to zero.
::::

::::{frame} Power Across the Boundary
:class: math-under

:::{present}
<img src="../../viz/img/L39-power.svg"
     alt="An area A of the boundary with the incident beam that lands on it and the transmitted beam that leaves it. The incident beam, at theta i from the normal, has the cross-section A cosine theta i, narrower than A. The transmitted beam, at the smaller angle theta t, has the wider cross-section A cosine theta t."
     style="max-width: 460px; width: 100%; max-height: 30vh; object-fit: contain; display: block; margin: 0 auto;">
:::
:::{step} A plane wave carries the power $\vert E\vert^2/(2\eta)$ per unit area along $\hat{\mathbf{k}}$ (Lesson 38).
:::
:::{step} The beam that lands on the area $\class{q1}{A}$ has the smaller cross-section $\class{q2}{A\cos\theta}$.
$$P = \frac{\vert E\vert^2}{2\eta}\ \class{q2}{A\cos\theta}$$
:::
:::{step} The reflected beam has the incident beam's $\eta_1$ and angle, so the reflected fraction is $R = \vert\Gamma_\text{TE}\vert^2$.
:::
:::{step} The transmitted beam has a different impedance and angle, and both enter $T$.
:class: result
$$T = \vert\tau_\text{TE}\vert^2\ \frac{\eta_1\cos\theta_t}{\eta_2\cos\theta_i}$$
:::
:::{takeaway}
$R + T = 1$: in lossless media the two waves carry away all of the incident power.
:::

Lesson 38 derived from Poynting's theorem that a plane wave carries the
time-average power density $\vert E_0\vert^2/(2\eta)$ along its direction of
travel $\hat{\mathbf{k}}$. The power that crosses an area $A$ of the boundary
is the component of that density along the normal, times $A$; the normal
component is the density times $\cos\theta$, the cosine of the angle between
$\hat{\mathbf{k}}$ and the normal. The figure shows the same thing with
beams: the beam that lands on the area $A$, in purple, has the cross-section
$A\cos\theta$, in teal, measured perpendicular to its direction of travel.
That gives the first equation. Applied to
each wave,

$$\begin{aligned} P_i &= \frac{\vert E_0\vert^2}{2\eta_1}A\cos\theta_i \\ P_r &= \frac{\vert\Gamma_\text{TE}E_0\vert^2}{2\eta_1}A\cos\theta_i \\ P_t &= \frac{\vert\tau_\text{TE}E_0\vert^2}{2\eta_2}A\cos\theta_t \end{aligned}$$

Dividing by $P_i$ gives the reflected fraction $R$ and the transmitted
fraction $T$. The reflected wave travels in the same medium as the incident
wave and at the same angle, so only $\vert\Gamma_\text{TE}\vert^2$ survives;
the transmitted wave has both a different intrinsic impedance and a different
angle. To check that no power is lost, we use the coefficient frame's
$a = \eta_2\cos\theta_i$ and $b = \eta_1\cos\theta_t$, with
$\Gamma_\text{TE} = (a - b)/(a + b)$ and $\tau_\text{TE} = 2a/(a + b)$, and
note that the factor $\eta_1\cos\theta_t/(\eta_2\cos\theta_i)$ in $T$ is
$b/a$. Then

$$\begin{aligned} T &= \frac{4a^2}{(a + b)^2}\cdot\frac{b}{a} = \frac{4ab}{(a + b)^2} \\ R + T &= \frac{(a - b)^2 + 4ab}{(a + b)^2} = 1 \end{aligned}$$

so in lossless media the reflected and transmitted waves together carry away
exactly the incident power.
::::

::::{frame} Worked Example: Air into Acrylic at 45°
:::{present}
<img src="../../viz/img/L39-ex-acrylic.svg"
     alt="A TE wave in air, n 1 equals 1, strikes acrylic, n 2 equals 1.49, at 45 degrees from the normal. The reflected ray leaves at 45 degrees and the transmitted ray continues at the smaller angle theta t. The electric field of each wave points out of the page."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Snell's law gives the angle $\class{q1}{\theta_t}$ in the acrylic.
$$\sin\class{q1}{\theta_t} = \frac{\sin 45^\circ}{1.49} = 0.4746, \qquad \class{q1}{\theta_t} = 28.33^\circ$$
:::
:::{step} With $\eta_1 = 376.7\ \Omega$ and $\eta_2 = 252.8\ \Omega$, we evaluate the two products in the coefficients.
$$\eta_2\cos\theta_i = 178.8\ \Omega, \qquad \eta_1\cos\class{q1}{\theta_t} = 331.6\ \Omega$$
:::
:::{step} The two coefficients follow.
$$\Gamma_\text{TE} = \frac{178.8 - 331.6}{178.8 + 331.6} = -0.299, \qquad \tau_\text{TE} = 0.701$$
:::
:::{step} The power fractions come from the previous frame.
:class: result
$$R = 0.299^2 = 0.090, \qquad T = 0.4908\times\frac{331.6}{178.8} = 0.910$$
:::
:::{takeaway}
$9.0\%$ of the incident power reflects and $91.0\%$ enters the acrylic. The transmitted fraction is not $\vert\tau_\text{TE}\vert^2 = 0.491$.
:::

:::{admonition} Worked example — a TE wave on acrylic
:class: tip
A TE wave in air strikes a flat acrylic surface at $\theta_i = 45^\circ$.
Acrylic is nonmagnetic, with $n = 1.49$ at visible wavelengths, so
$\epsilon_r = n^2 = 2.22$. Find the transmitted angle, the two TE coefficients,
and the fraction of the incident power that reflects.

Snell's law gives $\theta_t = 28.33^\circ$. The
intrinsic impedances are $\eta_1 = 376.7\ \Omega$ and
$\eta_2 = 376.7/1.49 = 252.8\ \Omega$. With $\cos 45^\circ = 0.7071$ and
$\cos 28.33^\circ = 0.8802$, the numerator of $\Gamma_\text{TE}$ is
$252.8\times0.7071 - 376.7\times0.8802 = 178.8 - 331.6 = -152.8$ and the denominator is $178.8 + 331.6 = 510.4$, so
$\Gamma_\text{TE} = -0.299$ and $\tau_\text{TE} = 0.701$.

From the power frame, the reflected fraction is
$R = \vert\Gamma_\text{TE}\vert^2 = 0.090$, so $9.0\%$ of the incident
power reflects. The transmitted fraction is not
$\vert\tau_\text{TE}\vert^2 = 0.4908$; with both factors it is
$T = 0.4908\times(376.7/252.8)\times(0.8802/0.7071) = 0.910$, so the other
$91.0\%$ enters the acrylic, and $R + T = 1$.
:::
::::

::::{frame} Example Problem: A TE Wave Through a Window
:::{present}
<img src="../../viz/img/L39-ex-window.svg"
     alt="A horizontal glass pane, n equals 1.50, with air above and below. A ray in the air above strikes the top face at 50 degrees from the normal, crosses the glass closer to the normal, and leaves the bottom face into the air."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">

A TE wave in air strikes a glass pane, $n = 1.50$, at $\theta_i = 50^\circ$, and leaves through the far face into air.

Find $\theta_t$ and $\Gamma_\text{TE}$ at each face, and the fraction of the power that gets through. Ignore multiple reflections.
:::

:::{admonition} Example problem — solution
:class: tip
At the first face, Snell's law gives the angle in the glass:

$$\begin{aligned} \sin\theta_t &= \frac{\sin 50^\circ}{1.50} = 0.5107 \\ \theta_t &= 30.71^\circ \end{aligned}$$

The intrinsic impedances are $\eta_1 = 376.7\ \Omega$ for the air and
$\eta_2 = 376.7/1.50 = 251.1\ \Omega$ for the glass. With
$\cos 50^\circ = 0.6428$ and $\cos 30.71^\circ = 0.8598$, this lesson's TE
reflection coefficient is

$$\begin{aligned} \Gamma_\text{TE} &= \frac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t} \\ &= \frac{251.1 \times 0.6428 - 376.7 \times 0.8598}{251.1 \times 0.6428 + 376.7 \times 0.8598} \\ &= \frac{161.4 - 323.9}{161.4 + 323.9} = -0.335 \end{aligned}$$

The first face reflects the fraction $R$ of the power and transmits the
fraction $T$:

$$\begin{aligned} R &= \vert\Gamma_\text{TE}\vert^2 = 0.112 \\ T &= 1 - R = 0.888 \end{aligned}$$

The two faces are parallel, so the wave reaches the far face at
$30.71^\circ$ from its normal. At this face medium 1 is the glass and medium 2
is the air, and Snell's law gives

$$\begin{aligned} \sin\theta_t &= 1.50\sin 30.71^\circ = 0.766 \\ \theta_t &= 50.0^\circ \end{aligned}$$

so the wave leaves parallel to the direction in which it arrived. The two
impedances and the two cosines exchange places in the coefficient:

$$\Gamma_\text{TE} = \frac{376.7 \times 0.8598 - 251.1 \times 0.6428}{376.7 \times 0.8598 + 251.1 \times 0.6428} = +0.335$$

The coefficient changes sign and keeps its magnitude, so the far face also
reflects $11.2\%$ of the power that reaches it. The fraction of the incident
power that passes through both faces is

$$0.888 \times 0.888 = 0.788$$

which is $78.8\%$. The power that the far face reflects returns to the first
face and reflects again, and those later reflections are the ones the problem
told us to ignore.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| $\hat{\mathbf{k}}$ | Unit vector along the direction of travel | Phase $\beta\ \hat{\mathbf{k}}\cdot\mathbf{r}$ |
| Plane of incidence | Holds $\hat{\mathbf{k}}_i$ and the normal | The $xz$ plane |
| TE | $\widetilde{\mathbf{E}}$ perpendicular to the plane of incidence | $\widetilde{\mathbf{E}}$ along $\hat{\mathbf{y}}$ |
| TM | $\widetilde{\mathbf{H}}$ perpendicular to the plane of incidence | $\widetilde{\mathbf{H}}$ along $\hat{\mathbf{y}}$ (Lesson 40) |
| Phase matching | Same phase variation along the boundary | $\beta_1\sin\theta_i = \beta_1\sin\theta_r = \beta_2\sin\theta_t$ |
| Law of reflection | | $\theta_r = \theta_i$ |
| Snell's law | $n = \sqrt{\mu_r\epsilon_r} = c/v_p$ | $n_1\sin\theta_i = n_2\sin\theta_t$ |
| $\Gamma_\text{TE}$ | Reflected over incident $\widetilde{E}_y$ | $\frac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t}$ |
| $\tau_\text{TE}$ | Transmitted over incident $\widetilde{E}_y$ | $1 + \Gamma_\text{TE}$ |
| Power through area $A$ | Normal component of $\vert E\vert^2/(2\eta)$ | $\vert E\vert^2 A\cos\theta/(2\eta)$ |
| Reflected power $R$ | Fraction of the incident power | $\vert\Gamma_\text{TE}\vert^2$ |
| Transmitted power $T$ | Fraction of the incident power | $\vert\tau_\text{TE}\vert^2\eta_1\cos\theta_t/(\eta_2\cos\theta_i) = 1 - R$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L39_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L39_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 40**: the TM coefficients, the Brewster angle, where TM reflection vanishes, and total internal reflection.
- **Lesson 41**: the Incidence Lab.
:::

Today we derived the directions of the reflected and transmitted waves for
any polarization, and the amplitudes for a TE wave. Lesson 40 repeats the
amplitude calculation for the TM wave. Its reflection coefficient behaves
differently: it passes through zero at one angle, the Brewster angle. Lesson
40 also asks what Snell's law means when it gives $\sin\theta_t > 1$, which
happens for a wave leaving a material with a larger refractive index at a
steep angle; then all of the incident power reflects. Lesson 41 is the
Incidence Lab.

Before Lesson 40, read section 5.7 of Ellingson, *Electromagnetics*, Vol. 2.
::::
