---
frame_view: true
---

# L5 - Characteristic Impedance and Wave Propagation

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Characteristic Impedance and Wave Propagation</h1>

<div class="title-rule"></div>

Today we read the impedance, speed, wavelength, and loss of a line out of the wave solution.

Module 1: Foundations · Lesson 5

<div class="title-hero"><img src="../../viz/img/L05-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 1">
  <li>I can explain the physical meaning of and calculate the following quantities: propagation constant, phase constant, attenuation constant, characteristic impedance, VSWR, reflection coefficient, and transmission coefficient.</li>
</ol>

:::{depth}
Lesson 4 solved the wave equation and found that the voltage on a line is the
sum of two traveling waves, but it left two things open: how the current in
each wave relates to its voltage, and what the propagation constant means in
numbers. Today we close both. The current-to-voltage ratio of a single wave is
the line's **characteristic impedance** $Z_0$. The imaginary part of the
propagation constant gives the wave's **phase velocity** and **wavelength**, and
its real part gives the **attenuation**, which we compute for RG-58 to see how
much a real cable loses. This lesson covers the first four quantities in
objective 3.2; Lesson 6 covers the rest.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 4: the general solution**

$$\begin{aligned} \widetilde{V}(z) &= V_0^+ e^{-\gamma z} + V_0^- e^{+\gamma z} \\ -\frac{d\widetilde{V}(z)}{dz} &= \left(R' + j\omega L'\right)\widetilde{I}(z) \\ \gamma &= \sqrt{\left(R' + j\omega L'\right)\left(G' + j\omega C'\right)} = \alpha + j\beta \end{aligned}$$
:::

Lesson 4 turned the telegrapher's equations into phasor form, uncoupled them
into a wave equation, and solved it. The voltage is an incident wave with
amplitude $V_0^+$ traveling toward the load and a reflected wave with amplitude
$V_0^-$ traveling toward the source. The current has the same form with its own
constants, $I_0^+$ and $I_0^-$. Those four constants are not independent,
because the voltage and current must still satisfy the first-order phasor
equation shown here. That equation is where we start.
::::

::::{frame} The Voltage Solution Gives the Current and Defines Z₀
:class: chain

:::{step} We differentiate the voltage solution, and each exponential brings down its exponent.
$$-\frac{d\widetilde{V}(z)}{dz} = \gamma V_0^+ e^{-\gamma z} - \gamma V_0^- e^{+\gamma z}$$
:::
:::{step} The phasor equation sets this equal to the series impedance times the current.
$$\left(R' + j\omega L'\right)\widetilde{I}(z) = \gamma V_0^+ e^{-\gamma z} - \gamma V_0^- e^{+\gamma z}$$
:::
:::{step} We divide by the series impedance. The reciprocal of the factor in front is the **characteristic impedance**, in ohms.
$$\begin{aligned} \widetilde{I}(z) &= \frac{\gamma}{R' + j\omega L'}\left(V_0^+ e^{-\gamma z} - V_0^- e^{+\gamma z}\right) \\[4pt] Z_0 &= \frac{R' + j\omega L'}{\gamma} \end{aligned}$$
:::
:::{step} Lesson 4 defined $\gamma^2$ as the series impedance times the shunt admittance, so one factor cancels under the square root.
:class: result
$$Z_0 = \sqrt{\frac{\left(R' + j\omega L'\right)^2}{\gamma^2}} = \sqrt{\frac{R' + j\omega L'}{G' + j\omega C'}}$$
:::

We differentiate the voltage solution with respect to $z$. Each exponential
$e^{\mp\gamma z}$ brings down a factor of $\mp\gamma$, and the minus sign on the
left side flips both signs. The first-order phasor equation says this same
quantity equals $\left(R' + j\omega L'\right)\widetilde{I}(z)$, so we set the
two equal and divide by the series impedance. The result gives the current
everywhere on the line in terms of the voltage constants alone, and the two
waves enter it with opposite signs.

