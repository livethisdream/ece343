---
frame_view: true
---

# L4 - The Wave Equation

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">The Wave Equation</h1>

<div class="title-rule"></div>

Today we turn the telegrapher's equations into a wave equation and solve it.

Module 1: Foundations · Lesson 4

<div class="title-hero"><img src="../../viz/img/L04-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'">
  <li>I can describe the origin of the transmission line equation, understand the method of developing a solution, and interpret the solution.</li>
</ol>

:::{depth}
Lesson 3 ended with the telegrapher's equations: two coupled partial
differential equations for the voltage and current on a line. Today we solve
them for a sinusoidal source. Phasors from Lesson 2 replace every time
derivative with a multiplication by $j\omega$, which leaves two ordinary
differential equations in $z$. Differentiating one and substituting the other
**uncouples** them into a single **wave equation** for the voltage, and another
for the current. Its solution is a pair of waves, one traveling toward the load
and one traveling back toward the source, and the rest of Module 1 is built on
that solution.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 3: the telegrapher's equations**

$$\begin{aligned} -\frac{\partial v(z,t)}{\partial z} &= R'\ i(z,t) + L' \frac{\partial i(z,t)}{\partial t} \\ -\frac{\partial i(z,t)}{\partial z} &= G'\ v(z,t) + C' \frac{\partial v(z,t)}{\partial t} \end{aligned}$$

**Lesson 2: phasors**

$$v(z,t) = \text{Re}\left[\widetilde{V}(z) e^{j\omega t}\right]$$
:::

Lesson 3 derived the telegrapher's equations from Kirchhoff's laws on a short
section of line. They hold for any signal, but they are coupled, and each one
contains derivatives in both $z$ and $t$. Lesson 2 gave us the tool that removes
the time derivatives. When the source is a sinusoid at frequency $\omega$, every
voltage and current on the line is a sinusoid at the same frequency, so each one
is the real part of a phasor times $e^{j\omega t}$. On a line the phasor depends
on position, so we write it $\widetilde{V}(z)$: its magnitude is the amplitude
of the sinusoid at $z$, and its angle is the phase there.
::::

::::{frame} Phasors Turn a Derivative in Time into jω
:::{present}
<img src="../../viz/img/L02-phasor-derivative.svg"
     alt="A phasor V in the complex plane and the phasor j omega V, drawn 90 degrees counterclockwise from it"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The phasor $\widetilde{V}(z)$ does not depend on time, so the derivative acts only on $e^{j\omega t}$.
$$\frac{\partial v(z,t)}{\partial t} = \frac{\partial}{\partial t} \text{Re}\left[\widetilde{V}(z) e^{j\omega t}\right] = \text{Re}\left[\widetilde{V}(z) \frac{\partial}{\partial t} e^{j\omega t}\right]$$
:::
:::{step} Differentiating the exponential brings down a factor of $j\omega$.
$$\frac{\partial v(z,t)}{\partial t} = \text{Re}\left[j\omega \widetilde{V}(z) e^{j\omega t}\right]$$
:::
:::{step} The phasor of $\partial v/\partial t$ is $j\omega$ times the phasor of $v$.
:class: result
$$\frac{\partial v(z,t)}{\partial t} \ \longrightarrow\ \class{q1}{j\omega \widetilde{V}(z)}$$
:::
:::{step} Only $\widetilde{V}(z)$ depends on $z$, so a derivative in $z$ stays a derivative, and it is an ordinary one.
:class: result
$$\frac{\partial v(z,t)}{\partial z} \ \longrightarrow\ \frac{d\widetilde{V}(z)}{dz}$$
:::

We take the derivative of $v(z,t)$ with respect to time. Taking the real part
and differentiating with respect to $t$ commute, because $t$ is real, so we can
move the derivative inside. The phasor $\widetilde{V}(z)$ does not depend on
time, so the derivative acts only on $e^{j\omega t}$, which brings down a factor
of $j\omega$. The result is again the real part of a phasor times
$e^{j\omega t}$, and that phasor is $j\omega\widetilde{V}(z)$. Differentiating
in time is the same as multiplying the phasor by $j\omega$.

