---
frame_view: true
---

# L38 - Normal Incidence

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Normal Incidence</h1>

<div class="title-rule"></div>

Today a plane wave meets a boundary head-on, and the boundary conditions decide how much of it reflects.

Module 4: Dynamic Fields · Lesson 38

<div class="title-hero"><img src="../../viz/img/L38-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '9'; counter-reset: lo 4">
  <li>I can determine the reflection and transmission of UPW at a boundary for Transverse Electric (TE) and Transverse Magnetic (TM) waves, using boundary conditions.</li>
</ol>

:::{depth}
Lesson 37 described a uniform plane wave in a single, unbounded medium. Real
waves meet boundaries: air and glass, air and seawater, air and a metal wall.
Today we send a plane wave straight at a flat boundary between two lossless
media and apply the tangential boundary conditions of Lessons 24 and 31. Two
equations fix the two unknowns, the **reflection coefficient** $\Gamma$ and the
**transmission coefficient** $\tau$, and the results have exactly the form of
Lesson 6's coefficients for a terminated transmission line, with the intrinsic
impedances of the two media in place of $Z_0$ and $Z_L$. The reflected wave
adds to the incident wave to form a standing wave. Poynting's theorem, derived
today from Maxwell's equations, gives the power a wave carries, and the power
splits between the two media with none lost at the boundary. At normal
incidence the TE and TM cases of the objective are the same case, because
every field is tangential to the boundary. Lesson 39 tilts the wave and treats
the TE case, and Lesson 40 treats the TM case.
:::
::::

::::{frame} Where We Were
:::{present}
| Lesson 37, a uniform plane wave toward $+z$ | |
| :-- | :-- |
| Electric field | $\widetilde{\mathbf{E}} = \hat{\mathbf{x}}\ E_0\ e^{-j\beta z}$ |
| Magnetic field | $\widetilde{\mathbf{H}} = \hat{\mathbf{y}}\ \frac{E_0}{\eta}\ e^{-j\beta z} = \frac{1}{\eta}\ \hat{\mathbf{k}}\times\widetilde{\mathbf{E}}$ |
| Phase constant | $\beta = \omega\sqrt{\mu\epsilon}$ |
| Intrinsic impedance | $\eta = \sqrt{\mu/\epsilon}$ |
:::

Lesson 37 found the plane-wave solution of Maxwell's equations in a lossless,
source-free medium. The electric field, the magnetic field, and the direction
of travel $\hat{\mathbf{k}}$ are mutually perpendicular, and the ratio of the
electric field to the magnetic field is the **intrinsic impedance** $\eta$, in
ohms, set by the medium alone. Lesson 6 quoted it for a line's dielectric, and
Lesson 37 derived it. In free space, $\eta_0 = 376.7\ \Omega$. The last
relation in the magnetic field's row gives $\widetilde{\mathbf{H}}$ for a wave
traveling in any direction: for a wave traveling in $-z$,
$\hat{\mathbf{k}} = -\hat{\mathbf{z}}$, and the magnetic field reverses
relative to the electric field. We use that rule below for the reflected wave.
::::

::::{frame} Three Waves at a Boundary
:class: figure-first

:::{present}
<img src="../../viz/img/L38-geometry.svg"
     alt="The boundary at z equals zero separates medium 1, with epsilon 1, mu 1, and eta 1, on the left from medium 2, with epsilon 2, mu 2, and eta 2, on the right. In medium 1 an incident wave travels in the plus z direction with its electric field E i up along x and its magnetic field H i out of the page, and a reflected wave travels in the minus z direction with E r up along x and H r into the page. In medium 2 a transmitted wave with a shorter wavelength travels in the plus z direction with E t up along x and H t out of the page. An axis key shows x up, z to the right, and y out of the page."
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **incident** wave travels toward $+z$ with $\class{q2}{\mathbf{E}}$ along $\hat{\mathbf{x}}$ and strikes the boundary along its normal: **normal incidence**.
:::
:::{step} Part of it reflects and travels back toward $-z$. The **reflected** wave's $\class{q1}{\mathbf{H}}$ points into the page, opposite the other two.
:::
:::{step} The rest continues into medium 2 as the **transmitted** wave, at the same frequency $\omega$ and with medium 2's wavelength.
:class: result
:::
:::{takeaway}
Right hand: fingers along $\mathbf{E}$, curled toward $\mathbf{H}$, and the thumb points the way the wave travels.
:::

The plane $z = 0$ separates medium 1, $z < 0$, from medium 2, $z > 0$. Both are
lossless, with permittivities $\epsilon_1$ and $\epsilon_2$, permeabilities
$\mu_1$ and $\mu_2$, and intrinsic impedances $\eta_1$ and $\eta_2$. An **incident**
wave arrives from the left, traveling in $+z$ with its electric field along
$\hat{\mathbf{x}}$. Because it strikes the boundary along the normal, this is
**normal incidence**. Part of the wave reflects and travels back in $-z$; the
rest continues into medium 2 as the **transmitted** wave. The figure draws each
wave's electric field in teal, along $\hat{\mathbf{x}}$, and its magnetic field
in purple. The reflected wave's magnetic field points into the page, opposite
the other two, because the reflected wave travels the other way. All three
waves share the frequency $\omega$ of the source. Each medium has its own phase
constant, so the transmitted wave has a different wavelength, shorter in the
figure because medium 2 has the larger permittivity. This is the geometry of
Lesson 6 turned into fields: the load sits at $z = 0$, and the source is far to
the left.
::::

::::{frame} The Fields of Each Wave
:class: compare

:::{step} We know the incident wave, with amplitude $E_0$.
<img src="../../viz/img/L38-wave-i.svg"
     alt="The incident wave: E i points up along x, the direction of travel k points right along plus z, and H i points out of the page along plus y.">

$$\begin{aligned} \class{q2}{\widetilde{\mathbf{E}}_i} &= \hat{\mathbf{x}}\ E_0\ e^{-j\beta_1 z} \\ \class{q1}{\widetilde{\mathbf{H}}_i} &= \hat{\mathbf{y}}\ \frac{E_0}{\eta_1}\ e^{-j\beta_1 z} \end{aligned}$$
:::
:::{step} The reflected wave's amplitude $\Gamma E_0$ is unknown, and its $\class{q1}{\mathbf{H}}$ reverses.
<img src="../../viz/img/L38-wave-r.svg"
     alt="The reflected wave: E r points up along x, the direction of travel k points left along minus z, and H r points into the page along minus y.">