The factor $\gamma/(R' + j\omega L')$ has units of inverse ohms, so we define
its reciprocal as the **characteristic impedance** $Z_0$. To simplify it, we
move the numerator under a square root, where it appears squared. Lesson 4
defined $\gamma^2$ as the series impedance times the shunt admittance, so one
factor of the series impedance cancels, which leaves the square root of the
series impedance over the shunt admittance.
::::

::::{frame} Voltage and Current in Each Wave Are in the Ratio Z₀
:::{present}
<img src="../../viz/img/L05-wave-currents.svg"
     alt="Two conductors carrying the incident wave, with a current of V zero plus over Z zero flowing in plus z on the top conductor and returning on the bottom one; and the same two conductors carrying the reflected wave, with a current of V zero minus over Z zero flowing in minus z on the top conductor"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We replace the factor in front with $1/Z_0$ in the current.
$$\widetilde{I}(z) = \class{q1}{\frac{V_0^+}{Z_0}} e^{-\gamma z} - \class{q2}{\frac{V_0^-}{Z_0}} e^{+\gamma z}$$
:::
:::{step} We match terms with the current solution of Lesson 4, $\widetilde{I}(z) = I_0^+ e^{-\gamma z} + I_0^- e^{+\gamma z}$.
:class: result
$$I_0^+ = \class{q1}{\frac{V_0^+}{Z_0}}, \qquad I_0^- = -\class{q2}{\frac{V_0^-}{Z_0}}$$
:::
:::{takeaway}
The minus sign is a direction: on the top conductor the incident wave's current flows in $+z$ and the reflected wave's current flows in $-z$, the direction each wave travels.
:::

Replacing the factor with $1/Z_0$ in the current solution and comparing with
$\widetilde{I}(z) = I_0^+ e^{-\gamma z} + I_0^- e^{+\gamma z}$ term by term
gives the two current constants. In the incident wave, voltage and current are
in the ratio $Z_0$; in the reflected wave, the ratio is $-Z_0$. The figure
shows what the minus sign means. It draws the line each wave is on, the
incident wave in purple and the reflected wave in teal: on the top conductor,
the incident wave's current flows in $+z$ and the reflected wave's current
flows in $-z$, the direction that wave travels.
::::

::::{frame} What Z₀ Means
:class: compare

:::{step} $Z_0$ is the voltage over the current in **one** traveling wave. The cross section and the materials set it, not the length.
<img src="../../viz/img/L05-z0-one-wave.svg"
     alt="Two conductors carrying one traveling wave, with the voltage V zero plus between them and the current I zero plus on the top conductor">

$$Z_0 = \frac{V_0^+}{I_0^+}$$
:::
:::{step} A line with no end has no reflected wave, so its source sees exactly $\class{q1}{Z_0}$.
<img src="../../viz/img/L05-z0-endless.svg"
     alt="A source connected to a line with no end, which carries only an incident wave; looking into the line, the source sees Z zero">
:::
:::{step} A load of $\class{q1}{Z_0}$ draws the same current, but the line is not a resistor: a lossless $50\ \Omega$ line dissipates nothing.
<img src="../../viz/img/L05-z0-load.svg"
     alt="The same source connected to a load of impedance Z zero, which it cannot tell apart from the endless line">
:::

The characteristic impedance is easy to misread as the impedance of the line,
so it is worth stating what it is. It is the ratio of voltage to current in a
single traveling wave. It depends only on $R'$, $L'$, $G'$, and $C'$, which
depend only on the cross section and the materials, so every length of RG-58
has the same $Z_0$. It does not dissipate power the way a resistor does; on a
lossless line, the power carried by the wave simply moves down the line. If the
line were infinitely long, no wave would ever come back, so a source connected
to it would see only the incident wave and measure an impedance of exactly
$Z_0$. A load of impedance $Z_0$ draws the same current, so the source cannot
tell the two apart. Once a reflected wave is present, the ratio of total voltage to total
current changes along the line, and Lesson 7 computes it.
::::

::::{frame} A Crest Moves at the Phase Velocity
:::{present}
<img src="../../viz/img/L05-phase-velocity.svg"
     alt="The incident wave along z at a time t and at a later time t plus delta t; the same crest has moved a distance delta z in the plus z direction"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A crest is a point of constant phase on the incident wave.
