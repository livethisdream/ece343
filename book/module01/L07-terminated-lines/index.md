---
frame_view: true
---

# L7 - Terminated Transmission Lines

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Terminated Transmission Lines</h1>

<div class="title-rule"></div>

Today we find the impedance a source sees through a length of line.

Module 1: Foundations · Lesson 7

<div class="title-hero"><img src="../../viz/img/L07-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 2">
  <li>I can use the transmission line equation to calculate the voltage/current at an arbitrary point on a specified transmission line.</li>
  <li>I can use the transmission line equation to match a load to a source using a length of transmission line.</li>
</ol>

:::{depth}
Lesson 6 terminated a line in a load and found that the load sets the
reflected wave. The incident and reflected waves add to a standing wave, so the
ratio of total voltage to total current changes from point to point along the
line. Today we compute that ratio at the source end: the **input impedance**
of a line of length $\ell$ terminated in $Z_L$. The result is the **transmission
line equation**, and it explains why a length of line can turn a short circuit
into an inductor, an open circuit into a capacitor, or a $100\ \Omega$ load into
$50\ \Omega$. With $Z_\text{in}$ in hand we connect a source, find the amplitude
of the incident wave, and compute the voltage and current at any point on the
line. We finish with the power that reaches the load, which justifies the
$\vert\Gamma\vert^2$ rule from Lesson 6.
:::
::::

::::{frame} Where We Were
:::{present}
<img src="../../viz/img/L07-line-waves.svg"
     alt="A line of characteristic impedance Z0 and length ell runs from its source end at z = minus ell to a load ZL at z = 0. An arrow labeled V0 plus points along the line toward the load, and an arrow labeled Gamma V0 plus points back toward the source"
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} **Lesson 6:** the load sets the reflected wave, so one amplitude and $\Gamma$ describe the voltage everywhere.
$$\begin{aligned} \widetilde{V}(z) &= \class{q1}{V_0^+ e^{-j\beta z}} + \class{q2}{\Gamma V_0^+ e^{+j\beta z}} \\ &= V_0^+ \left(e^{-j\beta z} + \Gamma e^{+j\beta z}\right) \end{aligned}$$
:::
:::{step} Each wave's current is its voltage divided by $Z_0$, with a minus sign on the reflected wave.
$$\widetilde{I}(z) = \frac{V_0^+}{Z_0} \left(e^{-j\beta z} - \Gamma e^{+j\beta z}\right)$$
:::
:::{step} The load and the line set the reflection coefficient.
$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$
:::
:::{takeaway}
The load sits at $z = 0$ and the source end of the line at $z = -\ell$. Today we evaluate the voltage and the current at the source end.
:::

Lesson 6 substituted $V_0^- = \Gamma V_0^+$ into the wave solution on a
lossless line, so one amplitude and the reflection coefficient describe the
voltage everywhere. The current follows from Lesson 5: each wave's current is
its voltage divided by $Z_0$, with a minus sign on the reflected wave because
it travels in the $-z$ direction. The figure draws the line with both of its
ends named: the load sits at $z = 0$ and the source end of the line at
$z = -\ell$, so the line is $\ell$ long. Today we evaluate the voltage and the
current at the source end.
::::

::::{frame} The Source Sees the Input Impedance of the Line
:::{present}
<img src="../../viz/img/L07-input-impedance.svg"
     alt="Above: a load ZL at z = 0 terminates a line of characteristic impedance Z0, and Zin is the impedance looking into the line at z = minus ell. Below: the same pair of terminals with the single impedance Zin across them"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The source connects to the line, not to the load, so it responds to the total voltage and the total current at $z = -\ell$.
:::
:::{step} Their ratio is the **input impedance** of the line.
:class: result
$$\class{q1}{Z_\text{in}} = \frac{\widetilde{V}(-\ell)}{\widetilde{I}(-\ell)}$$
:::
:::{step} A single impedance equal to $\class{q1}{Z_\text{in}}$ draws the same current and the same power from the source.
:::
:::{takeaway}
$Z_\text{in}$ reduces any line and load to one impedance in the source's circuit.
:::

The source does not connect to the load; it connects to the line. What the
source sees at its terminals is the ratio of the total voltage to the total
current at $z = -\ell$, which we call the **input impedance** $Z_\text{in}$. If
we replaced the line and the load with a single impedance equal to
$Z_\text{in}$, as in the lower half of the figure, the source could not tell
the difference: it would deliver the same current and the same power. That
equivalence is what makes $Z_\text{in}$ useful. It reduces any line and load to
one impedance in the source's circuit.
::::

::::{frame} The Amplitude Cancels at the Source End
:class: chain