$$\begin{aligned} \class{q2}{\widetilde{\mathbf{E}}_r} &= \hat{\mathbf{x}}\ \Gamma E_0\ e^{+j\beta_1 z} \\ \class{q1}{\widetilde{\mathbf{H}}_r} &= -\hat{\mathbf{y}}\ \frac{\Gamma E_0}{\eta_1}\ e^{+j\beta_1 z} \end{aligned}$$
:::
:::{step} The transmitted wave's amplitude $\tau E_0$ is unknown too.
:class: result
<img src="../../viz/img/L38-wave-t.svg"
     alt="The transmitted wave: E t points up along x, the direction of travel k points right along plus z, and H t points out of the page along plus y.">

$$\begin{aligned} \class{q2}{\widetilde{\mathbf{E}}_t} &= \hat{\mathbf{x}}\ \tau E_0\ e^{-j\beta_2 z} \\ \class{q1}{\widetilde{\mathbf{H}}_t} &= \hat{\mathbf{y}}\ \frac{\tau E_0}{\eta_2}\ e^{-j\beta_2 z} \end{aligned}$$
:::

We know the incident wave, with amplitude $E_0$, and write the other two with
unknown amplitudes. The **reflection coefficient** $\Gamma$ is the ratio of the
reflected electric field to the incident electric field at the boundary, and
the **transmission coefficient** $\tau$ is the ratio of the transmitted
electric field to the incident electric field there. The three figures draw
each wave's electric field in teal, its magnetic field in purple, and its
direction of travel $\hat{\mathbf{k}}$. In every one, the fingers of the right
hand pointed along $\mathbf{E}$ and curled toward $\mathbf{H}$ leave the thumb
along $\hat{\mathbf{k}}$. The reflected wave travels in $-z$, so its phase term
is $e^{+j\beta_1 z}$, and with $\hat{\mathbf{k}} = -\hat{\mathbf{z}}$ its
magnetic field is

$$\widetilde{\mathbf{H}}_r = \frac{1}{\eta_1}\left(-\hat{\mathbf{z}}\right)\times\hat{\mathbf{x}}\ \Gamma E_0\ e^{+j\beta_1 z} = -\hat{\mathbf{y}}\ \frac{\Gamma E_0}{\eta_1}\ e^{+j\beta_1 z}$$

The reflected and transmitted
electric fields stay along $\hat{\mathbf{x}}$: the boundary conditions below
act on each component separately, and nothing in them produces a $y$
component from an $x$ one. The total field in medium 1 is the sum of the
incident and reflected waves; in medium 2 it is the transmitted wave alone.
::::

::::{frame} Boundary Conditions for Changing Fields
:class: math-under

:::{present}
<img src="../../viz/img/L38-loop.svg"
     alt="The boundary at z equals zero with medium 1 on the left and medium 2 on the right. A thin rectangular loop of length W along x and width h along z straddles the boundary; we go around it up in medium 1 and down in medium 2. The tangential electric field E t1 in medium 1 and E t2 in medium 2 both point up along x."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A changing magnetic field creates an electric field that curls around it. We add $\class{q2}{\mathbf{E}}$ up around a thin $\class{q1}{\text{loop}}$ that straddles the boundary.
$$\left(\class{q2}{E_{t1}} - \class{q2}{E_{t2}}\right) W = -\frac{d}{dt}\left(B_\perp W h\right)$$
:::
:::{step} The flux is proportional to the loop's area $Wh$ and vanishes as $h \to 0$, so tangential $\class{q2}{\mathbf{E}}$ is continuous: $E_{t1} = E_{t2}$.
:::
:::{step} Where current flows, $\mathbf{H}$ curls. Of the surface current and the displacement current through the loop, only the surface current survives.
$$H_{t1} - H_{t2} = J_s$$
:::
:::{step} Between two dielectrics $J_s = 0$, so tangential $\mathbf{H}$ is continuous too. At normal incidence every field is tangential.
:class: result
:::
:::{takeaway}
The static conditions of Lessons 24 and 31 hold at every instant for changing fields.
:::

Lessons 24 and 31 derived the tangential conditions for static fields from a
thin rectangular loop that straddles the boundary. The figure draws that loop,
in purple, for today's boundary: its long sides, of length $W$, run along
$\hat{\mathbf{x}}$, tangent to the boundary, one in each medium, and its short
sides, of length $h$, cross the boundary. With time-varying fields the two laws
gain a term each. Faraday's law, from Lesson 33, adds the rate of change of the
magnetic flux through the loop; the Ampere–Maxwell law, from Lessons 33 and 34,
adds the displacement current through it:

$$\begin{aligned} \left(E_{t1} - E_{t2}\right) W &= -\frac{d}{dt}\left(B_\perp W h\right) \to 0 \\ \left(H_{t1} - H_{t2}\right) W &= J_s W + \frac{d}{dt}\left(D_\perp W h\right) \to J_s W \end{aligned}$$

The loop stands on edge across the boundary, so the flux through it comes from
$B_\perp$ and $D_\perp$, the components perpendicular to the plane of the loop.
These are tangential to the boundary, not the normal components $B_n$ and $D_n$
of Lessons 24 and 31. Both new terms are proportional to the loop's area $Wh$,
and the fields in them stay finite, so both vanish as $h \to 0$, just as the
two short sides of the loop did. The static conditions therefore hold unchanged
at every instant: tangential $\mathbf{E}$ is continuous, and tangential
$\mathbf{H}$ jumps only by a surface current. Between two ordinary dielectrics
$J_s = 0$, so tangential $\mathbf{H}$ is continuous too. At normal incidence
every field is tangential, so these two conditions are all we need.
::::

::::{frame} Solving for the Coefficients
:class: chain

