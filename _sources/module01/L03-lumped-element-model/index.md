---
frame_view: true
---

# L3 - The Lumped-Element Model

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">The Lumped-Element Model</h1>

<div class="title-rule"></div>

Today we model a pair of wires as a circuit in its own right.

Module 1: Foundations · Lesson 3

<div class="title-hero"><img src="../../viz/img/L03-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'">
  <li>I can describe the origin of the transmission line equation, understand the method of developing a solution, and interpret the solution.</li>
</ol>

:::{depth}
Lesson 2 gave us the language of fields and phasors. Today we apply it to the
most common structure in electrical engineering: two conductors that carry a
signal from one place to another. In every circuit course so far, a wire has
been an ideal connection, with the same voltage at both ends at every instant.
That assumption holds only when the wire is short compared to a wavelength.
This lesson shows when it fails and replaces it with a model that does not:
the **lumped-element model**, a chain of tiny circuits that each obey
Kirchhoff's laws. We then shrink each circuit to zero length and derive the
**telegrapher's equations**, which describe the voltage and current at every
point on the line, and the rest of Module 1 solves them.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 2: phasors.** A sinusoid is the real part of a phasor times $e^{j\omega t}$:

$$v(t) = \text{Re}\left[\widetilde{V} e^{j\omega t}\right]$$

**Wavelength** is the distance a wave travels in one period:

$$\lambda = \frac{v_p}{f}$$
:::

Lesson 2 established two tools we need today. A phasor $\widetilde{V}$
carries the amplitude and phase of a sinusoid, and multiplying by
$e^{j\omega t}$ and taking the real part recovers the signal in time. A wave
that moves at phase velocity $v_p$ covers one wavelength $\lambda$ in one
period, so $\lambda = v_p/f$. In free space $v_p = c = 3 \times 10^8$ m/s. In
a cable the wave moves slower, because a dielectric fills the space around the
conductors; in RG-58 coaxial cable it moves at about two-thirds of $c$, or
$2 \times 10^8$ m/s. We use that number throughout this lesson.
::::

::::{frame} From a Wire to the Telegrapher's Equations
:class: figure-first

:::{present}
<img src="../../viz/img/L03-roadmap.svg"
     alt="Three pictures in a row: the voltage along a pair of wires at one instant, the same wires as a chain of identical sections, and one section drawn as a circuit of four elements"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} **Electrical length** tells us when a connection stops behaving as an ideal wire.
:::
:::{step} The **lumped-element model** replaces the line with a chain of small circuits.
:::
:::{step} The **telegrapher's equations** give the voltage and current at every point on the line.
:::

The lesson has three parts, and each one answers a question that the part
before it raises. We first find when a wire stops behaving as an ideal
connection, which depends on its length in wavelengths. We then build the model
that replaces the wire. Last, we write Kirchhoff's laws for that model and
derive the two equations that the rest of Module 1 solves. The three pictures
show the voltage along a pair of wires at one instant, the same wires as a
chain of sections, and the circuit inside one section.
::::

::::{frame} A Transmission Line Is Two Conductors That Guide a Signal
:class: compare

:::{step} **Coaxial cable** puts a center conductor inside a cylindrical shield.
<img src="../../viz/img/L03-line-coax.svg"
     alt="Cross section of a coaxial cable: a center conductor of radius a inside a shield of radius b, with dielectric between them">
:::
:::{step} A **two-wire line** holds two parallel wires a fixed distance apart.
<img src="../../viz/img/L03-line-two-wire.svg"
     alt="Cross section of a two-wire line: two round conductors a distance D apart in a dielectric">
:::
:::{step} **Microstrip** puts a metal strip above a ground plane on a circuit board.
<img src="../../viz/img/L03-line-microstrip.svg"
     alt="Cross section of a microstrip line: a strip of width W on a substrate of thickness h above a ground plane">
:::
:::{takeaway}
Each line has one conductor that carries the current out, one that returns it, and a dielectric between them, so one model describes all three.
:::

