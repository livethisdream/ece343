---
frame_view: true
---

# L6 - Coaxial Lines, Reflection Coefficient, and VSWR

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Coaxial Lines, Reflection Coefficient, and VSWR</h1>

<div class="title-rule"></div>

Today we terminate the line and find out how much of the wave comes back.

Module 1: Foundations · Lesson 6

<div class="title-hero"><img src="../../viz/img/L06-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 1">
  <li>I can explain the physical meaning of and calculate the following quantities: propagation constant, phase constant, attenuation constant, characteristic impedance, VSWR, reflection coefficient, and transmission coefficient.</li>
  <li>I can use the transmission line equation to calculate the voltage/current at an arbitrary point on a specified transmission line.</li>
</ol>

:::{depth}
Lesson 5 gave us a wave on an infinitely long line, described by its
propagation constant and its characteristic impedance. Real lines end, and
whatever sits at the end decides what happens next. Today we compute the
characteristic impedance of the most common real line, coaxial cable, and then
terminate a line in a load. The load sets the **reflection coefficient**, the
ratio of the wave that comes back to the wave that arrived. The incident and
reflected waves add along the line to form a **standing wave**, and the ratio of
its largest voltage to its smallest, the **VSWR**, is the number every
datasheet and every network analyzer quotes for a match.
:::
::::

::::{frame} Where We Were
:class: figure-first

:::{present}
<img src="../../viz/img/L06-two-waves.svg"
     alt="A source, a transmission line of characteristic impedance Z0, and a load at z equals zero; an arrow labeled V0 plus points along the line toward the load and an arrow labeled V0 minus points back toward the source"
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} **Lessons 4 and 5:** on a lossless line, $\gamma = j\beta$, the voltage is a wave toward the load plus a wave toward the source.
$$\widetilde{V}(z) = \class{q1}{V_0^+ e^{-j\beta z}} + \class{q2}{V_0^- e^{+j\beta z}}$$
:::
:::{step} Each wave carries a current equal to its voltage divided by the **characteristic impedance** $Z_0$.
$$\widetilde{I}(z) = \class{q1}{\frac{V_0^+}{Z_0} e^{-j\beta z}} - \class{q2}{\frac{V_0^-}{Z_0} e^{+j\beta z}}, \qquad Z_0 = \sqrt{\frac{L'}{C'}}$$
:::

Lesson 4 solved the telegrapher's equations, and Lesson 5 read the physics out
of the solution. On a lossless line the voltage is the sum of two waves: one
with amplitude $V_0^+$ traveling in the $+z$ direction, toward the load, and
one with amplitude $V_0^-$ traveling in the $-z$ direction, back toward the
source. Each wave carries a current equal to its voltage divided by the
**characteristic impedance** $Z_0$. The minus sign on the second current term
appears because the backward wave carries its current in the $-z$ direction.
The figure draws the two waves as arrows on the line. Until today, nothing
set the size of $V_0^-$. The load does.
::::

::::{frame} The Ratio b/a Sets the Impedance of a Coaxial Line
:::{present}
<img src="../../viz/img/L06-coax.svg"
     alt="Cross section of a coaxial line with inner radius a and outer radius b: the magnetic field H circles the inner conductor and the electric field E points radially from the inner conductor to the shield"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The magnetic field $\class{q1}{\mathbf{H}}$ circles the inner conductor and sets the inductance per meter, which Module 3 derives.
$$L' = \frac{\mu}{2\pi} \ln\frac{b}{a}$$
:::
:::{step} The radial electric field $\class{q2}{\mathbf{E}}$ between the conductors sets the capacitance per meter, which Lesson 25 derives.
$$C' = \frac{2\pi\epsilon}{\ln(b/a)}$$
:::
:::{step} We divide the two and take the square root to find the characteristic impedance.
:class: result
$$Z_0 = \sqrt{\frac{L'}{C'}} = \frac{\eta}{2\pi} \ln\frac{b}{a} \approx \frac{60\ \Omega}{\sqrt{\epsilon_r}} \ln\frac{b}{a}$$
:::
:::{takeaway}
$Z_0$ depends on the logarithm of $b/a$, so it changes slowly with the dimensions: doubling $b/a$ adds only $41.6\ \Omega/\sqrt{\epsilon_r}$.
:::

Lesson 3 introduced the coaxial line, an inner conductor of radius $a$ inside
a shield of radius $b$, and quoted its per-unit-length inductance and
capacitance. Deriving them requires the fields between the conductors:
Lesson 25 derives $C'$ from Gauss's law, and Module 3 derives $L'$ from
Ampere's law. Here we use the results. The figure shows both fields in the
cross section. The inductance comes from the magnetic field that circles the
inner conductor, and the capacitance comes from the radial electric field
between the conductors, so both depend only on the ratio $b/a$ and on the
material between them. For inner radius $a$, outer radius $b$, and a dielectric
of permittivity $\epsilon$ and permeability $\mu$:

$$\begin{aligned} L' &= \frac{\mu}{2\pi} \ln\frac{b}{a} \\ C' &= \frac{2\pi\epsilon}{\ln(b/a)} \end{aligned}$$

Dividing the two and taking the square root gives the characteristic
impedance:

$$Z_0 = \sqrt{\frac{L'}{C'}} = \sqrt{\frac{\mu}{\epsilon}}\ \frac{\ln(b/a)}{2\pi} = \frac{\eta}{2\pi} \ln\frac{b}{a}$$

The $\eta$ in that result is the wave impedance of the dielectric,
$\eta = \eta_0/\sqrt{\epsilon_r}$ with $\eta_0 \approx 377\ \Omega$, and for a
nonmagnetic dielectric the expression simplifies to the $60\ \Omega$ form.
Because $Z_0$ depends on the logarithm of $b/a$, it changes slowly with the
dimensions: doubling $b/a$ adds only $41.6\ \Omega/\sqrt{\epsilon_r}$.
::::

::::{frame} Worked Example: RG-58
:class: chain

:::{step} RG-58 has an inner radius $a = 0.405$ mm and a dielectric radius $b = 1.475$ mm, and we take the logarithm of their ratio.
$$\ln\frac{b}{a} = \ln\frac{1.475}{0.405} = \ln 3.64 = 1.293$$
:::
:::{step} With polyethylene, $\epsilon_r = 2.25$, the characteristic impedance is close to the cable's nominal $50\ \Omega$.
:class: result
$$Z_0 = \frac{60}{\sqrt{2.25}} \times 1.293 = 40 \times 1.293 = 51.7\ \Omega$$
:::
:::{step} The same logarithm gives the inductance and the capacitance per meter.
$$L' = 259\ \text{nH/m}, \qquad C' = 96.8\ \text{pF/m}$$
:::
:::{step} The wave travels at two-thirds of the speed of light.
$$v_p = \frac{1}{\sqrt{L'C'}} = \frac{c}{\sqrt{\epsilon_r}} = 2.0 \times 10^8\ \text{m/s}$$
:::

:::{admonition} Worked example — the characteristic impedance of RG-58
:class: tip
RG-58 has an inner conductor of radius $a = 0.405\ \text{mm}$ and a solid
polyethylene dielectric, $\epsilon_r = 2.25$, out to $b = 1.475\ \text{mm}$.
The figure draws the cross section to scale.

<img src="../../viz/img/L06-rg58.svg"
     alt="Cross section of RG-58 coaxial cable drawn to scale: inner conductor radius a equals 0.405 millimeters, dielectric outer radius b equals 1.475 millimeters, polyethylene dielectric with relative permittivity 2.25"
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">

The ratio of the radii and its logarithm are

$$\ln\frac{b}{a} = \ln\frac{1.475}{0.405} = \ln 3.64 = 1.293$$

so the characteristic impedance is

$$Z_0 = \frac{60}{\sqrt{2.25}} \times 1.293 = 40 \times 1.293 = 51.7\ \Omega$$

which is why the cable is sold as $50\ \Omega$ line. The per-unit-length values
are

$$\begin{aligned} L' &= \frac{4\pi \times 10^{-7}}{2\pi} \times 1.293 = 259\ \text{nH/m} \\ C' &= \frac{2\pi \times 2.25 \times 8.854 \times 10^{-12}}{1.293} = 96.8\ \text{pF/m} \end{aligned}$$

and the phase velocity is

$$v_p = \frac{1}{\sqrt{L'C'}} = \frac{c}{\sqrt{\epsilon_r}} = \frac{3 \times 10^8}{1.5} = 2.0 \times 10^8\ \text{m/s}$$

These are the RG-58 numbers Lesson 3 used.
:::
::::

::::{frame} The Load Sets the Reflected Wave
:::{present}
<img src="../../viz/img/L06-load.svg"
     alt="The end of a transmission line of characteristic impedance Z0 with a load ZL at z equals zero; the incident wave V0 plus points toward the load, the reflected wave V0 minus points away from it, and the load has voltage V of zero across it and current I of zero into it"
     style="max-width: 480px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} At the load, $z = 0$, every exponential equals one, so the voltage is the sum of the two amplitudes.
$$\widetilde{V}(0) = \class{q1}{V_0^+} + \class{q2}{V_0^-}$$
:::
:::{step} The reflected wave carries its current in the $-z$ direction, so the two currents subtract.
$$\widetilde{I}(0) = \frac{\class{q1}{V_0^+} - \class{q2}{V_0^-}}{Z_0}$$
:::
:::{step} The load obeys Ohm's law, which fixes the ratio of the two amplitudes.
:class: result
$$Z_L = \frac{\widetilde{V}(0)}{\widetilde{I}(0)} = Z_0 \frac{\class{q1}{V_0^+} + \class{q2}{V_0^-}}{\class{q1}{V_0^+} - \class{q2}{V_0^-}}$$
:::
:::{takeaway}
An incident wave alone has a voltage-to-current ratio of $Z_0$. Any load other than $Z_0$ needs a reflected wave to satisfy Ohm's law.
:::