$$\omega t - \beta z = \text{constant}$$
:::
:::{step} We differentiate with respect to $t$, because the crest's position $z$ changes with time.
$$\omega - \beta \frac{dz}{dt} = 0$$
:::
:::{step} The crest moves $\class{q1}{\Delta z}$ in a time $\Delta t$, and its speed is the **phase velocity**.
:class: result
$$v_p = \frac{dz}{dt} = \frac{\omega}{\beta}$$
:::

Lesson 4 showed that a crest of the incident wave moves in the $+z$ direction.
To find how fast, we set its phase, $\omega t - \beta z$, equal to a constant,
which describes the crest's position as a function of time. Differentiating
both sides with respect to $t$ gives $\omega - \beta\ dz/dt = 0$, and solving for
$dz/dt$ gives the speed of the crest. That speed is the **phase velocity**
$v_p$, the speed at which any point of constant phase moves along the line.
::::

::::{frame} One Wavelength Is 2π of Phase
:::{present}
<img src="../../viz/img/L05-wavelength.svg"
     alt="The incident wave along z at one instant, with one wavelength lambda between two crests; a second axis shows the phase beta z, which advances by two pi over that wavelength"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} At one instant, the wave repeats each time the phase $\beta z$ advances by $2\pi$. That distance is the **wavelength** $\class{q1}{\lambda}$.
$$\beta\class{q1}{\lambda} = 2\pi$$
:::
:::{step} The phase constant $\beta$ is the phase change per meter.
$$\class{q1}{\lambda} = \frac{2\pi}{\beta}$$
:::
:::{step} We substitute $\beta = \omega/v_p$ and $\omega = 2\pi f$.
:class: result
$$\class{q1}{\lambda} = \frac{2\pi}{\omega / v_p} = \frac{v_p}{f}$$
:::

At a fixed instant, the cosine $\cos(\omega t - \beta z)$ repeats each time
$\beta z$ advances by $2\pi$. The distance over which that happens is the
**wavelength**, so $\beta\lambda = 2\pi$. This is the physical meaning of the
phase constant: $\beta$ is the phase change per meter, and there are $2\pi$
radians in each wavelength. Substituting $\beta = \omega/v_p$ and
$\omega = 2\pi f$ recovers $\lambda = v_p/f$, the relation Lesson 3 used to
decide when a line is electrically long.
::::

::::{frame} A Lossless Line Has One Speed and a Real Z₀
:class: compare

:::{step} With $R' = G' = 0$, Lesson 4 found $\alpha = 0$ and $\beta$ proportional to $\omega$.
<img src="../../viz/img/L05-lossless-beta.svg"
     alt="The phase constant beta against frequency on a lossless line: a straight line through the origin, omega times the square root of L prime C prime">

$$\beta = \omega\sqrt{L'C'}$$
:::
:::{step} The frequency cancels in the phase velocity.
<img src="../../viz/img/L05-lossless-vp.svg"
     alt="The phase velocity against frequency on a lossless line: a constant, one over the square root of L prime C prime">

$$v_p = \frac{\omega}{\beta} = \frac{1}{\sqrt{L'C'}}$$
:::
:::{step} The $j\omega$ cancels in $Z_0$, which leaves a real number.
:class: result
<img src="../../viz/img/L05-lossless-z0.svg"
     alt="The characteristic impedance against frequency on a lossless line: a constant, the square root of L prime over C prime">

$$Z_0 = \sqrt{\frac{j\omega L'}{j\omega C'}} = \sqrt{\frac{L'}{C'}}$$
:::
:::{takeaway}
For RG-58, $L' = 259$ nH/m and $C' = 96.8$ pF/m give $v_p = 2.0 \times 10^8$ m/s and $Z_0 = 51.7\ \Omega$.
:::

Lesson 4 found $\alpha = 0$ and $\beta = \omega\sqrt{L'C'}$ for a lossless line.
Dividing $\omega$ by $\beta$ cancels the frequency, so the phase velocity on a
lossless line is the same at every frequency. In the characteristic impedance
the factors of $j\omega$ cancel too, so $Z_0$ is a real number, independent of
frequency. The three plots show each quantity against frequency: $\beta$ is a
straight line through the origin, and $v_p$ and $Z_0$ are constants. For RG-58, with $L' = 259$ nH/m and $C' = 96.8$ pF/m,