:::{step} We substitute $z = -\ell$ into the voltage and the current, which exchanges the signs of the two exponents.
$$Z_\text{in} = \frac{V_0^+ \left(e^{+j\beta\ell} + \Gamma e^{-j\beta\ell}\right)}{\frac{V_0^+}{Z_0} \left(e^{+j\beta\ell} - \Gamma e^{-j\beta\ell}\right)}$$
:::
:::{step} The amplitude $V_0^+$ cancels, and $Z_0$ moves from the denominator's denominator to the front.
:class: result
$$Z_\text{in} = Z_0\ \frac{e^{+j\beta\ell} + \Gamma e^{-j\beta\ell}}{e^{+j\beta\ell} - \Gamma e^{-j\beta\ell}}$$
:::
:::{takeaway}
The input impedance does not depend on how hard the source drives the line. It depends only on $Z_0$, $\Gamma$, and the electrical length $\beta\ell$.
:::

We substitute $z = -\ell$ into the voltage and current. Each $e^{-j\beta z}$
becomes $e^{+j\beta\ell}$, and each $e^{+j\beta z}$ becomes $e^{-j\beta\ell}$.
The amplitude $V_0^+$ appears in both the numerator and the denominator, so it
cancels, and $Z_0$ moves from the denominator's denominator to the front. The
input impedance does not depend on how hard the source drives the line, only on
$Z_0$, $\Gamma$, and the electrical length $\beta\ell$. This form is already
useful, and Lesson 10 builds the Smith chart on it.
::::

::::{frame} The Transmission Line Equation
:class: chain

:::{step} We substitute $\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$ and multiply the numerator and denominator by $Z_L + Z_0$.
$$Z_\text{in} = Z_0\ \frac{\left(Z_L + Z_0\right) e^{+j\beta\ell} + \left(Z_L - Z_0\right) e^{-j\beta\ell}}{\left(Z_L + Z_0\right) e^{+j\beta\ell} - \left(Z_L - Z_0\right) e^{-j\beta\ell}}$$
:::
:::{step} We collect the $Z_L$ terms and the $Z_0$ terms. By Euler's identity, each pair of exponentials is a cosine or a sine.
$$Z_\text{in} = Z_0\ \frac{2 Z_L \cos\beta\ell + 2jZ_0 \sin\beta\ell}{2 Z_0 \cos\beta\ell + 2jZ_L \sin\beta\ell}$$
:::
:::{step} We divide every term by $2\cos\beta\ell$, which gives the **transmission line equation** for a lossless line.
:class: result
$$Z_\text{in} = Z_0\ \frac{Z_L + jZ_0 \tan\beta\ell}{Z_0 + jZ_L \tan\beta\ell}$$
:::

To write the result in terms of the load, we substitute
$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$ and multiply the numerator and
denominator by $Z_L + Z_0$, which clears the fraction inside a fraction. Next
we collect the terms that multiply $Z_L$ and the terms that multiply $Z_0$. In
the numerator, $Z_L$ multiplies $e^{+j\beta\ell} + e^{-j\beta\ell} = 2\cos\beta\ell$
and $Z_0$ multiplies $e^{+j\beta\ell} - e^{-j\beta\ell} = 2j\sin\beta\ell$, by
Euler's identity; the denominator works the same way with the roles of $Z_L$
and $Z_0$ exchanged. Finally we divide every term by $2\cos\beta\ell$. The
result is the **transmission line equation** for a lossless line. (Lessons 2
through 4 used the plural, the transmission line equations, for the
telegrapher's equations. From here on, the singular means this formula for
$Z_\text{in}$.)
::::

::::{frame} Worked Example: 150 Ω Through λ/8
:::{present}
<img src="../../viz/img/L07-eighth-wave.svg"
     alt="The complex plane of Gamma. An arrow of length 0.5 along the real axis is the 150 ohm load. A second arrow of length 0.5, turned 90 degrees clockwise to point down, is 30 minus j 40 ohms, the impedance seen an eighth of a wavelength toward the source"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The line is $\lambda/8$ long, so $\beta\ell = \pi/4 = 45^\circ$ and $\tan\beta\ell = 1$.
:::
:::{step} We substitute the $\class{q1}{150\ \Omega}$ load and the $50\ \Omega$ line into the transmission line equation and divide through by 50.
$$Z_\text{in} = 50\ \frac{\class{q1}{150} + j50 \tan 45^\circ}{50 + j\class{q1}{150} \tan 45^\circ} = 50\ \frac{3 + j}{1 + j3}$$
:::
:::{step} We multiply the numerator and denominator by the conjugate of the denominator.
:class: result
$$Z_\text{in} = 50\ \frac{(3 + j)(1 - j3)}{1^2 + 3^2} = 50\ \frac{6 - j8}{10} = \class{q2}{30 - j40\ \Omega}$$
:::
:::{step} The reflection coefficient turns by $2\beta\ell = 90^\circ$ toward the source, from $\class{q1}{0.5}$ to $\class{q2}{0.5\angle -90^\circ}$, and its magnitude does not change.
:::
:::{takeaway}
A resistor seen through $\lambda/8$ of line looks like a resistor in series with a capacitor, and the VSWR is 3 at both ends.
:::