Now we connect a load impedance $Z_L$ at $z = 0$, the convention from Lesson 3.
The load obeys Ohm's law: the voltage across it divided by the current through
it is $Z_L$. That voltage and current are the line's voltage and current at
$z = 0$, where every exponential in the wave solution equals one. So the load
fixes a relationship between the two wave amplitudes. A single incident wave,
with $V_0^- = 0$, has a voltage-to-current ratio of exactly $Z_0$, so it can
satisfy the load only when $Z_L = Z_0$. For any other load, a reflected wave
must appear to make the ratio come out right.
::::

::::{frame} The Reflection Coefficient Is the Ratio of the Two Waves
:class: chain

:::{step} We multiply the boundary condition at the load by $V_0^+ - V_0^-$.
$$Z_L \left(V_0^+ - V_0^-\right) = Z_0 \left(V_0^+ + V_0^-\right)$$
:::
:::{step} We collect the $V_0^+$ terms on the left and the $V_0^-$ terms on the right.
$$V_0^+ \left(Z_L - Z_0\right) = V_0^- \left(Z_L + Z_0\right)$$
:::
:::{step} We divide, and the ratio of the reflected wave to the incident wave is the **reflection coefficient**.
:class: result
$$\Gamma = \frac{V_0^-}{V_0^+} = \frac{Z_L - Z_0}{Z_L + Z_0}$$
:::
:::{takeaway}
$\Gamma$ depends only on the load and the line. The source and the length of the line do not change it.
:::

To solve the boundary condition for the ratio of the amplitudes, we multiply
both sides by $V_0^+ - V_0^-$, collect the $V_0^+$ terms on the left and the
$V_0^-$ terms on the right, and divide. The result is the **reflection
coefficient** $\Gamma$, the ratio of the reflected voltage wave to the incident
one at the load. It depends only on the load and the line, not on the source or
the length of the line.
::::

::::{frame} Γ Has a Magnitude and a Phase
:::{present}
<img src="../../viz/img/L06-gamma-plane.svg"
     alt="The reflection coefficient Gamma drawn as an arrow from the origin of the complex plane, with length magnitude of Gamma and angle theta Gamma from the real axis; it lies inside the unit circle, the region of passive loads"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} $Z_L$ can be complex, so $\Gamma$ can be complex, and we write it as a magnitude and a phase.
$$\Gamma = \class{q1}{\vert\Gamma\vert} e^{j\class{q2}{\theta_\Gamma}}$$
:::
:::{step} The magnitude $\class{q1}{\vert\Gamma\vert}$ is the amplitude of the reflected wave divided by the amplitude of the incident wave.
:::
:::{step} The phase $\class{q2}{\theta_\Gamma}$ is the phase shift of the reflected wave relative to the incident wave at the load.
:::
:::{step} A passive load has no source of its own, so it cannot return a larger wave than the one that arrives.
:class: result
$$\vert\Gamma\vert \le 1$$
:::
:::{takeaway}
Every passive load falls inside the unit circle of the complex plane of $\Gamma$.
:::

Because $Z_L$ can be complex, so can $\Gamma$. We write
it as a magnitude and a phase, $\Gamma = \vert\Gamma\vert e^{j\theta_\Gamma}$,
where $\vert\Gamma\vert$ says how much of the wave comes back and
$\theta_\Gamma$ says how far the reflected wave is shifted in phase. A passive
load has no source of its own, so the wave it returns cannot be larger than the
wave that arrives, and $\vert\Gamma\vert$ never exceeds one. In the complex
plane, the figure draws $\Gamma$ as an arrow of length $\vert\Gamma\vert$ at the
angle $\theta_\Gamma$, and every passive load falls inside the unit circle.
::::

::::{frame} Four Special Loads
:::{present}
<img src="../../viz/img/L06-special-loads.svg"
     alt="The complex plane of Gamma: the matched load at the origin, the short circuit at minus one, the open circuit at plus one, and every pure reactance on the unit circle"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **matched** load, $Z_L = Z_0$, absorbs the whole incident wave.
$$\Gamma = 0$$
:::
:::{step} A **short circuit** forces the load voltage to zero, so the reflected wave cancels the incident wave.
$$\Gamma = -1$$
:::
:::{step} An **open circuit** forces the load current to zero, so the reflected voltage adds to the incident voltage.
$$\Gamma = +1$$
:::
:::{step} A **pure reactance**, $Z_L = jX$, dissipates no power, so it returns the whole wave with a phase shift.
$$\vert\Gamma\vert = 1$$
:::