$$\begin{aligned} v_p &= \frac{1}{\sqrt{259 \times 10^{-9} \times 96.8 \times 10^{-12}}} = 2.0 \times 10^8\ \text{m/s} \\ Z_0 &= \sqrt{\frac{259 \times 10^{-9}}{96.8 \times 10^{-12}}} = 51.7\ \Omega \end{aligned}$$

These are the velocity Lesson 3 quoted and the impedance Lesson 6 derives from
the cable's dimensions.
::::

::::{frame} Example Problem: Designing a Line
:::{present}
A lossless line must have $Z_0 = 75\ \Omega$ and $v_p = 2.4 \times 10^8$ m/s.

- Find $L'$ and $C'$.
- At $300$ MHz, find $\lambda$ and $\beta$.
- An incident wave has $V_0^+ = 6$ V. Find $I_0^+$.
:::

:::{admonition} Example problem — solution
:class: tip
A lossless line has

$$Z_0 = \sqrt{\frac{L'}{C'}}, \qquad v_p = \frac{1}{\sqrt{L'C'}}$$

which are two equations in the two unknowns $L'$ and $C'$. We divide the first
by the second to eliminate $C'$, and we multiply them to eliminate $L'$:

$$\begin{aligned} \frac{Z_0}{v_p} &= \sqrt{\frac{L'}{C'}} \sqrt{L'C'} = L' \\ Z_0 v_p &= \sqrt{\frac{L'}{C'}} \frac{1}{\sqrt{L'C'}} = \frac{1}{C'} \end{aligned}$$

so

$$\begin{aligned} L' &= \frac{75}{2.4 \times 10^8} = 313\ \text{nH/m} \\ C' &= \frac{1}{75 \times 2.4 \times 10^8} = 55.6\ \text{pF/m} \end{aligned}$$

We check the pair in the first equation:

$$\sqrt{\frac{313 \times 10^{-9}}{55.6 \times 10^{-12}}} = 75\ \Omega$$

At $300$ MHz the wavelength and the phase constant are

$$\begin{aligned} \lambda &= \frac{v_p}{f} = \frac{2.4 \times 10^8}{300 \times 10^6} = 0.80\ \text{m} \\ \beta &= \frac{2\pi}{\lambda} = \frac{2\pi}{0.80} = 7.85\ \text{rad/m} \end{aligned}$$

The current in the incident wave is its voltage divided by $Z_0$:

$$I_0^+ = \frac{V_0^+}{Z_0} = \frac{6}{75} = 0.080\ \text{A} = 80\ \text{mA}$$

Compared with RG-58, which has $L' = 259$ nH/m and $C' = 96.8$ pF/m, this line
has more inductance and less capacitance per meter. Both changes raise $Z_0$,
and the smaller product $L'C'$ raises $v_p$.
:::
::::

::::{frame} Small Losses Add a Real Part to γ
:class: chain

:::{step} We start from the propagation constant of Lesson 4.
$$\gamma = \sqrt{\left(R' + j\omega L'\right)\left(G' + j\omega C'\right)}$$
:::
:::{step} We factor $j\omega L'$ and $j\omega C'$ out of the two terms.
$$\gamma = j\omega\sqrt{L'C'} \sqrt{1 + \frac{R'}{j\omega L'}} \sqrt{1 + \frac{G'}{j\omega C'}}$$
:::
:::{step} For $R' \ll \omega L'$ and $G' \ll \omega C'$ both ratios are small, and $\sqrt{1 + x} \approx 1 + x/2$.
$$\gamma \approx j\omega\sqrt{L'C'} \left(1 + \frac{R'}{2j\omega L'}\right)\left(1 + \frac{G'}{2j\omega C'}\right)$$
:::
:::{step} We multiply out and drop the product of the two small terms.
:class: result
$$\gamma \approx j\omega\sqrt{L'C'} + \frac{R'}{2}\sqrt{\frac{C'}{L'}} + \frac{G'}{2}\sqrt{\frac{L'}{C'}}$$
:::