:::{admonition} Worked example — a resistive load through an eighth of a wavelength
:class: tip
A $150\ \Omega$ load terminates a $50\ \Omega$ line that is $\lambda/8$ long. The
electrical length is $\beta\ell = \frac{2\pi}{\lambda}\cdot\frac{\lambda}{8} = \frac{\pi}{4}$,
so $\tan\beta\ell = 1$. Dividing the numerator and denominator by 50,

$$Z_\text{in} = 50\ \frac{3 + j}{1 + j3} = 50\ \frac{(3 + j)(1 - j3)}{1^2 + 3^2} = 50\ \frac{6 - j8}{10} = 30 - j40\ \Omega$$

The load reflects with $\Gamma = 0.5$, a VSWR of 3. Moving $\lambda/8$ toward the
source rotates the reflection coefficient by $2\beta\ell = 90^\circ$ to
$0.5\angle -90^\circ$, and $30 - j40\ \Omega$ is exactly the load that gave
$0.5\angle -90^\circ$ in the Lesson 6 practice set. The magnitude of the
reflection coefficient, and so the VSWR, is the same everywhere on a lossless
line; only the impedance changes. The figure draws both reflection
coefficients in the complex plane: the two arrows have the same length, and
the one seen from the source end points $90^\circ$ clockwise from the one at
the load.
:::
::::

::::{frame} Input Impedance Along the Line
:class: viz-frame

:::{present}
<iframe src="../../viz/input-impedance.html"
        width="100%" height="497"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Normalized input resistance and reactance of a terminated 50 ohm line against distance from the load"
        data-autosize>
</iframe>
:::

The widget plots the input impedance of a $50\ \Omega$ line, normalized to
$Z_0$, as the source end moves a distance $d$ away from the load. The pattern
repeats every $\lambda/2$, so the plot covers half a wavelength. Start with the
$150\ \Omega$ load and move the cursor to $\lambda/8$: the readout shows
$30 - j40\ \Omega$. Then try the short and open presets, and notice where the
reactance passes through zero and where it runs off to infinity. The purple
curve is the resistance and the teal curve is the reactance. The green dots
mark where the input resistance equals $Z_0$; Lesson 8 uses them.
::::

::::{frame} The Line and Its Load Form a Voltage Divider with the Source
:class: figure-first

:::{present}
<img src="../../viz/img/L07-source-circuit.svg"
     alt="Left: a generator Vg with internal impedance Zg connects at z = minus ell to a line of characteristic impedance Z0 that ends in a load ZL at z = 0. Right: the same generator and Zg with the line and load replaced by the single impedance Zin, and the voltage V of minus ell across it"
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A real source is a generator voltage $V_g$ in series with an internal impedance $Z_g$, connected to the line at $z = -\ell$.
:::
:::{step} At those terminals the line and the load are equivalent to $\class{q1}{Z_\text{in}}$, so the circuit on the right replaces the one on the left.
:::
:::{step} The circuit on the right is a voltage divider, which gives the total voltage at the input of the line.
:class: result
$$\widetilde{V}(-\ell) = V_g\ \frac{\class{q1}{Z_\text{in}}}{Z_g + \class{q1}{Z_\text{in}}}$$
:::
:::{takeaway}
The divider gives the sum of the incident and reflected waves at $z = -\ell$, not the incident wave alone.
:::

So far $V_0^+$ has been an unknown amplitude. The source sets it. A real source
is a generator voltage $V_g$ in series with an internal impedance $Z_g$,
connected to the line at $z = -\ell$. At those terminals the line and the load
are equivalent to $Z_\text{in}$, so the circuit on the right is an ordinary
voltage divider, and it gives the total voltage at the input of the line. That
voltage is the sum of the incident and reflected waves at $z = -\ell$, not the
incident wave alone.
::::

::::{frame} The Divider Sets the Amplitude of the Incident Wave
:class: chain

:::{step} The wave solution and the voltage divider describe the same voltage at $z = -\ell$, so we set them equal.
$$V_0^+ \left(e^{+j\beta\ell} + \Gamma e^{-j\beta\ell}\right) = V_g\ \frac{Z_\text{in}}{Z_g + Z_\text{in}}$$
:::
:::{step} We solve for the amplitude of the incident wave.
:class: result
$$V_0^+ = V_g\ \frac{Z_\text{in}}{Z_g + Z_\text{in}} \cdot \frac{1}{e^{+j\beta\ell} + \Gamma e^{-j\beta\ell}}$$
:::
:::{step} With $V_0^+$ known, the expressions from Lesson 6 give the voltage and the current at any $z$ between $-\ell$ and $0$.
$$\begin{aligned} \widetilde{V}(z) &= V_0^+ \left(e^{-j\beta z} + \Gamma e^{+j\beta z}\right) \\ \widetilde{I}(z) &= \frac{V_0^+}{Z_0} \left(e^{-j\beta z} - \Gamma e^{+j\beta z}\right) \end{aligned}$$
:::
:::{takeaway}
The procedure has four steps: $\Gamma$ from the load, $Z_\text{in}$ from the transmission line equation, $V_0^+$ from the divider, then $\widetilde{V}(z)$ and $\widetilde{I}(z)$ where we need them.
:::