:::{step} At $z = 0$ every phase term equals one. Tangential $\mathbf{E}$ is continuous, so incident plus reflected equals transmitted.
$$E_0 + \Gamma E_0 = \tau E_0$$
:::
:::{step} Tangential $\mathbf{H}$ is continuous, with $J_s = 0$. The reflected wave's $\mathbf{H}$ points the other way, so it subtracts.
$$\frac{E_0}{\eta_1}\left(1 - \Gamma\right) = \frac{\tau E_0}{\eta_2}$$
:::
:::{step} We divide out $E_0$ and substitute $\tau = 1 + \Gamma$ from the first equation.
$$\eta_2\left(1 - \Gamma\right) = \eta_1\left(1 + \Gamma\right)$$
:::
:::{step} Collecting the $\Gamma$ terms gives the **reflection coefficient**. It is zero when $\eta_2 = \eta_1$.
$$\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$
:::
:::{step} Adding one gives the **transmission coefficient**.
:class: result
$$\tau = 1 + \Gamma = \frac{2\eta_2}{\eta_2 + \eta_1}$$
:::

At $z = 0$ every phase term equals one. The first line is the continuity of
tangential $\mathbf{E}$: the $x$ component just left of the boundary, incident
plus reflected, equals the $x$ component just right of it, the transmitted
wave. The second line is the continuity of tangential $\mathbf{H}$: the $y$
component in medium 1 is $E_0/\eta_1$ from the incident wave minus
$\Gamma E_0/\eta_1$ from the reflected wave, and it equals $\tau E_0/\eta_2$ in
medium 2. Dividing out $E_0$ and substituting $\tau = 1 + \Gamma$ from the
first line into the second leaves one equation in $\Gamma$. Collecting the
$\Gamma$ terms on one side gives
$\Gamma\left(\eta_2 + \eta_1\right) = \eta_2 - \eta_1$, and adding one gives
$\tau$. When the two media have the same intrinsic impedance, $\Gamma = 0$, and the
wave passes through as if the boundary were not there.
::::

::::{frame} A Boundary Acts Like a Load
:class: compare

:::{step} On Lesson 6's line, $\class{q2}{\widetilde{V}}$ and $\class{q1}{\widetilde{I}}$ are continuous at the load, and the load sets their ratio, $Z_L$.
<img src="../../viz/img/L38-tl-line.svg"
     alt="A two-wire line of characteristic impedance Z zero ends in a load Z L at z equals zero. The figure marks the voltage V between the wires at the load and the current I along the top wire.">

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$
:::
:::{step} At the boundary, tangential $\class{q2}{\widetilde{\mathbf{E}}}$ and $\class{q1}{\widetilde{\mathbf{H}}}$ are continuous, and medium 2 sets their ratio, $\eta_2$.
:class: result
<img src="../../viz/img/L38-tl-boundary.svg"
     alt="Medium 1 with intrinsic impedance eta 1 on the left and medium 2 with eta 2 on the right, meeting at z equals zero. At the boundary E points up along x and H points out of the page.">

$$\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$$
:::
:::{takeaway}
With $\eta_1$ for $Z_0$ and $\eta_2$ for $Z_L$, Lesson 6's standing wave, its ratio, and its split of power carry over. Both problems have $\tau = 1 + \Gamma$.
:::

The two results have the same form because each problem is the continuity of
two quantities whose ratio the termination sets. On the line, the voltage and
current are continuous at the load, and the load sets their ratio. At the
boundary, tangential $\mathbf{E}$ and $\mathbf{H}$ are continuous, and medium
2 sets their ratio. The figures draw the voltage and the electric field in
teal, and the current and the magnetic field in purple.

| Lesson 6: a line | Today: a boundary |
| :-- | :-- |
| $\widetilde{V}$, $\widetilde{I}$ | $\widetilde{E}_x$, $\widetilde{H}_y$ |
| $Z_0$ | $\eta_1$ |
| $Z_L$ | $\eta_2$ |
| $\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$ | $\Gamma = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$ |
| $\tau = 1 + \Gamma$ | $\tau = 1 + \Gamma$ |

Medium 2 acts as a load equal to its own intrinsic
impedance $\eta_2$, because the transmitted wave
travels away and never returns, just as an infinitely long line looks like its
characteristic impedance, as Lesson 5 showed. Everything Lesson 6 derived from
$\Gamma$ carries over: the standing wave, its ratio, and the split of power.
The relation $\tau = 1 + \Gamma$ is the same relation Lesson 6 found for the
voltage transmission coefficient of a line, whose
two-port counterpart, $S_{21}$, the teams measured on the bench in Lesson 16. For two nonmagnetic media, $\mu_1 = \mu_2 = \mu_0$, the
impedances go as $1/\sqrt{\epsilon_r}$, and

$$\Gamma = \frac{\sqrt{\epsilon_{r1}} - \sqrt{\epsilon_{r2}}}{\sqrt{\epsilon_{r1}} + \sqrt{\epsilon_{r2}}}$$
::::

::::{frame} Worked Example: Air to a Dielectric

:::{present}
<img src="../../viz/img/L38-example.svg"
     alt="The fields of the three waves at the boundary between air and a dielectric with relative permittivity 2. The electric fields are arrows to scale: incident 1.000 volt per meter up, reflected 0.172 volts per meter down, transmitted 0.828 volts per meter up. The magnetic fields all point out of the page: incident 2.65, reflected 0.455, and transmitted 3.11 milliamps per meter."
     style="max-width: 480px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A 1 GHz wave with $E_0 = 1$ V/m travels from air into a nonmagnetic dielectric with $\epsilon_{r2} = 2$.
$$\eta_2 = \frac{376.7}{\sqrt{2}} = 266.4\ \Omega$$
:::
:::{step} The reflected $\class{q2}{\mathbf{E}}$ is 17.2% of the incident field and inverted. The transmitted $\class{q2}{\mathbf{E}}$ is what remains.
$$\begin{aligned} \Gamma &= \frac{266.4 - 376.7}{266.4 + 376.7} = -0.172 \\ \tau &= 1 + \Gamma = 0.828 \end{aligned}$$
:::
:::{step} In medium 1 the two $\class{q1}{\mathbf{H}}$ add, because the reversed $\mathbf{H}$ and the negative $\Gamma$ cancel signs. The transmitted $\class{q1}{\mathbf{H}}$ equals their sum.
:class: result
$$\begin{aligned} H_{y1}(0) &= 2.65 + 0.455 = 3.11\ \text{mA/m} \\ H_{y2}(0) &= \frac{0.828}{266.4} = 3.11\ \text{mA/m} \end{aligned}$$
:::