A **transmission line** is a structure intended to transport electromagnetic
signals or power. The three cross sections above are the ones you will see most
often. **Coaxial cable** puts one conductor of radius $a$ inside a cylindrical
shield of radius $b$, with a dielectric between them; it connects nearly every
piece of RF test equipment you will use, including the network analyzer in the
Lesson 15 lab. A **two-wire line** holds two parallel wires a distance $D$
apart; older television antenna lead and twisted-pair Ethernet cable are both
two-wire lines. **Microstrip** places a metal strip of width $W$ on a
dielectric substrate of thickness $h$ above a ground plane, and it is how
signals move across a printed circuit board.

Each one has two conductors. The current flows out along one and returns along
the other, and the voltage between them is the signal. The geometry differs,
but the same model describes all three, which is why we can develop it once and
apply it everywhere.
::::

::::{frame} Length Is Measured in Wavelengths, Not Meters
:class: compare

:::{step} On a line $\lambda/20$ long the delay is $18^\circ$, and the load voltage is within 5% of the source voltage.
<img src="../../viz/img/L03-length-short.svg"
     alt="Voltage along a line one-twentieth of a wavelength long at one instant: nearly constant from the source to the load">
:::
:::{step} On a line $1.5\lambda$ long the delay is $540^\circ$, and the two ends are $180^\circ$ out of phase.
<img src="../../viz/img/L03-length-long.svg"
     alt="Voltage along a line 1.5 wavelengths long at one instant: a cosine with one and a half cycles between the source and the load">
:::
:::{step} The **electrical length** $\ell/\lambda$ sets the phase delay, which is $360^\circ$ for every wavelength.
:class: result
$$\Delta\phi = 2\pi \frac{\ell}{\lambda}$$
:::
:::{takeaway}
As a rule of thumb, a connection is an ideal wire only when the delay is under $36^\circ$, which means $\ell < \lambda/10$.
:::

A signal launched at the source takes time to reach the load. In that time the
source keeps changing, so at any one instant the voltage at the two ends of the
line differs. What matters is not the length in meters but the **electrical
length**, the length measured in wavelengths. A line of length $\ell$ delays
the signal by a phase of $\Delta\phi = 2\pi\ell/\lambda$, or $360^\circ$ for
every wavelength.

The two figures show the voltage along two lines at the same instant. On a line
$\lambda/20$ long, the phase delay is $18^\circ$. At the instant shown, with the
source at its peak, the voltage at the load is within 5% of the voltage at the
source, because $\cos 18^\circ = 0.95$. On a line $1.5\lambda$ long, the
voltage completes one and a half cycles between the two ends. The phase delay
is $540^\circ$, which is one full cycle plus $180^\circ$, so the source and
load are $180^\circ$ out of phase.

Kirchhoff's voltage law assumes that a wire has the same voltage everywhere
along it at a given instant. The two figures show when that assumption is
safe. As a **rule of thumb**, a connection shorter than
$\lambda/10$ behaves as an ideal wire, because the phase changes by less than
$36^\circ$ from one end to the other. Some designers use the stricter
$\lambda/20$; the cutoff is a judgment, not a law. Beyond it, the voltage
varies along the line at each instant, and the line becomes a circuit element
with its own behavior.

The same cable can be either. Whether a connection is "just a wire" depends on
the frequency of the signal it carries, not on the connection itself.
::::

::::{frame} A Power Line and a Cable Obey the Same Rule
:class: viz-frame

:::{present}
<iframe src="../../viz/electrical-length.html"
        width="100%" height="471"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="Voltage along a 60 Hz power line and a 1 GHz coaxial cable at one instant, with the phase at each end"
        data-autosize>
</iframe>
:::

The widget shows the voltage along a matched line at one instant, and the dials
show the phase of the voltage at the source and at the load. Start with the
**60 Hz power line**. At 60 Hz the wavelength on an overhead line is
$\lambda = c/f = 5000$ km, so a 100 km line is $0.02\lambda$ long, and the load
lags the source by only $7.2^\circ$. The whole line rises and falls together,
which is why a power engineer can treat it as a pair of wires. Drag the length
out to 1000 km, the length of the longest lines in service: the line reaches
$\lambda/5$ and $72^\circ$, and at that scale power engineers do use the
transmission line model. Now switch to the **1 GHz coaxial cable**. The
wavelength in the cable is 20 cm, so 1.1 m of cable holds five and a half
wavelengths, the load lags the source by $1980^\circ$, and at this instant the
two ends are $180^\circ$ out of phase. The two systems obey the same physics;
only the frequency, and so the wavelength, changed. Use the sliders to find the
frequency at which a 1 m cable crosses $\lambda/10$.
::::