The wave solution and the voltage divider describe the same voltage at
$z = -\ell$, so we set them equal and solve for $V_0^+$. With $V_0^+$ known,
the two expressions from Lesson 6 give the voltage and the current at any point
on the line: substitute the value of $z$, which is negative everywhere between
the source and the load. The procedure has four steps. Find $\Gamma$ from the
load, find $Z_\text{in}$ from the transmission line equation, find $V_0^+$ from
the divider, and evaluate $\widetilde{V}(z)$ and $\widetilde{I}(z)$ where we
need them.
::::

::::{frame} Worked Example: Voltage and Current at the Load
:::{present}
<img src="../../viz/img/L07-phasors.svg"
     alt="Voltage phasors in the complex plane. At the load, the incident voltage V0 plus, 5 volts at minus 45 degrees, and the reflected voltage Gamma V0 plus, 2.5 volts at minus 45 degrees, lie head to tail and add to 7.5 volts at minus 45 degrees. At the input, drawn faded, the incident voltage lies along the real axis and the reflected voltage points straight down, and they add to 5 minus j 2.5 volts"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} With $V_g = 10\ \text{V}$ and $Z_g = 50\ \Omega$, the divider gives the input voltage.
$$\widetilde{V}(-\ell) = 10\ \frac{30 - j40}{80 - j40} = 5 - j2.5\ \text{V}$$
:::
:::{step} We divide by the sum of the two waves at the input, where $\beta\ell = 45^\circ$.
$$V_0^+ = \frac{5 - j2.5}{e^{+j45^\circ} + 0.5 e^{-j45^\circ}} = 5\angle -45^\circ\ \text{V}$$
:::
:::{step} At the load, $z = 0$, the two waves are in phase, so their voltages add and their currents subtract.
:class: result
$$\begin{aligned} \widetilde{V}(0) &= \class{q1}{V_0^+} + \class{q2}{\Gamma V_0^+} = 7.5\angle -45^\circ\ \text{V} \\ \widetilde{I}(0) &= \frac{V_0^+}{50} (1 - 0.5) = 50\angle -45^\circ\ \text{mA} \end{aligned}$$
:::
:::{takeaway}
The ratio of the two is $7.5/0.05 = 150\ \Omega$, the load impedance, and the load absorbs $\frac{1}{2}(7.5)(0.05) = 0.188\ \text{W}$.
:::

:::{admonition} Worked example — a 10 V source and the 150 Ω load
:class: tip
A source with $V_g = 10\ \text{V}$ and $Z_g = 50\ \Omega$ drives the line of the
earlier example, so $\Gamma = 0.5$, $\beta\ell = 45^\circ$, and
$Z_\text{in} = 30 - j40\ \Omega$. The voltage divider gives the input voltage:

$$\widetilde{V}(-\ell) = 10\ \frac{30 - j40}{80 - j40} = 10\ \frac{(30 - j40)(80 + j40)}{80^2 + 40^2} = 10\ \frac{4000 - j2000}{8000} = 5 - j2.5\ \text{V}$$

To divide by $e^{+j45^\circ} + 0.5 e^{-j45^\circ}$ we factor out $e^{+j45^\circ}$,
which leaves $1 + 0.5 e^{-j90^\circ} = 1 - j0.5$:

$$V_0^+ = \frac{5 - j2.5}{e^{+j45^\circ}\left(1 - j0.5\right)} = \frac{5\left(1 - j0.5\right)}{e^{+j45^\circ}\left(1 - j0.5\right)} = 5\angle -45^\circ\ \text{V}$$

At the load, $z = 0$ and both exponentials equal one, so
$\widetilde{V}(0) = 7.5\angle -45^\circ\ \text{V}$ and
$\widetilde{I}(0) = 50\angle -45^\circ\ \text{mA}$. Their ratio is
$7.5/0.05 = 150\ \Omega$, the load impedance, as it must be. The load absorbs
$\frac{1}{2}(7.5)(0.05) = 0.188\ \text{W}$. The incident amplitude is
$V_g/2$ here because $Z_g = Z_0$: a source matched to the line launches half of
$V_g$ onto it and absorbs the reflected wave when it returns. The $-45^\circ$ is
the phase delay of $\lambda/8$ of line. The figure adds the two waves as
phasors. At the load they point in the same direction, because $\Gamma$ is
real and positive. At the input, drawn faded, the incident wave is
$45^\circ$ earlier and the reflected wave $45^\circ$ later, so they are
$90^\circ$ apart and add to $5 - j2.5\ \text{V}$.
:::
::::