The derivative with respect to $z$ works the other way. Now $e^{j\omega t}$ does
not depend on $z$, so the derivative acts only on $\widetilde{V}(z)$. Because
the phasor depends on $z$ alone, its derivative is an ordinary derivative,
$d\widetilde{V}/dz$, not a partial one.
::::

::::{frame} The Telegrapher's Equations in Phasor Form
:::{present}
<img src="../../viz/img/L04-cell-phasor.svg"
     alt="One section of the line in phasor form: the series resistance and inductance together are the impedance R prime plus j omega L prime, times delta z, and the shunt conductance and capacitance together are the admittance G prime plus j omega C prime, times delta z"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} In the voltage equation we replace $v$ with $\widetilde{V}$, $i$ with $\widetilde{I}$, and $\partial/\partial t$ with $j\omega$.
$$-\frac{d\widetilde{V}(z)}{dz} = R'\ \widetilde{I}(z) + j\omega L'\ \widetilde{I}(z)$$
:::
:::{step} Both terms multiply $\widetilde{I}(z)$, and the factor that remains is the **series impedance** per meter.
$$-\frac{d\widetilde{V}(z)}{dz} = \class{q1}{\left(R' + j\omega L'\right)}\widetilde{I}(z)$$
:::
:::{step} The current equation changes the same way, and its factor is the **shunt admittance** per meter.
$$-\frac{d\widetilde{I}(z)}{dz} = G'\ \widetilde{V}(z) + j\omega C'\ \widetilde{V}(z) = \class{q2}{\left(G' + j\omega C'\right)}\widetilde{V}(z)$$
:::
:::{takeaway}
The two equations still couple $\widetilde{V}$ and $\widetilde{I}$, but each is now an ordinary differential equation in $z$.
:::

We replace each quantity in the telegrapher's equations with its phasor: $v$
with $\widetilde{V}$, $i$ with $\widetilde{I}$, each $\partial/\partial t$ with
$j\omega$, and each $\partial/\partial z$ with $d/dz$. In the first equation the
two terms on the right both multiply $\widetilde{I}(z)$, so we factor it out;
in the second, both multiply $\widetilde{V}(z)$. The factor
$R' + j\omega L'$ is the series impedance of the line per meter, and
$G' + j\omega C'$ is its shunt admittance per meter. The equations are still
coupled, but they are now ordinary differential equations in one variable,
$z$, with constant coefficients.

The figure draws the section of Lesson 3 with those two factors. The series
resistance and inductance act together as one impedance,
$\left(R' + j\omega L'\right)\Delta z$, and the shunt conductance and
capacitance act together as one admittance,
$\left(G' + j\omega C'\right)\Delta z$.
::::

::::{frame} Differentiating and Substituting Uncouples the Voltage
:::{present}
<img src="../../viz/img/L04-cell-phasor.svg"
     alt="One section of the line in phasor form: the series resistance and inductance together are the impedance R prime plus j omega L prime, times delta z, and the shunt conductance and capacitance together are the admittance G prime plus j omega C prime, times delta z"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We differentiate the first phasor equation with respect to $z$.
$$-\frac{d^2\widetilde{V}(z)}{dz^2} = \class{q1}{\left(R' + j\omega L'\right)}\frac{d\widetilde{I}(z)}{dz}$$
:::
:::{step} Substituting the second phasor equation removes the current.
$$-\frac{d^2\widetilde{V}(z)}{dz^2} = -\class{q1}{\left(R' + j\omega L'\right)}\class{q2}{\left(G' + j\omega C'\right)}\widetilde{V}(z)$$
:::
:::{step} We name the product of the two factors $\gamma^2$.
$$\gamma^2 = \class{q1}{\left(R' + j\omega L'\right)}\class{q2}{\left(G' + j\omega C'\right)}$$
:::
:::{step} We multiply by $-1$ and move everything to the left, which gives the **wave equation** for the voltage.
:class: result
$$\frac{d^2\widetilde{V}(z)}{dz^2} - \gamma^2\ \widetilde{V}(z) = 0$$
:::