Four loads are worth knowing by heart. A **matched** load absorbs the whole
incident wave, and nothing reflects. A **short circuit** forces the voltage at
the load to zero, so the reflected wave must cancel the incident one exactly:
$\Gamma = -1$. An **open circuit** forces the current to zero, so the reflected
voltage adds to the incident voltage: $\Gamma = +1$. A **pure reactance**
stores energy but cannot dissipate any, so it returns all of it; the magnitude
is one, and only the phase depends on $X$. Every other load falls somewhere
between these cases. The figure places the four in the complex plane of
$\Gamma$: the matched load at the origin, the short and the open at the two
ends of the real axis, and the reactances around the unit circle.

| Load | $\Gamma$ | What happens |
| :-- | :-- | :-- |
| Matched, $Z_L = Z_0$ | $0$ | no reflection |
| Short, $Z_L = 0$ | $-1$ | full reflection, inverted |
| Open, $Z_L \to \infty$ | $+1$ | full reflection, in phase |
| Pure reactance, $Z_L = jX$ | $\vert\Gamma\vert = 1$ | full reflection, phase shifted |
::::

::::{frame} Worked Example: Two Loads on a 50 Ω Line
:class: compare

:::{step} $125\ \Omega$ is a larger resistance than $Z_0$, so $\Gamma$ is real and positive.
<img src="../../viz/img/L06-load-125.svg"
     alt="The right half of the complex plane of Gamma with one arrow from the origin along the real axis to 0.429, for the 125 ohm load">

$$\Gamma = \frac{125 - 50}{125 + 50} = \frac{75}{175} = \class{q1}{0.429}$$
:::
:::{step} For $50 + j50\ \Omega$ we multiply through by the conjugate of the denominator.
<img src="../../viz/img/L06-load-50j50.svg"
     alt="The right half of the complex plane of Gamma with one arrow from the origin to 0.2 plus j 0.4, at an angle of 63.4 degrees, for the 50 plus j 50 ohm load">

$$\begin{aligned} \Gamma &= \frac{j50}{100 + j50} \\ &= \frac{j50\ (100 - j50)}{100^2 + 50^2} \\ &= \class{q2}{0.2 + j0.4} \end{aligned}$$
:::
:::{step} In polar form the second result is $\class{q2}{0.447\angle 63.4^\circ}$.
:class: result
$$\begin{aligned} \vert\Gamma\vert &= \sqrt{0.2^2 + 0.4^2} = 0.447 \\ \theta_\Gamma &= \tan^{-1}\left(\frac{0.4}{0.2}\right) = 63.4^\circ \end{aligned}$$
:::
:::{takeaway}
A reactance in the load gives $\Gamma$ a phase, even when the resistance matches the line.
:::

:::{admonition} Worked example — a resistive load and a complex load
:class: tip
A $125\ \Omega$ resistor terminates a $50\ \Omega$ line. The reflection
coefficient is real and positive, because the load is a larger resistance than
$Z_0$:

$$\Gamma = \frac{125 - 50}{125 + 50} = \frac{75}{175} = 0.429$$

Now replace the resistor with $Z_L = 50 + j50\ \Omega$. The numerator is
$Z_L - Z_0 = j50$, and multiplying through by the conjugate of the denominator
gives

$$\Gamma = \frac{j50}{100 + j50} = \frac{j50\ (100 - j50)}{100^2 + 50^2} = \frac{2500 + j5000}{12{,}500} = 0.2 + j0.4$$

In polar form, $\vert\Gamma\vert = \sqrt{0.2^2 + 0.4^2} = 0.447$ and
$\theta_\Gamma = \tan^{-1}(0.4/0.2) = 63.4^\circ$. The resistive part of this
load matches the line, but the reactance alone reflects 20% of the power.
The two figures draw each $\Gamma$ in the right half of the complex plane, on
the same scale: the first lies along the real axis, and the second sits at
$63.4^\circ$ from it.
:::
::::

::::{frame} The Load Voltage Is the Sum of Both Waves
:::{present}
<img src="../../viz/img/L06-tau.svg"
     alt="For the 125 ohm load, the incident voltage V0 plus, of length 1, and the reflected voltage Gamma V0 plus, of length 0.429, drawn head to tail; together they equal the load voltage, tau V0 plus, of length 1.429"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The voltage across the load is the incident wave plus the reflected wave.
$$\widetilde{V}(0) = \class{q1}{V_0^+} + \class{q2}{\Gamma V_0^+} = V_0^+(1 + \Gamma)$$
:::
:::{step} The **transmission coefficient** $\tau$ is the ratio of the load voltage to the incident voltage.
:class: result
$$\tau = \frac{\widetilde{V}(0)}{V_0^+} = 1 + \Gamma$$
:::
:::{step} For the $125\ \Omega$ load, the load voltage is 43% larger than the incident voltage.
$$\tau = 1 + 0.429 = 1.429$$
:::
:::{takeaway}
A $\tau$ above one is not a power gain. The reflected current subtracts, so the load current is smaller and the load receives less than the incident power.
:::