::::{frame} A Shorted or an Open Line Is a Pure Reactance
:class: compare

:::{step} A short circuit has $Z_L = 0$, which we substitute directly.
<img src="../../viz/img/L07-short.svg"
     alt="The input reactance of a shorted line against its length: zero at zero length, rising through inductive values to infinity at a quarter wavelength, then capacitive values rising back to zero at a half wavelength">

$$Z_\text{in} = Z_0\ \frac{0 + jZ_0 \tan\beta\ell}{Z_0 + 0} = \class{q2}{jZ_0 \tan\beta\ell}$$
:::
:::{step} For an open circuit we divide the numerator and denominator by $Z_L$, then let $Z_L \to \infty$.
<img src="../../viz/img/L07-open.svg"
     alt="The input reactance of an open line against its length: capacitive values rising from minus infinity at zero length to zero at a quarter wavelength, then inductive values rising to infinity at a half wavelength">

$$\begin{aligned} Z_\text{in} &= Z_0\ \frac{1 + j\frac{Z_0}{Z_L} \tan\beta\ell}{\frac{Z_0}{Z_L} + j\tan\beta\ell} \\ &\to \frac{Z_0}{j\tan\beta\ell} = \class{q2}{-jZ_0 \cot\beta\ell} \end{aligned}$$
:::
:::{takeaway}
A short or an open dissipates nothing, so the input impedance is a pure reactance, and its sign flips every $\lambda/4$.
:::

For a short circuit we set $Z_L = 0$ directly. For an open circuit we cannot
substitute infinity, so we first divide the numerator and denominator by $Z_L$
and then let $Z_L \to \infty$, which removes every term with $Z_0/Z_L$. Both
results are purely imaginary: a line terminated in a short or an open dissipates
nothing, so it can only store energy, and its input impedance is a pure
reactance. Which reactance depends on the length. A shorted line shorter than
$\lambda/4$ has positive reactance, like an inductor; an open line shorter than
$\lambda/4$ has negative reactance, like a capacitor. The tangent and the
cotangent change sign every quarter wavelength, so the sign of the reactance
flips each time the line grows by $\lambda/4$: a shorted line between
$\lambda/4$ and $\lambda/2$ long is capacitive, and an open line of that length
is inductive. The two figures plot each reactance against the length of the
line, from zero to $\lambda/2$.
::::

::::{frame} A Stub Stands In for an Inductor or a Capacitor
:::{present}
<img src="../../viz/img/L07-stubs.svg"
     alt="A shorted stub shorter than a quarter wavelength acts as an inductor, and an open stub shorter than a quarter wavelength acts as a capacitor"
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **stub** is a short length of line that ends in a short or an open. A shorted stub $\lambda/8$ long has $\tan\beta\ell = 1$.
$$Z_\text{in} = jZ_0 \tan\beta\ell = j50\ \Omega$$
:::
:::{step} In RG-58 at 1 GHz the wavelength is $20$ cm, so the stub is $2.5$ cm long.
$$\lambda = \frac{v_p}{f} = \frac{2.0 \times 10^8}{10^9} = 20\ \text{cm}$$
:::
:::{step} An inductor with the same reactance at 1 GHz has $\omega L = 50\ \Omega$.
:class: result
$$L = \frac{50}{2\pi \times 10^9} = 7.96\ \text{nH}$$
:::
:::{takeaway}
The stub's reactance changes with frequency differently than an inductor's, so the two are equivalent at one frequency.
:::

We call a short length of line with a short or an open at its end a **stub**,
and at microwave frequencies stubs replace inductors and capacitors, which are
hard to build with accurate values above a few gigahertz. A shorted stub
$\lambda/8$ long has $\tan\beta\ell = 1$, so $Z_\text{in} = j50\ \Omega$ on a
$50\ \Omega$ line. In RG-58 at 1 GHz, $\lambda = v_p/f = 20$ cm, so the stub is
2.5 cm long, and it presents the same reactance as an inductor with
$L = \frac{50}{2\pi \times 10^9} = 7.96$ nH. The stub's reactance changes with
frequency differently than an inductor's, so the equivalence holds at one
frequency. Lesson 9 uses stubs to build matching networks.
::::

::::{frame} Matched and Half-Wave Lines
:class: compare

:::{step} A **matched** line has no reflected wave, so its input impedance is $Z_0$ at any length.
<img src="../../viz/img/L07-matched.svg"
     alt="A line of any length terminated in a load equal to Z0; the input impedance is Z0">