To get an equation in $\widetilde{V}$ alone, we differentiate the first
phasor equation with respect to $z$. The left side becomes the second
derivative of $\widetilde{V}$, and on the right the constant
$R' + j\omega L'$ stays outside the derivative, leaving $d\widetilde{I}/dz$.
The second phasor equation says exactly what $d\widetilde{I}/dz$ is:
$-\left(G' + j\omega C'\right)\widetilde{V}(z)$. Substituting it removes the
current entirely. Multiplying both sides by $-1$ and moving everything to the
left gives the **wave equation** for the voltage. We name the product of the
series impedance and the shunt admittance $\gamma^2$, because the solution
depends on its square root.
::::

::::{frame} The Propagation Constant Is Complex
:::{present}
<img src="../../viz/img/L04-gamma-plane.svg"
     alt="The propagation constant gamma as an arrow in the first quadrant of the complex plane. A horizontal leg alpha along the real axis and a vertical leg j beta reach the same point."
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **propagation constant** $\gamma$ is the square root of $\gamma^2$, in 1/m.
$$\gamma = \sqrt{\left(R' + j\omega L'\right)\left(G' + j\omega C'\right)}$$
:::
:::{step} Its real part is the **attenuation constant** $\class{q1}{\alpha}$, in Np/m.
$$\gamma = \class{q1}{\alpha} + \class{q2}{j\beta}$$
:::
:::{step} Its imaginary part is the **phase constant** $\class{q2}{\beta}$, in rad/m.
:::
:::{step} Of the two square roots, we choose the one with $\alpha \ge 0$ and $\beta > 0$.
:::
:::{takeaway}
A wave that travels a distance $z$ has its amplitude multiplied by $e^{-\alpha z}$, and $\alpha z$ is the loss in nepers. One neper is $8.686$ dB.
:::

The square root $\gamma$ is the **propagation constant**. It is complex,
because the series impedance and the shunt admittance are complex, so we write
it as a real part $\alpha$ and an imaginary part $\beta$. The figure draws
$\gamma$ in the complex plane, with $\alpha$ along the real axis and $j\beta$
parallel to the imaginary axis. A square root has two
values that differ only in sign; we choose the root with $\alpha \ge 0$ and
$\beta > 0$, and the solution below carries both signs anyway. The units of
$\gamma$ are inverse meters, since $\gamma z$ must be dimensionless. We mark
the real part in **nepers** per meter and the imaginary part in **radians** per
meter to keep track of what each one does: the solution will show that $\alpha$
sets how fast the wave decays and $\beta$ sets how fast its phase changes. The
**neper** measures decay: a wave that travels a distance $z$ has its amplitude
multiplied by $e^{-\alpha z}$, and $\alpha z$ is the loss in nepers. In
decibels, a loss of one neper is $20\log_{10} e = 8.686$ dB. Lesson 5 computes
$\alpha$ and $\beta$ for a real cable.
::::

::::{frame} The Current Obeys the Same Equation
:::{present}
<img src="../../viz/img/L04-cell-phasor.svg"
     alt="One section of the line in phasor form: the series resistance and inductance together are the impedance R prime plus j omega L prime, times delta z, and the shunt conductance and capacitance together are the admittance G prime plus j omega C prime, times delta z"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We differentiate the second phasor equation with respect to $z$.
$$-\frac{d^2\widetilde{I}(z)}{dz^2} = \class{q2}{\left(G' + j\omega C'\right)}\frac{d\widetilde{V}(z)}{dz}$$
:::
:::{step} We substitute the first phasor equation for $d\widetilde{V}/dz$.
$$-\frac{d^2\widetilde{I}(z)}{dz^2} = -\class{q2}{\left(G' + j\omega C'\right)}\class{q1}{\left(R' + j\omega L'\right)}\widetilde{I}(z)$$
:::
:::{step} The product is the same $\gamma^2$, because multiplication does not depend on order.
:class: result
$$\frac{d^2\widetilde{I}(z)}{dz^2} - \gamma^2\ \widetilde{I}(z) = 0$$
:::
:::{takeaway}
Differentiating and substituting **uncouples** the two equations: each one now contains a single unknown function.
:::