::::{frame} Worked Example: One Cable at Four Frequencies
:::{present}
| Frequency | $\lambda$ in the cable | $\ell/\lambda$ | Model |
| :-- | :-- | :-- | :-- |
| 1 kHz | 200 km | $1 \times 10^{-5}$ | ideal wire |
| 10 MHz | 20 m | 0.1 | borderline |
| 100 MHz | 2 m | 1 | transmission line |
| 2.4 GHz | 8.3 cm | 24 | transmission line |
:::
:::{takeaway}
The cable delays every signal by 10 ns. At 100 MHz that delay is one full period.
:::

:::{admonition} Worked example — one cable, four frequencies
:class: tip
A 2 m length of RG-58 coaxial cable carries a signal at $v_p = 2 \times 10^8$
m/s. The wavelength in the cable at each frequency is $\lambda = v_p/f$:

$$\lambda_{1\ \text{kHz}} = \frac{2 \times 10^8}{10^3} = 200\ \text{km}, \qquad \lambda_{100\ \text{MHz}} = \frac{2 \times 10^8}{10^8} = 2\ \text{m}$$

At 1 kHz the cable is a hundred-thousandth of a wavelength, and circuit theory
describes it exactly. At 10 MHz it reaches $\lambda/10$, the edge of the rule
of thumb. At 100 MHz it is one full wavelength long, and the voltage at the far
end lags the source by a full cycle. At 2.4 GHz, the Wi-Fi band, the cable
holds 24 wavelengths, and the signal at the load is 24 periods behind the
source. The delay in time is the same at every frequency:

$$\tau = \frac{\ell}{v_p} = \frac{2}{2 \times 10^8} = 10\ \text{ns}$$

What changes is how many periods fit inside that 10 ns.
:::
::::

::::{frame} Example Problem: A Trace on a Circuit Board
:::{present}
A microstrip trace $15$ cm long carries a signal at $v_p = 1.5 \times 10^8$ m/s.

- At $1$ GHz, find $\lambda$, $\ell/\lambda$, and the phase delay.
- Find the delay in time.
- Find the highest frequency at which the trace is an ideal wire.
:::

:::{admonition} Example problem — solution
:class: tip
The wavelength on the trace at $1$ GHz is

$$\lambda = \frac{v_p}{f} = \frac{1.5 \times 10^8}{1 \times 10^9} = 0.15\ \text{m}$$

which is the length of the trace. The electrical length and the phase delay are

$$\begin{aligned} \frac{\ell}{\lambda} &= \frac{0.15}{0.15} = 1 \\ \Delta\phi &= 2\pi \frac{\ell}{\lambda} = 2\pi\ \text{rad} = 360^\circ \end{aligned}$$

so the trace is a transmission line at $1$ GHz. The delay in time does not
depend on frequency:

$$\tau = \frac{\ell}{v_p} = \frac{0.15}{1.5 \times 10^8} = 1\ \text{ns}$$

The rule of thumb treats the trace as an ideal wire when $\ell < \lambda/10$,
so the wavelength must exceed $10\ell = 1.5$ m. The frequency with that
wavelength is

$$f = \frac{v_p}{\lambda} = \frac{1.5 \times 10^8}{1.5} = 100\ \text{MHz}$$

Below $100$ MHz we may treat the trace as a wire. Above it, we need the model
that the rest of this lesson builds.
:::
::::

::::{frame} Every Problem Has a Source, a Line, and a Load
:::{present}
<img src="../../viz/img/L03-two-port.svg"
     alt="A source with internal impedance connected through a transmission line of characteristic impedance Z0 to a load impedance ZL; the z axis runs from z equals minus ell at the source to z equals zero at the load"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We place the load at $z = 0$.
:::
:::{step} The source is at $z = -\ell$, so positive $z$ points from the source toward the load.
:::
:::{step} The line between them is a **two-port**, and its characteristic impedance $Z_0$ describes it.
:::