$$\class{q2}{Z_\text{in}} = Z_0\ \frac{Z_0 + jZ_0 \tan\beta\ell}{Z_0 + jZ_0 \tan\beta\ell} = Z_0$$
:::
:::{step} A **half-wave** line has $\beta\ell = \pi$, so $\tan\beta\ell = 0$ and the input impedance equals the load impedance.
<img src="../../viz/img/L07-half-wave.svg"
     alt="A line half a wavelength long terminated in a load ZL; the input impedance is ZL">

$$\class{q2}{Z_\text{in}} = Z_0\ \frac{Z_L + 0}{Z_0 + 0} = \class{q1}{Z_L}$$
:::
:::{takeaway}
A half-wave line moves the load to a new location without changing what the source sees, at the frequency where it is exactly $\lambda/2$ long.
:::

A **matched** line has no reflected wave, so the ratio of voltage to current is
$Z_0$ everywhere, and the input impedance is $Z_0$ at any length. A
**half-wave** line, $\ell = \lambda/2$, has $\beta\ell = \pi$ and $\tan\beta\ell = 0$,
so the input impedance equals the load impedance, whatever the load. The same
holds for any whole number of half wavelengths. A half-wave line is transparent:
it moves the load to a new location without changing what the source sees, at
the frequency where it is exactly $\lambda/2$ long.
::::

::::{frame} A Quarter-Wave Line Inverts the Load
:::{present}
<img src="../../viz/img/L07-inversion.svg"
     alt="Impedance on a logarithmic axis centered on Z0 = 50 ohms. An arc labeled lambda over 4 carries the load ZL at 25 ohms to its mirror image Zin at 100 ohms, and a second arc joins a short circuit at one end of the axis to an open circuit at the other"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} At $\ell = \lambda/4$, $\beta\ell = \pi/2$ and $\tan\beta\ell$ is infinite, so we first divide the numerator and denominator by $\tan\beta\ell$.
$$Z_\text{in} = Z_0\ \frac{\frac{Z_L}{\tan\beta\ell} + jZ_0}{\frac{Z_0}{\tan\beta\ell} + jZ_L}$$
:::
:::{step} The terms divided by $\tan\beta\ell$ vanish.
:class: result
$$\class{q2}{Z_\text{in}} = Z_0\ \frac{jZ_0}{j\class{q1}{Z_L}} = \frac{Z_0^2}{\class{q1}{Z_L}}$$
:::
:::{step} A $\class{q1}{25\ \Omega}$ load on a $50\ \Omega$ line looks like $\class{q2}{100\ \Omega}$.
$$Z_\text{in} = \frac{50^2}{25} = 100\ \Omega$$
:::
:::{takeaway}
A quarter-wave line **inverts** the load impedance about $Z_0$: a short becomes an open, and an open becomes a short.
:::

At $\ell = \lambda/4$, $\beta\ell = \pi/2$ and $\tan\beta\ell$ is infinite, so
we divide the numerator and denominator by $\tan\beta\ell$ before taking the
limit. The terms divided by $\tan\beta\ell$ vanish, and what remains is
$Z_0^2/Z_L$. A quarter-wave line **inverts** the load impedance about $Z_0$: a
short becomes an open, an open becomes a short, and a $25\ \Omega$ load on a
$50\ \Omega$ line looks like $50^2/25 = 100\ \Omega$. The figure places
impedance on a logarithmic axis centered on $Z_0$, where the load and the
input impedance are mirror images.
::::

::::{frame} The Quarter-Wave Transformer
:class: figure-first

:::{present}
<img src="../../viz/img/L07-transformer.svg"
     alt="A main line of characteristic impedance Z0 joins a quarter-wave section of characteristic impedance Z1, which ends in a real load RL. Zin is the impedance looking into the section at the junction"
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We insert a quarter-wave section of a different line, with characteristic impedance $\class{q1}{Z_1}$, between the main line and a real load $R_L$.
:::
:::{step} The section inverts the load about its own impedance, $\class{q1}{Z_1}$.
$$\class{q2}{Z_\text{in}} = \frac{\class{q1}{Z_1}^2}{R_L}$$
:::
:::{step} Setting $\class{q2}{Z_\text{in}}$ equal to $Z_0$ gives the geometric mean. A $100\ \Omega$ load on a $50\ \Omega$ line needs $70.7\ \Omega$.
:class: result
$$\begin{aligned} \class{q1}{Z_1} &= \sqrt{Z_0 R_L} \\ &= \sqrt{50 \times 100} = 70.7\ \Omega \end{aligned}$$
:::
:::{takeaway}
The match is exact only at the frequency where the section is $\lambda/4$ long, and it works only for a real load. Lessons 8 and 9 handle complex loads.
:::

The inversion gives a simple way to match a resistive load. We insert a
quarter-wave section of a *different* line, with characteristic impedance
$Z_1$, between the main line and the load. Seen through the section, the load
becomes $Z_1^2/R_L$, and setting that equal to $Z_0$ gives
$Z_1 = \sqrt{Z_0 R_L}$, the geometric mean of the two impedances. To match a
$100\ \Omega$ load to a $50\ \Omega$ line, the section needs
$Z_1 = \sqrt{50 \times 100} = 70.7\ \Omega$. The match is exact only at the
frequency where the section is $\lambda/4$ long, and it works only for a real
load; Lessons 8 and 9 handle complex loads.
::::