:::{admonition} Worked example — the fields on both sides of the boundary
:class: tip
Medium 1 is free space, and medium 2 is a nonmagnetic dielectric with
$\epsilon_{r2} = 2$. The phase constants are
$\beta_1 = \omega\sqrt{\mu_0\epsilon_0} = 20.96$ rad/m and
$\beta_2 = \beta_1\sqrt{2} = 29.64$ rad/m, so the wavelength is 30.0 cm in air
and 21.2 cm in the dielectric. The impedances give $\Gamma = -0.172$: the
reflected electric field is 17.2% of the incident field and inverted at the
boundary, because medium 2 has the smaller impedance, like a load smaller than
$Z_0$ in Lesson 6. The transmitted field is $\tau E_0 = 0.828$ V/m. The figure
draws the three electric fields at the boundary to scale, in teal: the two in
medium 1 add to the one in medium 2.

The magnetic fields, in purple, check the second boundary condition. The
incident wave carries $E_0/\eta_1 = 2.65$ mA/m. The reflected wave carries
$-\Gamma E_0/\eta_1 = +0.455$ mA/m along $\hat{\mathbf{y}}$: the minus sign of
the reflected magnetic field and the minus sign of $\Gamma$ cancel. Their sum,
3.11 mA/m, equals the transmitted $\tau E_0/\eta_2 = 0.828/266.4 = 3.11$ mA/m,
so tangential $\mathbf{H}$ is continuous, as it must be. The transmitted
electric field is smaller than the incident one, but the transmitted magnetic
field is larger, because medium 2 has the lower impedance.
:::
::::

::::{frame} The Standing Wave in Medium 1

:::{present}
<img src="../../viz/img/L38-standing.svg"
     alt="The magnitude of the electric field against z in wavelengths of medium 1, for air into a dielectric with relative permittivity 2. In medium 1 the magnitude swings between E max, 1.172 times the incident amplitude, and E min, 0.828 times it, with a minimum at the boundary and every half wavelength to its left. In medium 2 the magnitude is constant at 0.828."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Medium 1 holds the incident wave plus the reflected wave.
$$\widetilde{E}_{x1}(z) = E_0\left(e^{-j\beta_1 z} + \Gamma e^{+j\beta_1 z}\right)$$
:::
:::{step} Factoring out $e^{-j\beta_1 z}$ leaves Lesson 6's expression for the voltage on a line.
$$\left\vert\class{q2}{\widetilde{E}_{x1}(z)}\right\vert = \left\vert E_0\right\vert\ \left\vert 1 + \Gamma e^{j2\beta_1 z}\right\vert$$
:::
:::{step} The magnitude swings between $\class{q1}{E_\text{max}}$ and $\class{q1}{E_\text{min}}$ every half wavelength.
$$\class{q1}{E_\text{max}}, \class{q1}{E_\text{min}} = \left\vert E_0\right\vert\left(1 \pm \vert\Gamma\vert\right)$$
:::
:::{step} Their ratio is the **standing wave ratio**.
:class: result
$$\text{SWR} = \frac{\class{q1}{E_\text{max}}}{\class{q1}{E_\text{min}}} = \frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert}$$
:::
:::{takeaway}
Air to $\epsilon_{r2} = 2$: SWR $= 1.41$, with a minimum at the boundary because $\eta_2 < \eta_1$.
:::

The total electric field in medium 1 is the incident wave plus the reflected
wave. Factoring out $e^{-j\beta_1 z}$, whose magnitude is one, leaves the same
expression Lesson 6 found for the voltage on a terminated line, and Lesson 6's
expansion of its squared magnitude carries over line for line. The magnitude
swings between $E_\text{max}$, where the two waves add in phase, and
$E_\text{min}$, where they subtract, and the pattern repeats every half
wavelength in medium 1. The ratio of the two is the **standing wave ratio**.
The figure plots the magnitude for the worked example, in teal, with the two
extremes in purple. For two lossless media $\Gamma$ is real. When
$\eta_2 < \eta_1$, $\Gamma$ is negative, and the field has a minimum at the
boundary; when $\eta_2 > \eta_1$, it has a maximum there. In the worked example
the field runs from 0.828 V/m at the boundary to 1.172 V/m a quarter
wavelength, 7.5 cm, to the left, and the SWR equals
$\eta_1/\eta_2 = \sqrt{2}$, just as the VSWR of a real load equals $Z_0/Z_L$
when the load is smaller than $Z_0$. Medium 2 holds a single traveling wave, so
its field magnitude is the same everywhere.
::::

::::{frame} Explore: A Wave at a Boundary
:class: viz-frame

:::{present}
<iframe src="../../viz/normal-incidence.html"
        width="100%" height="519"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Electric field of a plane wave at normal incidence on a boundary between two dielectrics, with an option for a perfect conductor"
        data-autosize>
</iframe>
:::

The widget sends a 1 V/m plane wave from medium 1, on the left, into medium 2,
on the right, both nonmagnetic, with relative permittivities you set with the
two sliders. The horizontal axis is position in wavelengths of medium 1. The
dashed curves are the envelope of the electric field, and the solid curve is
the field at one instant; turn on **Animate** to watch it move inside the
envelope, and turn on **Incident + reflected** to see the two waves that add in
medium 1. Start at the worked example, $\epsilon_{r1} = 1$ and
$\epsilon_{r2} = 2$, and confirm $\Gamma = -0.172$ and an SWR of 1.41, with
the minima, the navy dots, at the boundary and every half wavelength to the
left. Raise $\epsilon_{r2}$ and watch the wavelength in medium 2 shrink and
the reflection grow. Then swap the media, $\epsilon_{r1} = 2$ and
$\epsilon_{r2} = 1$: $\Gamma$ becomes $+0.172$, the maximum moves to the
boundary, and $\tau = 1.172$ exceeds one. The vertical axis reads in V/m,
so you can read the envelope's extremes, $1 + \vert\Gamma\vert$ and
$1 - \vert\Gamma\vert$, off the plot. Turn on **Perfect conductor** to replace
medium 2 with a metal wall: $\Gamma$ becomes $-1$, the field is zero at the
wall, and the envelope becomes the pure standing wave that this lesson derives
below for a perfect conductor.
::::

::::{frame} Poynting's Theorem
:class: chain