Every problem in this chapter has the same three parts: a source with voltage
$V_s$ and internal impedance $Z_s$, a line of length $\ell$, and a load
impedance $Z_L$. The line is a **two-port**: it has an input pair of terminals
and an output pair, and what happens between them is what we want to model. We
place the load at $z = 0$ and the source at $z = -\ell$, so the positive $z$
direction points from the source toward the load. This convention matches the
textbook and every lesson that follows. The quantity $Z_0$ on the line is its
**characteristic impedance**, which Lesson 5 derives from the model we build
today.
::::

::::{frame} Kirchhoff's Laws Still Hold on a Short Section
:class: figure-first

:::{present}
<img src="../../viz/img/L03-chain.svg"
     alt="A transmission line many wavelengths long, cut into identical sections of length delta z, each much shorter than a wavelength and each containing R prime, L prime, G prime, and C prime"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We cut the line into sections, each much shorter than a wavelength.
$$\class{q1}{\Delta z \ll \lambda}$$
:::
:::{step} The voltage and current are nearly constant across one section, so Kirchhoff's laws hold on it.
:::
:::{step} We write Kirchhoff's laws for one section, then shrink it.
$$\Delta z \to 0$$
:::

Circuit theory fails on the whole line, but it still works on a short enough
piece of it. That observation is the entire method. We divide the line into
sections of length $\Delta z$, each one much shorter than a wavelength, so that
the voltage and current are effectively constant across each section. Within a
section, Kirchhoff's laws hold. The line is then a long chain of identical
small circuits, and each one hands its output to the next as its input. We
write Kirchhoff's laws for one section, then let the section shrink to zero
length, and the result describes every point on the line.

The question is what goes inside each section. A short piece of any two-conductor
line stores energy in the magnetic field around its current, stores energy in
the electric field between its conductors, and loses a little power in its
metal and its dielectric. Four circuit elements capture those four effects.
::::

::::{frame} Four Elements Model One Short Section
:::{present}
<img src="../../viz/img/L03-lumped-cell.svg"
     alt="One section of length delta z: series resistance R prime delta z and inductance L prime delta z along the top conductor, shunt conductance G prime delta z and capacitance C prime delta z between the conductors"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} $R'$, in $\Omega$/m, is the resistance of the metal conductors.
:::
:::{step} $L'$, in H/m, comes from the magnetic field around the current.
:::
:::{step} $G'$, in S/m, is the leakage current through the dielectric.
:::
:::{step} $C'$, in F/m, comes from the electric field between the conductors.
:::
:::{takeaway}
A prime means per meter: a section of length $\Delta z$ has inductance $L'\Delta z$.
:::

The figure shows one section. Two elements sit **in series** along the
conductor, because they act on the current flowing down the line:
$R'\Delta z$ and $L'\Delta z$. Two elements sit **in shunt** between the
conductors, because they act on the voltage across the line: $G'\Delta z$ and
$C'\Delta z$. The primes mark **per-unit-length** quantities: $L'$ is
inductance per meter, so a section of length $\Delta z$ has inductance
$L'\Delta z$. Doubling the length of the section doubles every element in it,
which lets us take $\Delta z$ as small as we like.

Each element comes from a physical effect in the line.

- $L'$ comes from the **magnetic field** that the current sets up around the
  conductors. That field stores energy, and an inductor is the circuit element
  that stores energy in a magnetic field.
- $C'$ comes from the **electric field** between the conductors. The two
  conductors carry equal and opposite charge along their length, which is
  exactly the arrangement of a capacitor.
- $R'$ comes from the finite conductivity of the **metal**. The current
  flowing down the conductors dissipates power, and at high frequency the
  current crowds toward the surface of the conductor, which raises $R'$ as
  frequency increases.
- $G'$ comes from the imperfect **dielectric**. A real insulator conducts a
  small current from one conductor to the other, and that leakage dissipates
  power.

$G'$ is not $1/R'$. The two describe different materials, in different
places, and they are independent.
::::

::::{frame} RG-58 Has 259 nH and 96.8 pF per Meter
:::{present}
| Parameter | Value |
| :-- | :-- |
| $L'$ | $259\ \text{nH/m}$ |
| $C'$ | $96.8\ \text{pF/m}$ |
| $R'$, $G'$ | small at low frequency |
:::
:::{takeaway}
At 100 MHz, 2 m of this cable has reactances of $325\ \Omega$ and $8.2\ \Omega$, comparable to the $50\ \Omega$ circuit around it.
:::