::::{frame} Power Delivered to the Load
:class: chain

:::{step} The time-average power past any point is half the real part of the voltage times the conjugate of the current.
$$P = \frac{1}{2}\text{Re}\left[\widetilde{V}\ \widetilde{I}^*\right]$$
:::
:::{step} We substitute both phasors. Conjugating the current flips the sign of every exponent and conjugates $\Gamma$.
$$\begin{aligned} P = \frac{\left\vert V_0^+\right\vert^2}{2Z_0}\ \text{Re}\big[ &\left(e^{-j\beta z} + \Gamma e^{+j\beta z}\right) \\ &\times \left(e^{+j\beta z} - \Gamma^* e^{-j\beta z}\right)\big] \end{aligned}$$
:::
:::{step} We multiply out, which gives four terms.
$$P = \frac{\left\vert V_0^+\right\vert^2}{2Z_0}\ \text{Re}\left[1 - \vert\Gamma\vert^2 + \Gamma e^{j2\beta z} - \Gamma^* e^{-j2\beta z}\right]$$
:::
:::{step} The last two terms are a number minus its own conjugate, which is purely imaginary, so the real part removes them.
:class: result
$$P = \frac{\left\vert V_0^+\right\vert^2}{2Z_0}\left(1 - \vert\Gamma\vert^2\right)$$
:::

The time-average power carried past any point is one half the real part of the
voltage phasor times the conjugate of the current phasor, the same rule as in
circuit analysis. We substitute both phasors; conjugating the current flips the
sign of every exponent and conjugates $\Gamma$. Multiplying out gives four
terms. Two of them are $1$ and $-\vert\Gamma\vert^2$, both real. The other two
are a number and minus its own conjugate, which is purely imaginary, so the real
part removes them. What remains does not depend on $z$.
::::

::::{frame} The Load Absorbs the Incident Power Minus the Reflected Power
:::{present}
<img src="../../viz/img/L07-power.svg"
     alt="The end of a line and its load. A wide arrow labeled P inc points toward the load, a thinner arrow labeled magnitude of Gamma squared times P inc points back toward the source, and an arrow labeled P enters the load"
     style="max-width: 480px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The first factor is the power the incident wave carries by itself.
$$\class{q1}{P_\text{inc}} = \frac{\left\vert V_0^+\right\vert^2}{2Z_0}$$
:::
:::{step} The reflected wave carries $\vert\Gamma\vert^2$ of it back toward the source, and the net power is the difference.
:class: result
$$P = \class{q1}{P_\text{inc}} - \class{q2}{\vert\Gamma\vert^2 P_\text{inc}} = P_\text{inc}\left(1 - \vert\Gamma\vert^2\right)$$
:::
:::{step} In the worked example, $\vert V_0^+\vert = 5\ \text{V}$ and $\Gamma = 0.5$, which gives the power we found at the load.
$$P = \frac{25}{100}\left(1 - 0.25\right) = 0.188\ \text{W}$$
:::
:::{takeaway}
The same power passes every point on a lossless line, and all of it reaches the load.
:::

The first factor is the power the incident wave carries by itself, and the
reflected wave carries $\vert\Gamma\vert^2$ of it back toward the source, as
the two arrows on the line in the figure show. The
net power is the same at every point, which is what conservation of energy
requires on a lossless line: none is lost along the way, so whatever passes the
source end must arrive at the load. This is the derivation behind the rule
Lesson 6 used, that a load absorbs $1 - \vert\Gamma\vert^2$ of the incident
power. In the worked example, $\vert V_0^+\vert = 5\ \text{V}$ and
$\Gamma = 0.5$, so $P = \frac{25}{100}\left(1 - 0.25\right) = 0.188\ \text{W}$,
the same power we found from the load voltage and current.
::::

::::{frame} Example Problem: A Source and a Quarter-Wave Line
:::{present}
<img src="../../viz/img/L07-example.svg"
     alt="A 20 volt generator with a 50 ohm internal impedance drives a 200 ohm load through a quarter wavelength of 100 ohm line, from z = minus ell to z = 0"
     style="max-width: 700px; width: 100%; display: block; margin: 0 auto;">

A source with $V_g = 20$ V and $Z_g = 50\ \Omega$ drives a $200\ \Omega$ load through a $\lambda/4$ section of $100\ \Omega$ line.

- Find $Z_\text{in}$ and $V_0^+$.
- Find $\widetilde{V}$ and $\widetilde{I}$ at the load, and the power it absorbs.
:::