:::{step} We name the vector $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ and expand its divergence with the product rule for a cross product, a vector identity.
$$\nabla\cdot\mathbf{S} = \mathbf{H}\cdot\nabla\times\mathbf{E} - \mathbf{E}\cdot\nabla\times\mathbf{H}$$
:::
:::{step} Faraday's law, from Lesson 33, and the Ampere–Maxwell law, from Lesson 34, replace the two curls.
$$\nabla\cdot\mathbf{S} = -\mathbf{H}\cdot\frac{\partial\mathbf{B}}{\partial t} - \mathbf{E}\cdot\frac{\partial\mathbf{D}}{\partial t} - \mathbf{E}\cdot\mathbf{J}$$
:::
:::{step} In a linear medium $\mathbf{B} = \mu\mathbf{H}$, so the first term is a time derivative. The $\mathbf{D}$ term follows the same way.
$$\mathbf{H}\cdot\frac{\partial\mathbf{B}}{\partial t} = \frac{\partial}{\partial t}\left(\frac{1}{2}\mu H^2\right)$$
:::
:::{step} Lesson 27's $\mathbf{J} = \sigma\mathbf{E}$ turns the last term into heat, and $w = \frac{1}{2}\epsilon E^2 + \frac{1}{2}\mu H^2$ is the stored energy density.
:class: result
$$\nabla\cdot\mathbf{S} = -\frac{\partial w}{\partial t} - \sigma E^2$$
:::

To count the power in each wave, we need the power a field carries, and
Maxwell's equations supply it. The first line is a vector identity, the
product rule for the divergence of a cross product. In Cartesian components,

$$\begin{aligned} \nabla\cdot\left(\mathbf{E}\times\mathbf{H}\right) &= \partial_x\left(E_yH_z - E_zH_y\right) \\ &\quad + \partial_y\left(E_zH_x - E_xH_z\right) \\ &\quad + \partial_z\left(E_xH_y - E_yH_x\right) \end{aligned}$$

and applying the product rule to each of the six terms gives twelve terms, which regroup into the components of
$\mathbf{H}\cdot\nabla\times\mathbf{E}$ and $-\mathbf{E}\cdot\nabla\times\mathbf{H}$.
The second line substitutes Faraday's law,
$\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ from Lesson 33, and
the Ampere–Maxwell law,
$\nabla\times\mathbf{H} = \mathbf{J} + \partial\mathbf{D}/\partial t$ from
Lesson 34. In a linear medium $\mathbf{B} = \mu\mathbf{H}$, so
$\mathbf{H}\cdot\partial\mathbf{B}/\partial t = \partial\left(\frac{1}{2}\mu H^2\right)/\partial t$,
the same step turns the $\mathbf{D}$ term into
$\partial\left(\frac{1}{2}\epsilon E^2\right)/\partial t$, and Lesson 27's
$\mathbf{J} = \sigma\mathbf{E}$ turns $\mathbf{E}\cdot\mathbf{J}$ into
$\sigma E^2$. The sum $w = \frac{1}{2}\epsilon E^2 + \frac{1}{2}\mu H^2$ is the
energy the electric and magnetic fields store in each cubic meter.
::::

::::{frame} Power Through a Closed Surface
:class: math-under

:::{present}
<img src="../../viz/img/L38-volume.svg"
     alt="A volume V bounded by a closed surface S. Arrows of the Poynting vector point inward through the surface from every side. Inside, the power raises the stored energy w or becomes heat, sigma E squared."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We integrate over a volume $V$. Lesson 17's divergence theorem turns the left side into the flow of $\class{q2}{\mathbf{S}}$ through the closed surface $\class{q1}{S}$.
$$-\oint_{\class{q1}{S}} \class{q2}{\mathbf{S}}\cdot d\mathbf{s} = \frac{d}{dt}\int_V w\ dv + \int_V \sigma E^2\ dv$$
:::
:::{step} The right side is the rise in the stored energy plus the power the conductivity turns into heat.
:::
:::{step} By conservation of energy, the left side is the power that enters $V$ through $\class{q1}{S}$.
:::
:::{step} The **Poynting vector** is therefore the power per unit area the fields carry, in W/m², and it points the way the power flows.
:class: result
$$\class{q2}{\mathbf{S}} = \mathbf{E}\times\mathbf{H}$$
:::

Integrating over a volume $V$ and applying the divergence theorem
of Lesson 17 to the left side gives the integral form, **Poynting's theorem**. The
first term on the right is the rate of increase of the energy $w$ stored in
the electric and magnetic fields, and the second is the power the conductivity
turns into heat. Conservation of energy then requires the left side to be the
power flowing into $V$ through its surface. The figure draws the surface in
purple and the vector that crosses it in teal. The vector
$\mathbf{S} = \mathbf{E}\times\mathbf{H}$, the **Poynting vector**, is
therefore the power per unit area the fields carry, in W/m², pointing the way
the power flows.
::::

::::{frame} Average Power of a Plane Wave

:::{present}
<img src="../../viz/img/L38-savg.svg"
     alt="Two plots against time over two periods. The upper plot shows E and H of a plane wave at one point, two cosines in phase. The lower plot shows their product S, which is never negative and swings between zero and its peak twice a period; a dashed line marks its average at half the peak."
     style="max-width: 480px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each field is the real part of its phasor times $e^{j\omega t}$: half the sum of that term and its conjugate.
$$\class{q2}{\mathbf{E}} = \frac{1}{2}\left(\widetilde{\mathbf{E}}e^{j\omega t} + \widetilde{\mathbf{E}}^*e^{-j\omega t}\right)$$
:::
:::{step} The product $\class{q2}{\mathbf{E}}\times\class{q1}{\mathbf{H}}$ has four terms. Two vary as $e^{\pm j2\omega t}$ and average to zero over a period.
:::
:::{step} The two constant terms are conjugates, so their sum is twice a real part, as for Lesson 7's line power.
$$\mathbf{S}_\text{avg} = \frac{1}{2}\text{Re}\left[\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^*\right]$$
:::
:::{step} For Lesson 37's plane wave $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$, so the power flows the way the wave travels.
:class: result
$$\mathbf{S}_\text{avg} = \hat{\mathbf{z}}\ \frac{\vert E_0\vert^2}{2\eta}$$
:::