The same three steps uncouple the current. We differentiate the second phasor
equation with respect to $z$, substitute the first equation for
$d\widetilde{V}/dz$, and rearrange. The product of the two factors is the same
$\gamma^2$, because multiplication does not depend on order, so the current
obeys exactly the same wave equation as the voltage. The two equations are now
**uncoupled**: each one contains a single unknown function.
::::

::::{frame} An Exponential Solves the Wave Equation
:::{present}
<img src="../../viz/img/L04-roots.svg"
     alt="The two roots of the characteristic equation in the complex plane: plus gamma in the first quadrant and minus gamma, its mirror image through the origin, in the third"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We assume an exponential, because each derivative of $e^{sz}$ returns the same exponential times $s$.
$$\widetilde{V}(z) = A e^{sz}$$
:::
:::{step} We substitute it into the wave equation.
$$s^2 A e^{sz} - \gamma^2 A e^{sz} = 0$$
:::
:::{step} The factor $A e^{sz}$ is never zero, so we divide it out, which leaves the **characteristic equation**.
$$s^2 - \gamma^2 = 0$$
:::
:::{step} The characteristic equation has two roots, $s = \pm\gamma$.
:class: result
$$s = \class{q1}{-\gamma} \qquad \text{and} \qquad s = \class{q2}{+\gamma}$$
:::

The wave equation is a second-order linear differential equation with
constant coefficients, the same kind of equation that describes an RLC circuit
in time. We solve it the same way. We assume a solution of the form
$A e^{sz}$, because the derivative of an exponential is the same exponential
times a constant. Each derivative brings down a factor of $s$, so the second
derivative is $s^2 A e^{sz}$. Substituting into the wave equation, the factor
$A e^{sz}$ appears in both terms and is never zero, so we can divide it out.
What remains is the **characteristic equation**, $s^2 - \gamma^2 = 0$, and its
two roots are $s = +\gamma$ and $s = -\gamma$. In the complex plane the two
roots are mirror images through the origin, as the figure shows.
::::

::::{frame} The General Solution Is a Sum of Two Exponentials
:::{present}
<img src="../../viz/img/L04-two-solutions.svg"
     alt="The magnitudes of the two solutions along the line from the source to the load: e to the minus gamma z falls toward the load, and e to the plus gamma z rises toward the load"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each root gives one solution.
$$\class{q1}{e^{-\gamma z}} \qquad \text{and} \qquad \class{q2}{e^{+\gamma z}}$$
:::
:::{step} The wave equation is linear, so the **general solution** is the sum of the two, each with its own complex constant.
:class: result
$$\widetilde{V}(z) = V_0^+ \class{q1}{e^{-\gamma z}} + V_0^- \class{q2}{e^{+\gamma z}}$$
:::
:::{step} The current has the same form, with its own constants.
:class: result
$$\widetilde{I}(z) = I_0^+ \class{q1}{e^{-\gamma z}} + I_0^- \class{q2}{e^{+\gamma z}}$$
:::
:::{takeaway}
The source and the load set the constants, and Lesson 5 relates $I_0^\pm$ to $V_0^\pm$.
:::

Each root gives one solution, and because the wave equation is linear, any sum
of solutions is also a solution. A second-order equation has exactly two
independent solutions, so the **general solution** is the sum of the two, each
with its own constant. The figure plots the magnitude of each exponential
from the source to the load: the magnitude of $e^{-\gamma z}$ is
$e^{-\alpha z}$, which falls as $z$ increases, and the magnitude of
$e^{+\gamma z}$ is $e^{\alpha z}$, which rises. We name the constants
$V_0^+$ and $V_0^-$ for reasons the next two frames make clear. The current has the same form with its own
constants, $I_0^+$ and $I_0^-$. The four constants are not independent: the
current and voltage must still satisfy the first-order phasor equations, and
Lesson 5 uses that to find $I_0^\pm$ from $V_0^\pm$. The source and load set
the rest, which is the subject of Lesson 6.
::::