The **transmission coefficient** $\tau$ is the ratio of the voltage across the
load to the incident voltage. At $z = 0$ the load voltage is the sum of the two
waves, so $\tau = 1 + \Gamma$. For the $125\ \Omega$ load, $\tau = 1.429$: the
load voltage is 43% larger than the incident voltage, which the figure shows
as the two voltages placed head to tail. That is not a power gain.
The load current is smaller than the incident current by a larger factor,
because the reflected current subtracts, and the power delivered to the load is
less than the incident power. On a short circuit, $\tau = 0$; on an open
circuit, $\tau = 2$, and the voltage at the open end doubles.
::::

::::{frame} One Amplitude Describes the Whole Line
:::{present}
<img src="../../viz/img/L06-crank.svg"
     alt="In the complex plane, an arrow of length one along the real axis and, from its tip, an arrow Gamma e to the j 2 beta z that turns on a circle of radius magnitude of Gamma; a third arrow from the origin is their sum"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We substitute $V_0^- = \Gamma V_0^+$ into the wave solution.
$$\widetilde{V}(z) = V_0^+ \left(e^{-j\beta z} + \Gamma e^{+j\beta z}\right)$$
:::
:::{step} The current is each wave's voltage divided by $Z_0$, with a minus sign on the reflected wave.
$$\widetilde{I}(z) = \frac{V_0^+}{Z_0} \left(e^{-j\beta z} - \Gamma e^{+j\beta z}\right)$$
:::
:::{step} We factor $e^{-j\beta z}$, whose magnitude is one, out of the voltage and take the magnitude.
:class: result
$$\left\vert\widetilde{V}(z)\right\vert = \left\vert V_0^+\right\vert\ \left\vert \class{q1}{1} + \class{q2}{\Gamma e^{j2\beta z}} \right\vert$$
:::
:::{takeaway}
$\Gamma e^{j2\beta z}$ is the reflection coefficient at position $z$. Its magnitude is $\vert\Gamma\vert$ everywhere, and its phase turns by $2\beta z$ as we move along the line.
:::

With $\Gamma$ known, one amplitude describes the whole line. The current
follows from Lesson 5: each wave's current is its voltage divided by $Z_0$, and
the reflected wave's current carries a minus sign because that wave travels in
the $-z$ direction. Lesson 7 uses the voltage and the current together. Factoring
$e^{-j\beta z}$ out of the sum, whose magnitude is one, leaves the magnitude of
the voltage at any point. The term $\Gamma e^{j2\beta z}$ is the
**reflection coefficient at position $z$**: the ratio of the reflected wave to
the incident wave there, which has the same magnitude as $\Gamma$ everywhere on
a lossless line but rotates in phase by $2\beta z$, twice the phase delay to the
load, because the reflected wave travels to the load and back. The figure
draws the sum in the complex plane: the arrow for one stays fixed, and the
arrow for $\Gamma e^{j2\beta z}$ turns about its tip as $z$ changes. Where that
term points in the same direction as one, the two waves add; where it points
opposite, they subtract.
::::

::::{frame} The Voltage Magnitude Varies as a Cosine Along the Line
:class: chain

:::{step} The squared magnitude is the term times its complex conjugate.
$$\left\vert 1 + \Gamma e^{j2\beta z} \right\vert^2 = \left(1 + \Gamma e^{j2\beta z}\right)\left(1 + \Gamma^* e^{-j2\beta z}\right)$$
:::
:::{step} We multiply out, and the two cross terms are complex conjugates of each other.
$$= 1 + \vert\Gamma\vert^2 + \Gamma e^{j2\beta z} + \Gamma^* e^{-j2\beta z}$$
:::
:::{step} A number plus its conjugate is twice its real part, and with $\Gamma = \vert\Gamma\vert e^{j\theta_\Gamma}$ that real part is a cosine.
$$= 1 + \vert\Gamma\vert^2 + 2\vert\Gamma\vert\cos\left(\theta_\Gamma + 2\beta z\right)$$
:::
:::{step} The cosine swings between $-1$ and $+1$, and each limit is a perfect square.
:class: result
$$\left(1 - \vert\Gamma\vert\right)^2 \le \left\vert 1 + \Gamma e^{j2\beta z} \right\vert^2 \le \left(1 + \vert\Gamma\vert\right)^2$$
:::

To find how the magnitude varies, we square it, which turns it into the
product of the term and its complex conjugate. Multiplying out, the two cross
terms are complex conjugates of each other, and a number plus its conjugate is
twice its real part. With $\Gamma = \vert\Gamma\vert e^{j\theta_\Gamma}$, the
real part of $\Gamma e^{j2\beta z}$ is
$\vert\Gamma\vert\cos(\theta_\Gamma + 2\beta z)$, which gives the cosine. The cosine swings between $+1$ and
$-1$, so the squared magnitude swings between
$1 + \vert\Gamma\vert^2 + 2\vert\Gamma\vert = (1 + \vert\Gamma\vert)^2$, where the
two waves are in phase, and $(1 - \vert\Gamma\vert)^2$, where they are out of
phase.
::::