For a field that varies as $\cos\omega t$, the useful number is the power
averaged over a period. Each field is $\text{Re}\left[\widetilde{\mathbf{A}}e^{j\omega t}\right]
= \frac{1}{2}\left(\widetilde{\mathbf{A}}e^{j\omega t} + \widetilde{\mathbf{A}}^*e^{-j\omega t}\right)$.
Multiplying two such fields gives four terms:

$$\begin{aligned} \mathbf{E}\times\mathbf{H} &= \frac{1}{4}\left(\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}\ e^{j2\omega t} + \widetilde{\mathbf{E}}^*\times\widetilde{\mathbf{H}}^*\ e^{-j2\omega t}\right) \\ &\quad + \frac{1}{4}\left(\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^* + \widetilde{\mathbf{E}}^*\times\widetilde{\mathbf{H}}\right) \end{aligned}$$

The terms in $e^{\pm j2\omega t}$ average to zero over a period. The two
constant terms are complex conjugates of each other, and a number plus its
conjugate is twice its real part, so

$$\mathbf{S}_\text{avg} = \frac{1}{4}\left(\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^* + \widetilde{\mathbf{E}}^*\times\widetilde{\mathbf{H}}\right) = \frac{1}{2}\text{Re}\left[\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^*\right]$$

This is the same step that gave Lesson 7's line power
$\frac{1}{2}\text{Re}\left[\widetilde{V}\widetilde{I}^*\right]$. For the plane
wave of Lesson 37, $\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^* =
\hat{\mathbf{x}}\times\hat{\mathbf{y}}\ \vert E_0\vert^2/\eta$, so the average
power density is $\vert E_0\vert^2/2\eta$ along
$\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$, the direction of
travel. The figure plots the two fields at one point, the electric field in
teal and the magnetic field in purple, and their product below them. In a
lossless medium the two fields are in phase, so the product is never negative:
it swings between zero and its peak twice a period, and its average is half
the peak.
::::

::::{frame} Power Reflected and Transmitted
:class: figure-first

:::{present}
<img src="../../viz/img/L38-power.svg"
     alt="Three wide arrows at the boundary between medium 1, with eta 1, and medium 2, with eta 2. The incident power density S i points toward the boundary, a narrower reflected S r points away from it in medium 1, and the transmitted S t continues into medium 2. The widths of the reflected and transmitted arrows add to the width of the incident arrow."
     style="max-width: 900px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each wave carries $\vert E\vert^2/2\eta$ with its own amplitude. The reflected wave shares the incident wave's impedance.
$$\frac{S_r}{S_i} = \vert\Gamma\vert^2$$
:::
:::{step} The transmitted wave travels in medium 2, so its fraction carries the ratio of the two impedances.
$$\frac{S_t}{S_i} = \frac{\eta_1}{\eta_2}\ \vert\tau\vert^2$$
:::
:::{step} Substituting $\Gamma$ and $\tau$, the two fractions add to one.
:class: result
$$\vert\Gamma\vert^2 + \frac{\eta_1}{\eta_2}\ \vert\tau\vert^2 = 1$$
:::
:::{takeaway}
The boundary has no thickness, so it stores and absorbs nothing. In the worked example 2.9% of the power reflects and 97.1% enters the dielectric.
:::

Each of the three waves carries the power density of the last frame with its
own amplitude and its own medium's impedance: $\vert E_0\vert^2/2\eta_1$ for
the incident wave, $\vert\Gamma E_0\vert^2/2\eta_1$ for the reflected
wave, and $\vert\tau E_0\vert^2/2\eta_2$ for the transmitted wave. Dividing by
the incident power density gives the two fractions. Substituting
$\Gamma$ and $\tau$,

$$\frac{S_r + S_t}{S_i} = \frac{\left(\eta_2 - \eta_1\right)^2 + 4\eta_1\eta_2}{\left(\eta_2 + \eta_1\right)^2}$$

and expanding the numerator,

$$\eta_2^2 - 2\eta_1\eta_2 + \eta_1^2 + 4\eta_1\eta_2 = \left(\eta_2 + \eta_1\right)^2$$

so the fractions add to one: the boundary has no thickness, so Poynting's
theorem leaves it no volume to store or absorb energy, and every watt that
arrives either reflects or passes through. The figure draws the three power
densities as arrows whose widths are not to scale; the reflected and
transmitted widths add to the incident width. In the worked example, 2.9% of the
power reflects and 97.1% enters the dielectric. The factor $\eta_1/\eta_2$ is
why $\tau$ can exceed one without creating power: in the swapped example,
$\tau = 1.172$, but the transmitted wave travels in the higher-impedance medium
and carries 97.1% of the power, the same split as before.
::::

::::{frame} Example Problem: Identify the Dielectric
:::{present}
A wave in air with $E_0 = 100$ V/m strikes a lossless, nonmagnetic dielectric head-on. The field in the air has SWR $= 2$, with a minimum at the boundary.

Find $\Gamma$, $\epsilon_{r2}$, and the transmitted field amplitude and power density.
:::

:::{admonition} Example problem — solution
:class: tip
The SWR gives the magnitude of the reflection coefficient, as it did on a
line in Lesson 6:

$$\begin{aligned} \text{SWR} &= \frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert} \\ \vert\Gamma\vert &= \frac{\text{SWR} - 1}{\text{SWR} + 1} = \frac{2 - 1}{2 + 1} = \frac{1}{3} \end{aligned}$$

Both media are lossless, so $\Gamma$ is real. A minimum at the boundary means
the reflected field subtracts from the incident field there, so
$\Gamma = -1/3$. We solve this lesson's reflection coefficient for $\eta_2$,
and $\eta_2$ gives the permittivity:

$$\begin{aligned} \Gamma &= \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1} \\ \eta_2 &= \eta_1\ \frac{1 + \Gamma}{1 - \Gamma} = 376.7 \times \frac{2/3}{4/3} = 188.4\ \Omega \\ \sqrt{\epsilon_{r2}} &= \frac{\eta_0}{\eta_2} = 2.00 \\ \epsilon_{r2} &= 4.00 \end{aligned}$$

The transmission coefficient and the transmitted field amplitude are

$$\begin{aligned} \tau &= 1 + \Gamma = \frac{2}{3} \\ \tau E_0 &= 66.7\ \text{V/m} \end{aligned}$$

The incident power density is

$$S_i = \frac{\vert E_0\vert^2}{2\eta_1} = \frac{100^2}{2 \times 376.7} = 13.3\ \text{W/m}^2$$