The numbers above are the inductance and capacitance per meter of RG-58, a
common $50\ \Omega$ coaxial cable with a polyethylene dielectric. Lesson 6
computes both from the cable's dimensions, with formulas that Lessons 25 and 30
derive. A 2 m length holds a total of
$L'\ell = 259 \times 2 = 518\ \text{nH}$ and $C'\ell = 96.8 \times 2 = 194\ \text{pF}$.
At 1 kHz those values are negligible: the inductor's reactance is
$3.3\ \text{m}\Omega$, and the capacitor's is $820\ \text{k}\Omega$. At
100 MHz they are not: the inductor's reactance is $325\ \Omega$ and the
capacitor's is $8.2\ \Omega$, both comparable to the $50\ \Omega$ circuit
around them. The lumped model does not lump them into one inductor and
one capacitor, though; it spreads them evenly along the length, and that
distribution produces a traveling wave instead of a resonant circuit.
::::

::::{frame} Kirchhoff's Voltage Law Around One Section
:::{present}
<img src="../../viz/img/L03-cell-kvl.svg"
     alt="The lumped-element section with the series elements R prime delta z and L prime delta z highlighted and a clockwise arrow marking the loop from the input terminals to the output terminals"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The current $i(z,t)$ flows through both series elements, and each one lowers the voltage.