::::{frame} The Two Waves Add to a Standing Wave
:class: figure-first

:::{present}
<img src="../../viz/img/L06-envelope.svg"
     alt="The voltage magnitude along a line with a 125 ohm load: it rises to V max and falls to V min, with maxima half a wavelength apart and each minimum a quarter wavelength from a maximum; a maximum sits at the load"
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We take the square root of the upper limit. Where the two waves are in phase, the voltage reaches its maximum.
$$\class{q1}{V_\text{max}} = \left\vert V_0^+\right\vert (1 + \vert\Gamma\vert)$$
:::
:::{step} Where the two waves are out of phase, the voltage falls to its minimum.
$$\class{q2}{V_\text{min}} = \left\vert V_0^+\right\vert (1 - \vert\Gamma\vert)$$
:::
:::{step} The phase $2\beta z$ changes by $2\pi$ over half a wavelength, so maxima are $\lambda/2$ apart, with a minimum halfway between.
:::
:::{takeaway}
The pattern does not move along the line, which is why we call it a **standing wave**.
:::

Taking square roots of the two limits, and restoring the factor
$\left\vert V_0^+\right\vert$, gives $V_\text{max}$ and $V_\text{min}$. The
figure plots the voltage magnitude along a line with the $125\ \Omega$ load. The
pattern does not move along the line, which is why we call it a **standing wave**. The phase
$2\beta z$ changes by $2\pi$ over half a wavelength, so the maxima repeat every
$\lambda/2$, and each minimum sits halfway between two maxima, a quarter
wavelength from each. On a matched line, $\Gamma = 0$, and the voltage
magnitude is the same everywhere. On a short or an open, $\vert\Gamma\vert = 1$,
and the minima fall all the way to zero.
::::

::::{frame} The Standing Wave on a Loaded Line
:class: viz-frame

:::{present}
<iframe src="../../viz/load-standing-wave.html"
        width="100%" height="489"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Standing wave on a 50 ohm line terminated in a load set by its resistance and reactance"
        data-autosize>
</iframe>
:::

The widget drives a $50\ \Omega$ line with a load whose resistance $R_L$ and
reactance $X_L$ you set with the two sliders. The dashed curves are the
envelope $\vert\widetilde{V}\vert$, and the solid curve is the voltage at one
instant; turn on **Animate** to watch it move inside the envelope, and turn on
**Forward + reflected** to see the two waves it is made of. Start with the
$125\ \Omega$ load and confirm $\Gamma = 0.43$ and a VSWR of 2.5, with a
maximum at the load. Then set $X_L = +50\ \Omega$ and $R_L = 50\ \Omega$:
$\vert\Gamma\vert$ and the VSWR change, and the whole pattern slides toward
the source until the first maximum sits $0.088\lambda$ from the load. Set
$R_L = 0$ and $X_L = 0$ for a short circuit, and the minima drop to zero, with
one at the load.
::::

::::{frame} VSWR Is the Largest Voltage over the Smallest
:::{present}
<img src="../../viz/img/L06-vswr.svg"
     alt="The voltage magnitude along three lines: constant for a matched load, VSWR 1; varying between V max and V min for the 125 ohm load, VSWR 2.5; and falling to zero every half wavelength for a short circuit, VSWR infinite"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **voltage standing wave ratio** is the largest voltage on the line divided by the smallest.
:class: result
$$\text{VSWR} = \frac{\class{q1}{V_\text{max}}}{\class{q2}{V_\text{min}}} = \frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert}$$
:::
:::{step} We solve for $\vert\Gamma\vert$, so either number gives the other.
$$\vert\Gamma\vert = \frac{\text{VSWR} - 1}{\text{VSWR} + 1}$$
:::
:::{step} A matched line has a VSWR of 1. On a short, an open, or a reactance, $V_\text{min} = 0$ and the VSWR is infinite.
:::
:::{step} The $125\ \Omega$ load on the $50\ \Omega$ line has a VSWR of 2.5.
$$\text{VSWR} = \frac{1 + 0.429}{1 - 0.429} = \frac{1.429}{0.571} = 2.5$$
:::
:::{takeaway}
For a real load, VSWR is the larger of $Z_L/Z_0$ and $Z_0/Z_L$. Here it is $125/50 = 2.5$.
:::

The **voltage standing wave ratio** is the ratio of the largest voltage on the
line to the smallest. It carries the same information as $\vert\Gamma\vert$ but
was historically easier to measure: slide a probe along a slotted line and
read the maximum and minimum. It runs from one, for a perfect match, to
infinity, for a load that reflects everything. For the $125\ \Omega$ load,