The boundary reflects $\vert\Gamma\vert^2 = 1/9$ of it, which is $11.1\%$, and
the other $88.9\%$ enters the dielectric:

$$S_t = \left(1 - \vert\Gamma\vert^2\right)S_i = 0.889 \times 13.3 = 11.8\ \text{W/m}^2$$

We check this value with the transmitted wave alone:

$$\frac{\vert\tau E_0\vert^2}{2\eta_2} = \frac{66.7^2}{2 \times 188.4} = 11.8\ \text{W/m}^2$$

The transmitted field is two-thirds of the incident field, but it carries
eight-ninths of the power, because medium 2 has half the intrinsic impedance
of air.
:::
::::

::::{frame} A Conductor Reflects Everything

:::{present}
<img src="../../viz/img/L38-pec.svg"
     alt="The magnitudes of E and H in front of a perfect conductor at z equals zero, plotted against z in wavelengths. The electric field magnitude, solid, is zero at the conductor and every half wavelength to the left, and reaches 2 midway between. The magnetic field magnitude, dashed, is 2 at the conductor and zero a quarter wavelength away."
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 24 showed that $\mathbf{E} = 0$ inside a perfect conductor. Tangential $\mathbf{E}$ is continuous, so the total field at the wall is zero.
$$E_0\left(1 + \Gamma\right) = 0, \qquad \Gamma = -1$$
:::
:::{step} The incident and reflected $\class{q2}{\mathbf{E}}$ subtract, and $e^{-j\theta} - e^{+j\theta} = -2j\sin\theta$.
$$\class{q2}{\widetilde{\mathbf{E}}_1} = -\hat{\mathbf{x}}\ 2jE_0\sin\beta_1 z$$
:::
:::{step} The two $\class{q1}{\mathbf{H}}$ add, and $e^{-j\theta} + e^{+j\theta} = 2\cos\theta$.
$$\class{q1}{\widetilde{\mathbf{H}}_1} = \hat{\mathbf{y}}\ \frac{2E_0}{\eta_1}\cos\beta_1 z$$
:::
:::{step} $\class{q2}{\mathbf{E}}$ is zero at the wall and every half wavelength from it, and $\class{q1}{\mathbf{H}}$ is largest at the wall.
:class: result
:::
:::{takeaway}
This is the short circuit of Lesson 6: the two waves form a pure standing wave.
:::

Lesson 24 showed that the electric field inside a perfect conductor is zero, so
the tangential electric field just outside it must be zero too. With no
transmitted wave, the first boundary condition becomes $E_0(1 + \Gamma) = 0$,
and $\Gamma = -1$, the same result as a short circuit on a line. The formula
agrees: Lesson 37's intrinsic impedance of a lossy medium,
$\eta = \sqrt{j\omega\mu/(\sigma + j\omega\epsilon)}$, goes to zero as
$\sigma \to \infty$, so $\eta_2 = 0$. The incident and reflected waves form a
pure standing wave:

$$\begin{aligned} \widetilde{\mathbf{E}}_1 &= \hat{\mathbf{x}}\ E_0\left(e^{-j\beta_1 z} - e^{+j\beta_1 z}\right) = -\hat{\mathbf{x}}\ 2jE_0\sin\beta_1 z \\ \widetilde{\mathbf{H}}_1 &= \hat{\mathbf{y}}\ \frac{E_0}{\eta_1}\left(e^{-j\beta_1 z} + e^{+j\beta_1 z}\right) = \hat{\mathbf{y}}\ \frac{2E_0}{\eta_1}\cos\beta_1 z \end{aligned}$$

Using $e^{-j\theta} - e^{+j\theta} = -2j\sin\theta$ and
$e^{-j\theta} + e^{+j\theta} = 2\cos\theta$ gives the two total fields. The
figure plots their magnitudes, the electric field in teal in units of $E_0$
and the magnetic field in purple in units of $E_0/\eta_1$: the electric field
is zero at the wall and every half wavelength away, and the magnetic field is
largest at the wall.
::::

::::{frame} The Wall Carries a Surface Current
:class: math-under

:::{present}
<img src="../../viz/img/L38-surface-current.svg"
     alt="The wall of a perfect conductor at z equals zero, with medium 1 on the left. The normal n points from the wall into medium 1, along minus z. The magnetic field H 1 just outside the wall points out of the page, along plus y. The surface current J s runs up the wall, along plus x. Inside the conductor E and H are zero."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Tangential $\class{q1}{\mathbf{H}}$ falls from $2E_0/\eta_1$ to zero across the wall. Lesson 31's condition allows that only with a surface current.
$$\mathbf{J}_s = \hat{\mathbf{n}}\times\class{q1}{\widetilde{\mathbf{H}}_1(0)}$$
:::
:::{step} $\hat{\mathbf{n}}$ points into medium 1, along $-\hat{\mathbf{z}}$. With the right hand's fingers along $\hat{\mathbf{n}}$, curled toward $\class{q1}{\mathbf{H}}$, the thumb points along $\hat{\mathbf{x}}$.
$$\mathbf{J}_s = \hat{\mathbf{x}}\ \frac{2E_0}{\eta_1}$$
:::
:::{step} This current is the source of the reflected wave, as Lesson 30's current sheet is the source of the field on both sides.
:::
:::{step} No power flows on average. $\mathbf{E}$ and $\mathbf{H}$ are a quarter period apart, so $\widetilde{\mathbf{E}}_1\times\widetilde{\mathbf{H}}_1^*$ is imaginary.
:class: result
:::

The tangential magnetic field drops from $2E_0/\eta_1$ to zero
across the wall, which Lesson 31's condition allows only with a surface
current. With $\hat{\mathbf{n}} = -\hat{\mathbf{z}}$ pointing from the
conductor into medium 1 and $\mathbf{H}_2 = 0$, that current is

$$\mathbf{J}_s = \hat{\mathbf{n}}\times\widetilde{\mathbf{H}}_1(0) = \left(-\hat{\mathbf{z}}\right)\times\hat{\mathbf{y}}\ \frac{2E_0}{\eta_1} = \hat{\mathbf{x}}\ \frac{2E_0}{\eta_1}$$