Real cables have small losses, and we want $\alpha$ without carrying the full
square root. We factor $j\omega L'$ out of the series impedance and
$j\omega C'$ out of the shunt admittance, which pulls out the lossless
$\gamma$ and leaves two square roots of the form $\sqrt{1 + x}$, where $x$ is
small. For small $x$, $\sqrt{1 + x} \approx 1 + x/2$, the first two terms of its
Taylor series. The figure below plots both sides for real $x$: the line, in
purple, follows the square root closely near $x = 0$, and the two are 0.4%
apart at $x = 0.2$. The same two terms hold for a small complex $x$.

<img src="../../viz/img/L05-sqrt-approx.svg"
     alt="The square root of one plus x and the straight line one plus x over two, plotted for x from zero to one; the two agree for small x and are 0.4 percent apart at x equals 0.2"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">

Multiplying out the two factors produces a term with the product
of two small quantities, which we drop. Multiplying $j\omega\sqrt{L'C'}$
through the remaining terms, the $j\omega$ cancels in each correction, and they
come out real. The imaginary part is the same as on the lossless line, so to
first order the losses do not change the wave's speed or wavelength.
::::

::::{frame} The Real Part of γ Is the Attenuation
:class: figure-first

:::{present}
<img src="../../viz/img/L05-decay.svg"
     alt="A wave along a lossy line at one instant: its crests fall under an envelope e to the minus alpha z, from the amplitude at z equals zero to the smaller amplitude a length ell along the line"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The real part of $\gamma$ is the attenuation constant, written with $Z_0 \approx \sqrt{L'/C'}$.
$$\alpha \approx \frac{R'}{2Z_0} + \frac{G' Z_0}{2}$$
:::
:::{step} The magnitude of $e^{-j\beta z}$ is 1, so the amplitude of the incident wave falls as $\class{q1}{e^{-\alpha z}}$.
$$\left\vert V_0^+ e^{-\gamma z} \right\vert = \left\vert V_0^+ \right\vert \class{q1}{e^{-\alpha z}}$$
:::
:::{step} Over a length $\ell$ the amplitude falls by the factor $e^{\alpha\ell}$, which is $8.686$ dB for each neper of $\alpha\ell$.
:class: result
$$20\log_{10} e^{\alpha\ell} = 8.686\ \alpha\ell\ \text{dB}$$
:::
:::{takeaway}
The imaginary part of $\gamma$ is still the lossless $\beta$, so small losses do not change the speed or the wavelength.
:::

The real part of $\gamma$ is the attenuation constant. Recognizing
$\sqrt{L'/C'}$ as the lossless $Z_0$, the conductor term is $R'/2Z_0$ and the
dielectric term is $G' Z_0/2$. The magnitude of $e^{-\gamma z}$ is $e^{-\alpha z}$,
the purple envelope in the figure, because $e^{-j\beta z}$ has magnitude 1.
The voltage amplitude therefore falls by $e^{-\alpha\ell}$ over a
length $\ell$; the figure marks the amplitude at $z = 0$ and at $z = \ell$.
Expressing the ratio of the two in decibels,
$20\log_{10} e^{\alpha\ell} = 20\alpha\ell\log_{10} e$, and
$20\log_{10} e = 8.686$, so one neper is $8.686$ dB.
::::