::::{frame} In Time, Each Term Is a Sinusoid Inside an Exponential Envelope
:::{present}
<img src="../../viz/img/L04-snapshot.svg"
     alt="The two terms of the voltage along the line at one instant. The first is a sinusoid whose envelope, e to the minus alpha z, shrinks toward the load. The second is a sinusoid whose envelope, e to the alpha z, shrinks toward the source."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We multiply the phasor by $e^{j\omega t}$ and take the real part.
$$v(z,t) = \text{Re}\left[\widetilde{V}(z) e^{j\omega t}\right]$$
:::
:::{step} We write $\gamma = \alpha + j\beta$, and each constant as a magnitude and a phase, $V_0^\pm = \left\vert V_0^\pm\right\vert e^{j\phi^\pm}$.
$$\begin{aligned} v(z,t) = \text{Re}\big[ &\left\vert V_0^+\right\vert e^{j\phi^+} e^{-\alpha z} e^{-j\beta z} e^{j\omega t} \\ &+ \left\vert V_0^-\right\vert e^{j\phi^-} e^{\alpha z} e^{j\beta z} e^{j\omega t}\big] \end{aligned}$$
:::
:::{step} The real factors come outside the real part, and the real part of $e^{j\theta}$ is $\cos\theta$.
:class: result
$$\begin{aligned} v(z,t) = &\ \class{q1}{\left\vert V_0^+\right\vert e^{-\alpha z} \cos\left(\omega t - \beta z + \phi^+\right)} \\ &+ \class{q2}{\left\vert V_0^-\right\vert e^{\alpha z} \cos\left(\omega t + \beta z + \phi^-\right)} \end{aligned}$$
:::

To see what the solution looks like on the line, we return to the time domain:
multiply the phasor by $e^{j\omega t}$ and take the real part. We write each
complex constant as a magnitude and a phase, and split each exponential
$e^{\mp\gamma z}$ into a real part $e^{\mp\alpha z}$ and an imaginary part
$e^{\mp j\beta z}$. The real exponentials and the magnitudes are real numbers,
so they come outside the real part. The remaining imaginary exponentials
combine into a single $e^{j(\cdot)}$, and the real part of $e^{j\theta}$ is
$\cos\theta$. The result is two sinusoids, each multiplied by an exponential in
$z$. The figure shows each term along the line at one instant. The exponential
is the **envelope** of the sinusoid, drawn dashed: the crests of the first term
touch $e^{-\alpha z}$, and the crests of the second touch $e^{\alpha z}$.
::::

::::{frame} One Wave Travels Toward the Load and One Toward the Source
:::{present}
<img src="../../viz/img/L04-travel.svg"
     alt="Each term of the voltage at two instants. A crest of the first term has moved toward the load and shrunk. A crest of the second term has moved toward the source and shrunk."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A crest of the first term sits where the argument of its cosine is zero.
$$\omega t - \beta z + \phi^+ = 0$$
:::
:::{step} Its position grows as $t$ grows, so the first term travels in $+z$, toward the load.
$$\class{q1}{z = \frac{\omega t + \phi^+}{\beta}}$$
:::
:::{step} A crest of the second term moves in $-z$, toward the source.
$$\class{q2}{z = -\frac{\omega t + \phi^-}{\beta}}$$
:::
:::{takeaway}
The voltage on any line is the sum of an **incident** wave and a **reflected** wave, and each decays in its own direction of travel.
:::