:::{admonition} Example problem — solution
:class: tip
We follow the four steps of the procedure. The line has $Z_0 = 100\ \Omega$, so
the reflection coefficient of the load is

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0} = \frac{200 - 100}{200 + 100} = 0.333$$

The line is a quarter wavelength long, so it inverts the load about $Z_0$:

$$Z_\text{in} = \frac{Z_0^2}{Z_L} = \frac{100^2}{200} = 50\ \Omega$$

The voltage divider gives the voltage at the input of the line:

$$\widetilde{V}(-\ell) = V_g\ \frac{Z_\text{in}}{Z_g + Z_\text{in}} = 20\ \frac{50}{50 + 50} = 10\ \text{V}$$

With $\beta\ell = 90^\circ$, the two exponentials are $e^{+j90^\circ} = j$ and
$e^{-j90^\circ} = -j$, so

$$V_0^+ = \frac{\widetilde{V}(-\ell)}{e^{+j\beta\ell} + \Gamma e^{-j\beta\ell}} = \frac{10}{j + 0.333(-j)} = \frac{10}{j0.667} = -j15 = 15\angle{-90^\circ}\ \text{V}$$

At the load, $z = 0$ and both exponentials equal one:

$$\begin{aligned} \widetilde{V}(0) &= V_0^+ (1 + \Gamma) = 15\angle{-90^\circ} \times 1.333 = 20\angle{-90^\circ}\ \text{V} \\ \widetilde{I}(0) &= \frac{V_0^+}{Z_0} (1 - \Gamma) = \frac{15\angle{-90^\circ}}{100} \times 0.667 = 0.1\angle{-90^\circ}\ \text{A} \end{aligned}$$

Their ratio is $20/0.1 = 200\ \Omega$, which is the load impedance. The load
absorbs

$$P = \frac{1}{2}\text{Re}\left[\widetilde{V}\ \widetilde{I}^*\right] = \frac{1}{2}(20)(0.1) = 1.0\ \text{W}$$

The power result gives the same value from the incident wave:

$$P = \frac{\left\vert V_0^+\right\vert^2}{2Z_0}\left(1 - \vert\Gamma\vert^2\right) = \frac{15^2}{2 \times 100}\left(1 - 0.333^2\right) = 1.125 \times 0.889 = 1.0\ \text{W}$$

The line is lossless, so the same power enters it at the source end, where the
voltage is $10$ V across $Z_\text{in} = 50\ \Omega$ and the current is
$10/50 = 0.2$ A:

$$P = \frac{1}{2}(10)(0.2) = 1.0\ \text{W}$$

The load voltage, $20$ V, is twice the voltage at the input of the line, and
the load current, $0.1$ A, is half the input current. The quarter-wave section
acts as a transformer: it raises the voltage by the same factor by which it
lowers the current. The $-90^\circ$ phase at the load comes from the delay of
$\lambda/4$ of line.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| $Z_\text{in}$ | Total voltage over total current at the source end | $Z_0\frac{Z_L + jZ_0\tan\beta\ell}{Z_0 + jZ_L\tan\beta\ell}$ |
| $V_0^+$ from the source | Voltage divider at $z = -\ell$, then divide out the two waves | $V_g\frac{Z_\text{in}}{Z_g + Z_\text{in}}\cdot\frac{1}{e^{j\beta\ell} + \Gamma e^{-j\beta\ell}}$ |
| Shorted line | Pure reactance, inductive below $\lambda/4$ | $jZ_0\tan\beta\ell$ |
| Open line | Pure reactance, capacitive below $\lambda/4$ | $-jZ_0\cot\beta\ell$ |
| Half-wave line | Transparent | $Z_\text{in} = Z_L$ |
| Quarter-wave line | Inverts the load about $Z_0$ | $Z_\text{in} = \frac{Z_0^2}{Z_L}$ |
| Quarter-wave transformer | Matches a real load | $Z_1 = \sqrt{Z_0 R_L}$; $100\ \Omega$ to $50\ \Omega$: $70.7\ \Omega$ |
| Power delivered | Net power, the same at every point | $\frac{\vert V_0^+\vert^2}{2Z_0}\left(1 - \vert\Gamma\vert^2\right)$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L07_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L07_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 8**: choose a length of line that makes the input resistance $Z_0$, then cancel the reactance that is left.
- **Lesson 9**: the same idea in admittance, with a stub.
:::

The quarter-wave transformer matches a real load, but most loads are complex.
The widget showed that along any mismatched line there are points where the
input resistance equals $Z_0$ exactly, and only a reactance is left over.
Lesson 8 finds those points from the magnitude and phase of $\Gamma$, then
cancels the leftover reactance with a capacitor or inductor in series. Lesson 9
does the same with admittances and a component in parallel, then replaces the
component with one of today's stubs.

Before Lesson 8, read sections 3.21 through 3.23 of Ellingson, *Electromagnetics*,
Vol. 1.
::::