$$\text{VSWR} = \frac{1 + 0.429}{1 - 0.429} = \frac{1.429}{0.571} = 2.5$$

which equals $125/50$. For any real load, VSWR is the larger of $Z_L/Z_0$ and
$Z_0/Z_L$, a quick check worth remembering. VSWR discards the phase of
$\Gamma$, so two different loads can share a VSWR and still behave differently
along the line. The figure compares three lines: on the matched line the
voltage magnitude is constant, on the $125\ \Omega$ line it varies by a factor
of 2.5, and on the shorted line it falls to zero.
::::

::::{frame} The Phase of Γ Sets Where the Maximum Falls
:::{present}
<img src="../../viz/img/L06-dmax.svg"
     alt="The voltage magnitude near a 50 plus j 50 ohm load: the first maximum is 0.088 wavelengths from the load and the first minimum is 0.338 wavelengths from the load"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We measure distance from the load as $d = -z$. The waves add in phase where the phase of $\Gamma e^{-j2\beta d}$ is zero.
$$\theta_\Gamma - 2\beta d_\text{max} = 0$$
:::
:::{step} With $\beta = 2\pi/\lambda$, we solve for the distance to the first voltage maximum.
:class: result
$$d_\text{max} = \frac{\theta_\Gamma}{2\beta} = \frac{\theta_\Gamma}{4\pi}\lambda$$
:::
:::{step} The $50 + j50\ \Omega$ load has $\theta_\Gamma = 63.4^\circ$, and $4\pi$ rad is $720^\circ$.
$$d_\text{max} = \frac{63.4^\circ}{720^\circ}\lambda = \class{q1}{0.088\lambda}$$
:::
:::{step} The first minimum is a quarter wavelength farther away.
$$0.088\lambda + 0.25\lambda = \class{q2}{0.338\lambda}$$
:::
:::{takeaway}
A real load larger than $Z_0$ has $\theta_\Gamma = 0$ and a maximum at the load. A real load smaller than $Z_0$ has a minimum there.
:::

The phase of $\Gamma$ sets where the pattern sits. Measure distance from the
load toward the source as $d = -z$. The waves add in phase where the phase of
$\Gamma e^{-j2\beta d}$ is zero, so the first maximum sits at
$2\beta d_\text{max} = \theta_\Gamma$, with $\theta_\Gamma$ taken between $0$
and $2\pi$. A real load larger than $Z_0$ has $\theta_\Gamma = 0$ and a maximum
right at the load; a real load smaller than $Z_0$ has
$\theta_\Gamma = 180^\circ$ and a minimum there instead. For the
$50 + j50\ \Omega$ load the maximum sits $0.088\lambda$ from the load. Measuring
the VSWR and the position of the minimum was the classic way to find an unknown
load impedance before network analyzers.
::::

::::{frame} A VSWR of 2 Reflects 11% of the Power
:class: figure-first

:::{present}
<img src="../../viz/img/L06-power.svg"
     alt="Reflected power as a percentage of incident power against VSWR: 4.0 percent at a VSWR of 1.5, 11.1 percent at 2, 18.4 percent at 2.5, and 25.0 percent at 3, with a shaded band below a VSWR of 2"
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each wave carries power in proportion to the square of its voltage amplitude, which sets the fraction of the incident power that reflects.
$$\text{reflected fraction} = \vert\Gamma\vert^2$$
:::
:::{step} The load absorbs the rest. Lesson 7 derives both fractions.
:class: result
$$\text{delivered fraction} = 1 - \vert\Gamma\vert^2$$
:::
:::{step} The $125\ \Omega$ load, with a VSWR of 2.5, reflects 18.4% of the incident power and absorbs the other 81.6%.
$$0.429^2 = 0.184$$
:::
:::{takeaway}
As a rule of thumb, a VSWR below 2 is a good match for most purposes: the load absorbs at least 88.9% of the incident power.
:::

Each wave carries power in proportion to the square of its voltage amplitude,
and the reflected amplitude is $\vert\Gamma\vert$ times the incident one. The
fraction of the incident power that reflects is therefore $\vert\Gamma\vert^2$,
and the fraction the load absorbs is $1 - \vert\Gamma\vert^2$. Lesson 7 derives
both fractions from the voltage and current on the line. The $125\ \Omega$ load reflects
$0.429^2 = 18.4\%$ of the incident power and absorbs the other 81.6%.

| VSWR | $\vert\Gamma\vert$ | Reflected power |
| :-- | :-- | :-- |
| 1.5 | 0.20 | 4.0% |
| 2.0 | 0.33 | 11.1% |
| 2.5 | 0.43 | 18.4% |
| 3.0 | 0.50 | 25.0% |