which is 5.31 mA/m for $E_0 = 1$ V/m. The figure draws the three vectors: the
normal pointing left, the magnetic field, in purple, out of the page, and the
current up the wall. The wave drives this current in the surface of the
conductor, and the current is the source of the reflected wave, as the current
sheet of Lesson 30 is the source of the field on both of its sides.

In the time domain, with $E_0$ real,
$\mathbf{E} = \hat{\mathbf{x}}\ 2E_0\sin(\beta_1 z)\sin(\omega t)$ and
$\mathbf{H} = \hat{\mathbf{y}}\ (2E_0/\eta_1)\cos(\beta_1 z)\cos(\omega t)$.
The two are a quarter period apart, so the Poynting vector averages to zero
and no power flows. In phasor form, $\widetilde{\mathbf{E}}_1$ carries the
factor $-2j$ and $\widetilde{\mathbf{H}}_1$ is real, so
$\widetilde{\mathbf{E}}_1\times\widetilde{\mathbf{H}}_1^*$ is imaginary and
its real part is zero: the reflected wave carries back everything the incident
wave brings.
::::

::::{frame} A Lossy Second Medium
:class: figure-first

:::{present}
<img src="../../viz/img/L38-seawater.svg"
     alt="Left: a boundary between air and seawater. Of the incident power, 100 percent, 99.0 percent reflects back into the air and 1.0 percent enters the water. Right: the magnitude of the electric field in the water against depth in centimeters, an exponential decay that reaches 1 over e of its surface value at the skin depth, 25 centimeters."
     style="max-width: 900px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The algebra never required a real $\eta$. Seawater at 1 MHz, with $\sigma = 4$ S/m and $\epsilon_r = 81$, has Lesson 37's complex impedance.
$$\eta_2 = 1.40\angle 45^\circ\ \Omega$$
:::
:::{step} That is tiny beside the $376.7\ \Omega$ of air, so $\Gamma$ is close to the $-1$ of a perfect conductor.
$$\Gamma = 0.995\angle 179.7^\circ$$
:::
:::{step} The water reflects 99.0% of the power. The other 1.0% enters and decays with Lesson 36's skin depth $\class{q1}{\delta}$.
:class: result
$$\vert\Gamma\vert^2 = 0.990, \qquad \class{q1}{\delta} = 25\ \text{cm}$$
:::

Nothing in the boundary-condition algebra required $\eta$ to be real, so the
same $\Gamma$ and $\tau$ hold when medium 2 is lossy, with the complex
intrinsic impedance of Lesson 37,
$\eta_2 = \sqrt{j\omega\mu/(\sigma + j\omega\epsilon)}$. Seawater at
1 MHz has $\sigma/(\omega\epsilon) = 888$, so it is a good conductor in the
sense of Lessons 33 and 36, $\sigma/(\omega\epsilon) \gg 1$, and its impedance is about $1.40\ \Omega$ at a phase of $45^\circ$,
tiny next to the $376.7\ \Omega$ of air:

$$\Gamma = \frac{\eta_2 - 376.7}{\eta_2 + 376.7} = 0.995\angle 179.7^\circ, \qquad \vert\Gamma\vert^2 = 0.990$$

The water reflects 99.0% of the
incident power, with $\Gamma$ close to the $-1$ of a perfect conductor. By the
same energy argument as before, the other 1.0% crosses the boundary, and the
water absorbs it as the wave decays with the skin depth
$\delta = 1/\sqrt{\pi f\mu\sigma} = 25$ cm that Lesson 36 derived. The right
side of the figure plots that decay, with the skin depth in purple. A
submarine at depth is hard to reach by radio for both reasons at once: little
power enters the water, and what enters decays quickly.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Normal incidence | Wave travels along the boundary's normal | Every field is tangential |
| Boundary conditions | Hold for changing fields too | Tangential $\mathbf{E}$ and $\mathbf{H}$ continuous ($J_s = 0$) |
| $\Gamma$ | Reflected over incident $E$ at the boundary | $\frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}$ |
| $\tau$ | Transmitted over incident $E$ at the boundary | $1 + \Gamma = \frac{2\eta_2}{\eta_2 + \eta_1}$ |
| Line analogy | $Z_0 \to \eta_1$, $Z_L \to \eta_2$ | Lesson 6's results carry over |
| Nonmagnetic media | $\eta \propto 1/\sqrt{\epsilon_r}$ | $\Gamma = \frac{\sqrt{\epsilon_{r1}} - \sqrt{\epsilon_{r2}}}{\sqrt{\epsilon_{r1}} + \sqrt{\epsilon_{r2}}}$ |
| SWR | $E_\text{max}/E_\text{min}$ in medium 1 | $\frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert}$ |
| Poynting vector | Power per unit area, from Poynting's theorem | $\mathbf{S} = \mathbf{E}\times\mathbf{H}$, $\mathbf{S}_\text{avg} = \frac{1}{2}\text{Re}\left[\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^*\right]$ |
| Plane-wave power | Average power density | $\vert E_0\vert^2/2\eta$ along $\hat{\mathbf{k}}$ |
| Power | Reflected and transmitted fractions | $\vert\Gamma\vert^2$ and $\frac{\eta_1}{\eta_2}\vert\tau\vert^2$, summing to 1 |
| Perfect conductor | $\eta_2 = 0$ | $\Gamma = -1$, $\mathbf{J}_s = \hat{\mathbf{x}}\ 2E_0/\eta_1$ |
| Air to $\epsilon_r = 2$ | Worked example | $\Gamma = -0.172$, $\tau = 0.828$, 2.9% reflected |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L38_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L38_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 39**: the wave arrives at an angle; phase matching gives Snell's law, and the TE case.
- **Lesson 40**: the TM case, the Brewster angle, and total internal reflection.
:::

Today the wave struck the boundary along its normal, so the electric field was
tangential to the boundary whatever its direction in the $xy$ plane, and one
$\Gamma$ served every polarization. When the wave arrives at an angle, the
reflected and transmitted waves leave at angles of their own, and the
direction of the electric field matters. Lesson 39 matches the phase of the
three waves along the boundary to find those angles, which gives Snell's law,
and solves the **transverse electric** case, with the electric field parallel
to the boundary. Lesson 40 solves the **transverse magnetic** case and finds
the angle at which a TM wave does not reflect at all.

Before Lesson 39, read sections 5.6 and 5.7 of Ellingson, *Electromagnetics*,
Vol. 2.
::::