A crest of the first term sits wherever its cosine argument
$\omega t - \beta z + \phi^+$ is zero. Solving for its position gives
$z = (\omega t + \phi^+)/\beta$, which grows as $t$ grows, so the crest moves in
the $+z$ direction. Every point of constant phase does the same, so the whole
first term is a wave traveling toward the load, and its amplitude
$\left\vert V_0^+\right\vert e^{-\alpha z}$ shrinks as it goes. That is why we
named its constant $V_0^+$. In the second term the crest sits at
$z = -(\omega t + \phi^-)/\beta$, which moves in the $-z$ direction, toward the
source; its amplitude $\left\vert V_0^-\right\vert e^{\alpha z}$ shrinks as $z$
decreases, so this wave also decays in its own direction of travel. The figure
draws each term at a time $t$, faded, and again a quarter of a period later,
and marks one crest at both times. The voltage
on any line is the sum of an **incident** wave and a **reflected** wave.
::::

::::{frame} The Two Waves
:class: viz-frame

:::{present}
<iframe src="../../viz/traveling-waves.html"
        width="100%" height="474"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="The forward and backward traveling waves of the general solution, with attenuation, and their sum"
        data-autosize>
</iframe>
:::

The widget plots the two terms of the solution over three wavelengths, with
$\left\vert V_0^+\right\vert = 1$. The dots ride one crest of each wave so you
can see which way it moves. Start with no backward wave and set $\alpha\lambda$
to zero: the forward wave moves to the right at constant amplitude. Raise
$\alpha\lambda$, the attenuation over one wavelength, and the wave shrinks as it
travels; at $\alpha\lambda = 0.1$ Np it loses $0.87$ dB per wavelength and
reaches $0.74$ of its starting amplitude after three. Now raise
$\left\vert V_0^-\right\vert$: the backward wave enters from the right and
shrinks as it travels left. The sum, in blue, no longer looks like a single
traveling wave. Lesson 6 shows that the sum forms a standing wave, and that the
load sets the size of the backward wave.
::::

::::{frame} On a Lossless Line the Waves Do Not Decay
:::{present}
<img src="../../viz/img/L04-cell-lossless.svg"
     alt="One section of a lossless line in phasor form: the series impedance j omega L prime delta z and the shunt admittance j omega C prime delta z, with no resistance and no conductance"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We set $R' = 0$ and $G' = 0$, which leaves a negative real number under the square root.
$$\gamma = \sqrt{\class{q1}{\left(j\omega L'\right)}\class{q2}{\left(j\omega C'\right)}} = \sqrt{-\omega^2 L'C'} = j\omega\sqrt{L'C'}$$
:::
:::{step} The propagation constant is purely imaginary, so the attenuation constant is zero.
:class: result
$$\alpha = 0, \qquad \beta = \omega\sqrt{L'C'}$$
:::
:::{step} RG-58 has $L' = 259$ nH/m and $C' = 96.8$ pF/m, which set its phase constant at 100 MHz.
$$\beta = 2\pi \times 10^8 \sqrt{259 \times 10^{-9} \times 96.8 \times 10^{-12}} = 3.15\ \text{rad/m}$$
:::
:::{takeaway}
The phase changes by $2\pi$ every $2\pi/3.15 = 2.0$ m, which is the wavelength Lesson 3 found for this cable at 100 MHz.
:::

On a lossless line the product under the square root is $j^2\omega^2 L'C'$,
which is a negative real number. Its square root is purely imaginary, so the
attenuation constant is zero and the phase constant is $\omega\sqrt{L'C'}$.
Both waves travel without decaying. For RG-58, with $L' = 259$ nH/m and
$C' = 96.8$ pF/m from Lesson 3, at 100 MHz,

$$\beta = 2\pi \times 10^8 \sqrt{259 \times 10^{-9} \times 96.8 \times 10^{-12}} = 2\pi \times 10^8 \times 5.01 \times 10^{-9} = 3.15\ \text{rad/m}$$

so the phase changes by one full cycle, $2\pi$ radians, every
$2\pi/3.15 = 2.0$ m. That is the 2 m wavelength Lesson 3 found for this cable
at 100 MHz, now derived from $L'$ and $C'$.
::::

::::{frame} Example Problem: An Incident Wave on a Lossy Line
:::{present}
At $100$ MHz a line has $\gamma = 0.04 + j\pi$ per meter and carries only an incident wave, $V_0^+ = 8\angle 30^\circ$ V.