The table and the figure give a sense of scale. A VSWR of 1.5 reflects only 4% of the power, and most
equipment specifications treat 2:1 as the edge of acceptable. Beyond that, the
load wastes the reflected power, and in a transmitter that power returns to the amplifier,
which may not tolerate it. The **rule of thumb** is that VSWR below 2 is a good
match for most purposes.
::::

::::{frame} Example Problem: The Load from the Standing Wave
:::{present}
A probe on a $50\ \Omega$ line measures a VSWR of $2$. The first voltage minimum is $0.125\lambda$ from the load.

- Find $\Gamma$.
- Find $Z_L$.
- Find the fraction of the incident power the load absorbs.
:::

:::{admonition} Example problem — solution
:class: tip
The VSWR gives the magnitude of the reflection coefficient:

$$\vert\Gamma\vert = \frac{\text{VSWR} - 1}{\text{VSWR} + 1} = \frac{2 - 1}{2 + 1} = 0.333$$

The position of the standing-wave pattern gives the phase. Each minimum is
$\lambda/4$ from the nearest maximum. A maximum $\lambda/4$ closer to the load
than this minimum would be at $0.125\lambda - 0.25\lambda$, which is behind the
load, so the first maximum is $\lambda/4$ farther from the load:

$$d_\text{max} = 0.125\lambda + 0.25\lambda = 0.375\lambda$$

We solve the first-maximum relation for the phase, with $4\pi$ rad equal to
$720^\circ$:

$$\begin{aligned} d_\text{max} &= \frac{\theta_\Gamma}{4\pi}\lambda \\ \theta_\Gamma &= 720^\circ \times \frac{d_\text{max}}{\lambda} = 720^\circ \times 0.375 = 270^\circ \end{aligned}$$

The angle $270^\circ$ is the same as $-90^\circ$, so

$$\Gamma = 0.333\angle{-90^\circ} = -j0.333$$

To find the load, we divide the boundary condition at the load through by
$V_0^+$, which puts it in terms of $\Gamma$. We then multiply the numerator and
the denominator by the conjugate of the denominator:

$$\begin{aligned} Z_L &= Z_0 \frac{V_0^+ + V_0^-}{V_0^+ - V_0^-} = Z_0 \frac{1 + \Gamma}{1 - \Gamma} \\ &= 50\ \frac{1 - j0.333}{1 + j0.333} = 50\ \frac{\left(1 - j0.333\right)^2}{1^2 + 0.333^2} \\ &= 50\ \frac{0.889 - j0.667}{1.111} = 50\left(0.8 - j0.6\right) = 40 - j30\ \Omega \end{aligned}$$

We check the result in the definition of $\Gamma$:

$$\frac{(40 - j30) - 50}{(40 - j30) + 50} = \frac{-10 - j30}{90 - j30} = -j0.333$$

The fraction of the incident power that the load absorbs is

$$1 - \vert\Gamma\vert^2 = 1 - 0.333^2 = 0.889$$

or 88.9%. The reactance of the load is negative, so the load is capacitive.
The VSWR alone does not show that, because it depends only on
$\vert\Gamma\vert$.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Coaxial $Z_0$ | Set by $\ln(b/a)$ and the dielectric | RG-58: $51.7\ \Omega$ |
| $\Gamma$ | Reflected over incident voltage at the load | $\frac{Z_L - Z_0}{Z_L + Z_0}$ |
| Special loads | Matched, short, open, reactive | $0$, $-1$, $+1$, $\vert\Gamma\vert = 1$ |
| $\tau$ | Load voltage over incident voltage | $1 + \Gamma$ |
| Standing wave | Incident plus reflected; maxima $\lambda/2$ apart | $V_\text{max}$, $V_\text{min} = \vert V_0^+\vert (1 \pm \vert\Gamma\vert)$ |
| VSWR | $V_\text{max}/V_\text{min}$ | $\frac{1 + \vert\Gamma\vert}{1 - \vert\Gamma\vert}$; below 2 is good |
| First maximum | Set by the phase of $\Gamma$ | $d_\text{max} = \frac{\theta_\Gamma}{4\pi}\lambda$ |
| Reflected power | Fraction of incident power returned | $\vert\Gamma\vert^2$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L06_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L06_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 7**: the impedance seen looking into a terminated line, at any distance from the load.
- **Lessons 8 and 9**: choose the line length to transform a load into a match.
:::

Today the load set $\Gamma$, and $\Gamma$ set the standing wave. The same
standing wave means the ratio of voltage to current changes along the line, so
a source connected at a distance $\ell$ from the load does not see $Z_L$. It
sees a transformed impedance that depends on $\ell$. Lesson 7 derives that
**input impedance** and works the special cases: the shorted line, the open
line, and the quarter-wave line. Lessons 8 and 9 turn the transformation into a
design tool for matching, and Lessons 10 through 13 do the same work
graphically on the Smith chart, which is a plot of $\Gamma$.

Before Lesson 7, read sections 3.15 and 3.17 through 3.19 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