::::{frame} Worked Example: RG-58 at 100 MHz
:::{present}
<img src="../../viz/img/L05-coax-loss.svg"
     alt="The cross section of a coaxial cable with inner radius a and outer radius b: the surface of the center conductor and the inner surface of the shield, where the current flows, set R prime, and the dielectric between them sets G prime"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The equation sheet gives $\class{q1}{R'}$ from the surface resistance of copper, $R_s = 2.61\ \text{m}\Omega$.
$$\class{q1}{R'} = \frac{R_s}{2\pi}\left(\frac{1}{a} + \frac{1}{b}\right) = 1.31\ \Omega/\text{m}$$
:::
:::{step} The loss tangent of the dielectric gives $\class{q2}{G'}$.
$$\class{q2}{G'} = \omega C' \tan\delta = 1.22 \times 10^{-5}\ \text{S/m}$$
:::
:::{step} We add the conductor term and the dielectric term.
$$\alpha = \frac{\class{q1}{R'}}{2Z_0} + \frac{\class{q2}{G'} Z_0}{2} = 0.0127 + 0.0003 = 0.0130\ \text{Np/m}$$
:::
:::{step} We convert nepers to decibels.
:class: result
$$8.686 \times 0.0130 = 0.113\ \text{dB/m}$$
:::
:::{takeaway}
RG-58 loses $11.3$ dB per 100 m at 100 MHz, and the conductors cause almost all of it.
:::

:::{admonition} Worked example — how much RG-58 loses
:class: tip
We model RG-58 with a solid copper center conductor of radius $a = 0.405$ mm,
a copper shield of inner radius $b = 1.475$ mm, and a polyethylene dielectric
with loss tangent $\tan\delta = 2 \times 10^{-4}$. Copper has
$\sigma = 5.8 \times 10^7$ S/m. At high frequency the current crowds toward
the conductor surfaces, and the coaxial-line formula on the equation sheet
gives the series resistance from the surface resistance $R_s$. At 100 MHz,

$$\begin{aligned} R_s &= \sqrt{\frac{\pi f \mu_0}{\sigma}} = \sqrt{\frac{\pi \times 10^8 \times 4\pi \times 10^{-7}}{5.8 \times 10^7}} = 2.61\ \text{m}\Omega \\ R' &= \frac{R_s}{2\pi}\left(\frac{1}{a} + \frac{1}{b}\right) = \frac{2.61 \times 10^{-3}}{2\pi}\left(2469 + 678\right) = 1.31\ \Omega/\text{m} \end{aligned}$$

The dielectric's shunt conductance follows from its loss tangent and the
$C' = 96.8$ pF/m of the lossless model:

$$G' = \omega C' \tan\delta = 2\pi \times 10^8 \times 96.8 \times 10^{-12} \times 2 \times 10^{-4} = 1.22 \times 10^{-5}\ \text{S/m}$$

We quote both formulas here; Lesson 27 derives them from the current in the
conductors and in the dielectric. First we check the low-loss conditions:
$R'/\omega L' = 1.31/163 = 0.008$ and $G'/\omega C' = 0.0002$, both far below
one. The two contributions to the attenuation are

$$\begin{aligned} \frac{R'}{2Z_0} &= \frac{1.31}{2 \times 51.7} = 0.0127\ \text{Np/m} \\ \frac{G' Z_0}{2} &= \frac{1.22 \times 10^{-5} \times 51.7}{2} = 0.0003\ \text{Np/m} \end{aligned}$$

so $\alpha = 0.0130$ Np/m, and the loss is

$$8.686 \times 0.0130 = 0.113\ \text{dB/m}$$

or $11.3$ dB per 100 m. The conductors cause almost all of it. Datasheets for
RG-58 list more, about 16 dB per 100 m at this frequency, because the braided
shield and stranded center conductor of real cable have more resistance than
the smooth, solid conductors the formula assumes.
:::
::::

::::{frame} Loss Grows With Frequency
:::{present}
<img src="../../viz/img/L05-attenuation.svg"
     alt="Attenuation of RG-58 in dB per 100 m from 1 MHz to 10 GHz: the conductor term, R prime over 2 Z zero, rising as the square root of frequency, dominates the dielectric term, G prime Z zero over 2, rising in proportion to frequency; the total is 11.3 dB at 100 MHz and 37.5 dB at 1 GHz"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The conductor term rises as $\sqrt{f}$, because the current crowds into a thinner layer of copper.
$$\class{q1}{\frac{R'}{2Z_0}} \propto \sqrt{f}$$
:::
:::{step} The dielectric term rises in proportion to $f$.
$$\class{q2}{\frac{G' Z_0}{2}} = \frac{\omega C' \tan\delta\ Z_0}{2} \propto f$$
:::
:::{step} The conductors dominate across the whole range, and the total more than triples from 100 MHz to 1 GHz.
:class: result
$$11.3 \to 37.5\ \text{dB per 100 m}$$
:::

The figure plots the two terms of $\alpha$ for RG-58 from 1 MHz to 10 GHz. The
conductor term rises as the square root of frequency, because $R'$ does: at
higher frequency the current crowds into a thinner layer at the surface of each
conductor, and less copper carries it. The dielectric term rises in direct
proportion to frequency, because $G' = \omega C' \tan\delta$, where
$\tan\delta = 2 \times 10^{-4}$ is the loss tangent of polyethylene. For this
cable, the conductors dominate across the whole range. The total goes from
$11.3$ dB per 100 m at 100 MHz to $37.5$ dB per 100 m at 1 GHz.
::::

::::{frame} When Loss Matters
:class: compare

:::{step} A 2 m lab cable at 100 MHz delivers $\class{q1}{95\%}$ of the power, so we treat it as lossless.
<img src="../../viz/img/L05-power-100mhz.svg"
     alt="The fraction of the input power remaining along a length of RG-58 at 100 MHz: 95 percent remains after 2 m">

$$0.113 \times 2 = 0.23\ \text{dB}$$
:::
:::{step} A 30 m run to a rooftop antenna at 1 GHz delivers $\class{q2}{7.5\%}$ of the power.
<img src="../../viz/img/L05-power-1ghz.svg"
     alt="The fraction of the input power remaining along a length of RG-58 at 1 GHz: 7.5 percent remains after 30 m">

$$0.375 \times 30 = 11\ \text{dB}$$
:::
:::{takeaway}
The lossless model is a good approximation whenever $\alpha\ell$ is small.
:::

The lossless model is a good approximation whenever $\alpha\ell$ is small. A
2 m cable on the bench at 100 MHz loses $0.113 \times 2 = 0.23$ dB, about 5% of
the power, which is why the labs in this module treat their cables as lossless.
A 30 m run from a radio to a rooftop antenna at 1 GHz is different: even the
ideal model gives $0.375 \times 30 = 11$ dB, so only 7.5% of the
transmitter's power reaches the antenna. That is why long runs at high
frequency use larger, lower-loss cable, and why a link budget always includes
the cable.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| $Z_0$ | Voltage over current in one traveling wave | $\sqrt{\frac{R' + j\omega L'}{G' + j\omega C'}}$; RG-58: $51.7\ \Omega$ |
| Current constants | Incident and reflected wave currents | $I_0^+ = \frac{V_0^+}{Z_0}$, $I_0^- = -\frac{V_0^-}{Z_0}$ |
| $v_p$ | Speed of a point of constant phase | $\frac{\omega}{\beta}$; lossless: $\frac{1}{\sqrt{L'C'}}$ |
| $\lambda$ | Distance for $2\pi$ of phase | $\frac{2\pi}{\beta} = \frac{v_p}{f}$ |
| Low-loss $\alpha$ | Conductor plus dielectric loss | $\frac{R'}{2Z_0} + \frac{G' Z_0}{2}$ |
| Nepers to decibels | Amplitude ratio $e^{\alpha\ell}$ in dB | $1\ \text{Np} = 8.686\ \text{dB}$ |
| RG-58 loss | Ideal-conductor model | $11.3$ dB/100 m at 100 MHz, $37.5$ at 1 GHz |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L05_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L05_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 6**: terminate the line in a load. The load sets $V_0^-$ through $\Gamma$.
- **Lesson 7**: the impedance looking into a line of length $\ell$.
:::

We now have a complete description of waves on an unterminated line: the
current in each wave, its speed, its wavelength, and its loss. Every one of
those depends on the line alone. Lesson 6 adds the load. At the load, the ratio
of total voltage to total current must equal $Z_L$, and unless $Z_L = Z_0$, a
single incident wave cannot satisfy that condition. A reflected wave appears,
and its size relative to the incident wave is the reflection coefficient.

Before Lesson 6, read sections 3.10 and 3.12 through 3.14 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