- Find $\widetilde{V}$ and $v(t)$ at $z = -2.5$ m.
- Find the loss in dB from there to $z = 0$.
:::

:::{admonition} Example problem — solution
:class: tip
The line carries no reflected wave, so $V_0^- = 0$ and the general solution has
one term. We split $\gamma$ into $\alpha = 0.04$ Np/m and $\beta = \pi$ rad/m:

$$\widetilde{V}(z) = V_0^+ e^{-\gamma z} = 8 e^{j30^\circ} e^{-0.04z} e^{-j\pi z}\ \text{V}$$

At $z = -2.5$ m the real exponential sets the amplitude and the imaginary
exponential adds to the phase:

$$\begin{aligned} \left\vert\widetilde{V}(-2.5)\right\vert &= 8 e^{-0.04 \times (-2.5)} = 8 e^{0.1} = 8 \times 1.105 = 8.84\ \text{V} \\ \angle\widetilde{V}(-2.5) &= 30^\circ - \pi \times (-2.5)\ \text{rad} = 30^\circ + 450^\circ = 480^\circ \end{aligned}$$

We subtract $360^\circ$ from the phase, which leaves $120^\circ$:

$$\widetilde{V}(-2.5) = 8.84\angle 120^\circ\ \text{V}$$

To return to the time domain we multiply by $e^{j\omega t}$ and take the real
part, with $\omega = 2\pi \times 10^8$ rad/s:

$$v(-2.5, t) = 8.84\cos\left(2\pi \times 10^8\ t + 120^\circ\right)\ \text{V}$$

The amplitude is larger at $z = -2.5$ m than at $z = 0$ because that point is
closer to the source, and the incident wave decays as it travels the last
$2.5$ m. Over that distance $\alpha z$ changes by $0.04 \times 2.5 = 0.1$ Np,
and a loss of one neper is $8.686$ dB, so the loss is

$$8.686 \times 0.1 = 0.87\ \text{dB}$$

The ratio of the two amplitudes gives the same loss:

$$20\log_{10}\frac{8.84}{8} = 0.87\ \text{dB}$$

The wavelength is $2\pi/\beta = 2$ m, so $2.5$ m is one and a quarter
wavelengths. The phase at $z = 0$ therefore lags the phase at $z = -2.5$ m by
$450^\circ$, which is one full cycle plus $90^\circ$.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Phasor rule | Time derivative becomes multiplication by $j\omega$ | $\partial/\partial t \to j\omega$ |
| Phasor telegrapher's equations | Series impedance and shunt admittance per meter | $R' + j\omega L'$, $G' + j\omega C'$ |
| Wave equation | Uncoupled by differentiating one equation and substituting the other | $\frac{d^2\widetilde{V}}{dz^2} - \gamma^2\widetilde{V} = 0$ |
| $\gamma = \alpha + j\beta$ | Propagation constant: attenuation and phase constants | $\gamma^2 = (R' + j\omega L')(G' + j\omega C')$ |
| Characteristic equation | From the trial solution $Ae^{sz}$ | $s = \pm\gamma$ |
| General solution | Incident plus reflected wave | $V_0^+ e^{-\gamma z} + V_0^- e^{+\gamma z}$ |
| Lossless line | No attenuation | $\alpha = 0$, $\beta = \omega\sqrt{L'C'}$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L04_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L04_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 5**: relate the current to the voltage, which defines $Z_0$, and read the speed, wavelength, and loss out of $\gamma$.
- **Lesson 6**: the load sets $V_0^-$.
:::

Today we solved the wave equation and found that the voltage on any line is the
sum of two traveling waves. Two questions remain before we can use the
solution. The first is how the current in each wave relates to its voltage; the
answer is the characteristic impedance $Z_0$, which Lesson 5 derives from the
phasor equations. The second is what the propagation constant means in
numbers: how fast the wave travels, how long a wavelength is, and how much a
real cable attenuates it. Lesson 5 answers both, and Lesson 6 then terminates
the line in a load and finds the reflected wave.

Before Lesson 5, read sections 3.7 through 3.9 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