:::
:::{step} The voltage across the resistance is the resistance times the current.
$$\class{q1}{R'\Delta z\ i(z,t)}$$
:::
:::{step} The voltage across the inductance is the inductance times the rate of change of the current.
$$\class{q2}{L'\Delta z \frac{\partial i(z,t)}{\partial t}}$$
:::
:::{step} We sum the voltages around the loop, from the input terminals to the output terminals.
:class: result
$$\begin{aligned} v(z,t) &- \class{q1}{R'\Delta z\ i(z,t)} - \class{q2}{L'\Delta z \frac{\partial i(z,t)}{\partial t}} \\ &- v(z+\Delta z,t) = 0 \end{aligned}$$
:::

Now we apply Kirchhoff's voltage law to the section in the figure, keeping all
four elements so the result holds for a lossy line. Starting at the input, the
voltage $v(z,t)$ drops across the series resistance by $R'\Delta z\ i(z,t)$
and across the series inductance by $L'\Delta z\ \partial i/\partial t$. What
remains appears across the output terminals as $v(z+\Delta z,t)$. The partial
derivative appears because the current now depends on both position and time,
and the inductor responds only to its change in time.
::::

::::{frame} The Limit Δz → 0 Gives the First Equation
:class: chain

:::{step} We move both voltages to the left side, which is now the change in voltage across the section.
$$\begin{aligned} v(z+\Delta z,t) - v(z,t) = &-R'\Delta z\ i(z,t) \\ &- L'\Delta z \frac{\partial i(z,t)}{\partial t} \end{aligned}$$
:::
:::{step} Every term on the right is proportional to $\Delta z$, so we divide both sides by $\Delta z$.
$$\frac{v(z+\Delta z,t) - v(z,t)}{\Delta z} = -R'\ i(z,t) - L' \frac{\partial i(z,t)}{\partial t}$$
:::
:::{step} We let $\Delta z \to 0$, and the left side becomes a derivative.
$$\lim_{\Delta z \to 0} \frac{v(z+\Delta z,t) - v(z,t)}{\Delta z} = \frac{\partial v(z,t)}{\partial z}$$
:::
:::{step} We move the minus sign to the left: the voltage falls along the line at a rate that the current sets.
:class: result
$$-\frac{\partial v(z,t)}{\partial z} = R'\ i(z,t) + L' \frac{\partial i(z,t)}{\partial t}$$
:::

The equation for one section still depends on the arbitrary length
$\Delta z$. To remove it, we move the two voltages to the left side, so the
left side is the change in voltage across the section. Every element in the
section is proportional to $\Delta z$, so dividing both sides by $\Delta z$
leaves the per-unit-length parameters alone on the right. The left side is now
a difference quotient: the change in voltage divided by the distance over which
it changes.

Now we let the section shrink, $\Delta z \to 0$. The right side does not
depend on $\Delta z$, so it is unchanged. The left side becomes, by the
definition of the derivative, the partial derivative of $v$ with respect to
$z$. Moving the minus sign to the left gives the first equation. It says the
voltage falls along the line at a rate set by the current through the series
resistance and the rate of change of that current through the series
inductance.
::::

::::{frame} Kirchhoff's Current Law at the Shunt Node
:::{present}
<img src="../../viz/img/L03-cell-kcl.svg"
     alt="The lumped-element section with the shunt elements G prime delta z and C prime delta z highlighted and a circle around the node on the top conductor where they connect"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Both shunt elements see the voltage at the output terminals, $v(z+\Delta z,t)$, and each one draws current from the node.
:::
:::{step} The current through the conductance is the conductance times the voltage.
$$\class{q1}{G'\Delta z\ v(z+\Delta z,t)}$$
:::
:::{step} The current into the capacitance is the capacitance times the rate of change of the voltage.
$$\class{q2}{C'\Delta z \frac{\partial v(z+\Delta z,t)}{\partial t}}$$
:::
:::{step} We sum the currents at the node where the shunt elements connect.
:class: result
$$\begin{aligned} i(z,t) &- \class{q1}{G'\Delta z\ v(z+\Delta z,t)} - \class{q2}{C'\Delta z \frac{\partial v(z+\Delta z,t)}{\partial t}} \\ &- i(z+\Delta z,t) = 0 \end{aligned}$$
:::

Kirchhoff's current law applies at the node on the top conductor where the
shunt elements connect. The current $i(z,t)$ enters the node. Part of it leaks
through the conductance, $G'\Delta z\ v(z+\Delta z,t)$, part of it charges the
capacitance, $C'\Delta z\ \partial v/\partial t$, and the rest continues down
the line as $i(z+\Delta z,t)$. The shunt elements see the voltage at the
output terminals, $v(z+\Delta z,t)$, because the figure places them after the
series elements.
::::

::::{frame} The Same Limit Gives the Second Equation
:class: chain

:::{step} We move both currents to the left side and divide both sides by $\Delta z$.
$$\begin{aligned} \frac{i(z+\Delta z,t) - i(z,t)}{\Delta z} = &-G'\ v(z+\Delta z,t) \\ &- C' \frac{\partial v(z+\Delta z,t)}{\partial t} \end{aligned}$$
:::
:::{step} We let $\Delta z \to 0$, and the left side becomes a derivative.
$$\lim_{\Delta z \to 0} \frac{i(z+\Delta z,t) - i(z,t)}{\Delta z} = \frac{\partial i(z,t)}{\partial z}$$
:::
:::{step} On the right, the two ends of the section merge as it shrinks.
$$v(z+\Delta z,t) \to v(z,t)$$
:::
:::{step} We move the minus sign to the left: the current falls along the line at a rate that the voltage sets.
:class: result
$$-\frac{\partial i(z,t)}{\partial z} = G'\ v(z,t) + C' \frac{\partial v(z,t)}{\partial t}$$
:::

The current law follows the same three steps. We move the two currents to the
left side, divide by $\Delta z$, and let $\Delta z \to 0$. The left side
becomes the partial derivative of $i$ with respect to $z$. The right side has
one more thing to resolve: the shunt elements see the voltage at
$z + \Delta z$, not at $z$. As the section shrinks, the two points merge, and
$v(z+\Delta z,t)$ becomes $v(z,t)$. So the choice of placing the shunt
elements after the series elements, rather than before them, does not change
the result in the limit. The second equation says the current falls along the
line at a rate set by the leakage through the dielectric and the charging of
the capacitance between the conductors.
::::

::::{frame} The Telegrapher's Equations Couple Voltage and Current
:::{present}
<img src="../../viz/img/L03-cell-pairs.svg"
     alt="The lumped-element section with the series elements R prime delta z and L prime delta z in one color and the shunt elements G prime delta z and C prime delta z in another"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The current through the series elements sets how the voltage changes along the line.
$$-\frac{\partial v(z,t)}{\partial z} = \class{q1}{R'\ i(z,t) + L' \frac{\partial i(z,t)}{\partial t}}$$
:::
:::{step} The voltage across the shunt elements sets how the current changes along the line.
$$-\frac{\partial i(z,t)}{\partial z} = \class{q2}{G'\ v(z,t) + C' \frac{\partial v(z,t)}{\partial t}}$$
:::
:::{takeaway}
Each equation contains both $v$ and $i$, so we cannot solve either one alone. Lesson 4 uncouples them.
:::

Together, the two results are the **telegrapher's equations**, worked out by
Oliver Heaviside in the late nineteenth century to explain why signals smeared out on long
telegraph cables. They hold everywhere on any two-conductor line, lossy or
not, and they replace Kirchhoff's laws for the line as a whole. The figure
marks where each right side comes from: the series elements produce the terms
of the first equation, and the shunt elements produce the terms of the second.
They are
**coupled**: the change in voltage along the line depends on the current, and
the change in current depends on the voltage, so we cannot solve either one by
itself. Lesson 4 uncouples them.
::::

::::{frame} A Lossless Line Keeps Only L′ and C′
:::{present}
<img src="../../viz/img/L03-cell-lossless.svg"
     alt="The section of a lossless line: series inductance L prime delta z and shunt capacitance C prime delta z, with no resistance and no conductance"
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We set $R' = 0$ and $G' = 0$ for perfect conductors and a perfect dielectric.
$$\begin{aligned} -\frac{\partial v(z,t)}{\partial z} &= L' \frac{\partial i(z,t)}{\partial t} \\ -\frac{\partial i(z,t)}{\partial z} &= C' \frac{\partial v(z,t)}{\partial t} \end{aligned}$$
:::
:::{takeaway}
With no loss, a current that changes in time changes the voltage along the line, and a voltage that changes in time changes the current along it.
:::

A **lossless line** has perfect conductors and a perfect dielectric, so
$R' = 0$ and $G' = 0$. Real cables are not lossless, but over the few meters of
cable in a lab, the loss is small enough to neglect, and the lossless model
keeps the algebra clean while preserving everything that makes a transmission
line different from a wire: the wave, the reflections, and the impedance
transformation. With the loss terms gone, the voltage changes along the line
only because the current changes in time, and the current changes along the
line only because the voltage changes in time. That exchange between the
inductance and the capacitance is the wave. We keep all four elements in the
general results and drop $R'$ and $G'$ when a problem says the line is
lossless.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Transmission line | Two conductors that guide a signal and its return | coax, two-wire, microstrip |
| Electrical length | Length as a fraction of a wavelength, $\ell/\lambda$ | $360^\circ$ of phase per $\lambda$ |
| Rule of thumb | When a connection behaves as an ideal wire | $\ell < \lambda/10$ |
| Lumped-element model | A chain of short sections, each obeying Kirchhoff's laws | $\Delta z \ll \lambda$ |
| $R'$, $G'$ | Loss in the conductors and in the dielectric | zero on a lossless line |
| $L'$, $C'$ | Magnetic and electric energy storage per meter | RG-58: $259\ \text{nH/m}$, $96.8\ \text{pF/m}$ |
| Velocity in RG-58 | About two-thirds of $c$ | $2 \times 10^8$ m/s |
| Telegrapher's equations | Kirchhoff's laws on one section, divided by $\Delta z$, as $\Delta z \to 0$ | $-\frac{\partial v}{\partial z} = R'i + L'\frac{\partial i}{\partial t}$, $-\frac{\partial i}{\partial z} = G'v + C'\frac{\partial v}{\partial t}$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L03_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L03_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 4**: phasors uncouple the telegrapher's equations into a wave equation, and we solve it.
- **Lesson 5**: the solution is a wave, with a characteristic impedance $Z_0$ set by $R'$, $L'$, $G'$, and $C'$.
:::

Today we built the model, wrote Kirchhoff's laws for one section of it, and
took the limit to reach the telegrapher's equations. Lesson 4 uses the phasors
of Lesson 2 to replace each time derivative with $j\omega$, which turns the
pair into ordinary differential equations in $z$. Differentiating one and
substituting the other uncouples them into a wave equation for the voltage
alone. Its solution is a pair of waves, one
traveling toward the load and one traveling back toward the source. Lesson 5
reads the physics out of that solution: how fast the wave moves, how quickly it
decays, and the characteristic impedance $Z_0$ that relates its voltage to its
current.

Before Lesson 4, read sections 3.5 and 3.6 of Ellingson, *Electromagnetics*,
Vol. 1, and review partial derivatives and the phasor form of $\partial/\partial t$
from Lesson 2.
::::
