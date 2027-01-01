---
frame_view: true
---

# L16 - Reflection and Transmission Coefficient Lab II

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Reflection and Transmission Coefficient Lab II</h1>

<div class="title-rule"></div>

Today you identify a device you cannot see from what it reflects and what it passes.

Module 1: Foundations · Lesson 16

<div class="title-hero"><img src="../../viz/img/L16-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 7">
  <li>I can measure the reflection coefficient across a range of frequencies and interpret the measurement using a network analyzer.</li>
</ol>

:::{depth}
Lesson 15 measured loads you could predict. Today the device under test (DUT)
is a filter with its label taped over, and you work out what it is from two
measurements: $S_{11}$, the wave it reflects, and $S_{21}$, the wave it passes.
You find the filter type, its cutoff frequency or frequencies, and where in its
band it looks capacitive or inductive. The DUT has SMA connectors, so you
recalibrate with SMA standards first.
:::
::::

::::{frame} Where We Were
:class: read-only

:::{present}
**Lesson 15**: calibrate, then measure $S_{11} = \Gamma$

- We calibrated at the clip tips with an open, a short, and a $50\ \Omega$ load.
- We predicted $\Gamma$ for six one-port loads and measured each one.
- A good $50\ \Omega$ load read between $-30$ and $-50$ dB.
:::

Last lesson every load was a single impedance on port 1, so the only quantity
that mattered was $S_{11}$. You predicted each load's $\Gamma$ from its
impedance and then measured it. Those predictions and measurements go in the
same report as today's, so finish Measurements 1 through 5 of the packet from
your own data. A filter has two ports, so today the wave that gets through,
$S_{21}$, matters as much as the wave that comes back.
::::

::::{frame} A Measurement on the Chart
:class: read-only

:::{present}
<img src="../../viz/img/L16-lab-loads.svg"
     alt="A Smith chart with two example loads, neither of them from the lab. A navy ray runs from the center along the real axis to a point labeled 150 ohms. A purple ray runs from the center down to a point labeled 25 minus j50 ohms in the lower half"
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::

Each point on the chart is a value of $\Gamma$, and the ray from the center to it
has length $\vert\Gamma\vert$ and angle equal to the phase of $\Gamma$. The
figure draws two loads that are not on your bench. A $150\ \Omega$ resistor has
$z = 3$, a real impedance, so it sits on the real axis at
$\Gamma = 0.5\angle 0^\circ$. A load of $25 - j50\ \Omega$ has $z = 0.5 - j1$,
so it sits where the $r = 0.5$ circle crosses the $x = -1$ arc, at
$\Gamma = 0.620\angle -82.9^\circ$. The marker on the NanoVNA's Smith chart
reports the impedance at one such point. Place your own Lesson 15 measurements
on a blank chart the same way: the $1\ \text{k}\Omega$ resistor, and the
complex load at 50 kHz, 2 MHz, and 5 MHz. The packet asks what each load's
point does as the frequency rises, and today you read the DUT's impedance from
the chart in the same way.
::::

::::{frame} A Two-Port Device
:::{present}
<img src="../../viz/img/L16-two-port.svg"
     alt="The device under test, a box labeled DUT, sits on a line between port 1 on the left and port 2, a 50 ohm receiver, on the right. A navy arrow labeled a points from port 1 toward the DUT, a purple arrow labeled S11 a points from the DUT back to port 1, and a teal arrow labeled S21 a points from the DUT on to port 2"
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Port 1 sends a wave of amplitude $a$ toward the device under test (DUT).
:::
:::{step} The DUT reflects part of that wave back to port 1, and the analyzer reports the ratio as $\class{q1}{S_{11}}$.
$$\class{q1}{S_{11}} = \frac{\text{reflected wave}}{\text{incident wave}}$$
:::
:::{step} The part that gets through arrives at port 2, a $50\ \Omega$ receiver that reflects nothing, and that ratio is $\class{q2}{S_{21}}$.
:class: result
$$\class{q2}{S_{21}} = \frac{\text{transmitted wave}}{\text{incident wave}}$$
:::
:::{takeaway}
$S_{11}$ is the $\Gamma$ you measured in Lesson 15. $S_{21}$ is the transmission coefficient of the whole device, from port 1 to port 2.
:::

The DUT sits between the analyzer's two ports. Port 1 launches the incident
wave, and the analyzer measures two ratios at each frequency: the reflected
wave over the incident wave, $S_{11}$, and the transmitted wave over the
incident wave, $S_{21}$. Port 2 is a matched receiver, so it absorbs the
transmitted wave, and nothing bounces back into the DUT. $S_{21}$ is the
transmission coefficient for the whole device, and Measurement 6 of the lab
packet calls it the transmission coefficient. It is the two-port counterpart
of the $\tau = 1 + \Gamma$ of Lesson 6, which the packet's Background writes
as $T_L$. $T_L$ holds at a single load, so it does not describe a filter. The
NanoVNA's menus and the packet call port 1 channel 0 and port 2 channel 1.
::::

::::{frame} A Filter Reflects What It Rejects
:class: math-under

:::{present}
<img src="../../viz/img/L16-power-balance.svg"
     alt="The fraction of the incident power against frequency for a lossless low-pass filter. The transmitted fraction, the magnitude of S21 squared, in teal, starts at 1 and falls to 0. The reflected fraction, the magnitude of S11 squared, in purple, starts at 0 and rises to 1. At every frequency the two add to 1, marked by a dashed line"
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A wave on a line of impedance $Z_0$ carries a power equal to its amplitude squared over $2Z_0$, the result of Lesson 7.
:::
:::{step} Inductors and capacitors dissipate almost nothing, so the power in equals the power reflected plus the power transmitted.
$$\frac{\vert a\vert^2}{2Z_0} = \frac{\vert S_{11}a\vert^2}{2Z_0} + \frac{\vert S_{21}a\vert^2}{2Z_0}$$
:::
:::{step} We cancel the common factor $\vert a\vert^2/2Z_0$, and the two fractions add to 1 at every frequency.
:class: result
$$\class{q1}{\vert S_{11}\vert^2} + \class{q2}{\vert S_{21}\vert^2} = 1$$
:::
:::{takeaway}
A lossless filter does not absorb the frequencies it rejects; it reflects them. Where $\vert S_{21}\vert$ falls, $\vert S_{11}\vert$ rises toward $0$ dB.
:::

A filter built from inductors and capacitors stores energy but dissipates
almost none, so every bit of power the incident wave carries in must leave as
either the reflected wave or the transmitted wave. Each wave travels on a line
of impedance $Z_0$, so its power is its amplitude squared over $2Z_0$, the
result of Lesson 7. We write the balance, cancel the common factor
$\vert a\vert^2/2Z_0$, and get the result. A filter does not absorb the
frequencies it rejects; it reflects them. Where $\vert S_{21}\vert$ is near
$0$ dB, $\vert S_{11}\vert$ is low, and where $\vert S_{21}\vert$ falls,
$\vert S_{11}\vert$ rises toward $0$ dB.

The figure plots the two fractions for a lossless low-pass filter chosen as an
illustration. It is not your DUT.
::::

::::{frame} Naming the Filter
:class: figure-first

:::{present}
<img src="../../viz/img/L16-filter-types.svg"
     alt="Four small plots of the magnitudes of S21, in teal, and S11, in purple, in dB against frequency. Low-pass: S21 is near 0 dB at low frequencies and falls at high ones. High-pass: S21 is near 0 dB at high frequencies only. Band-pass: S21 is near 0 dB in one band in the middle. Band-stop: S21 is near 0 dB everywhere but one band. In each plot S11 is low where S21 is near 0 dB and near 0 dB where S21 is low"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **passband** is where $\class{q2}{\vert S_{21}\vert}$ sits near $0$ dB, and the **stopband** is where it falls far below.
:::
:::{step} The place of the passband on the frequency axis names the filter, so we sweep wide enough to see both bands.
:::
:::{step} $\class{q1}{\vert S_{11}\vert}$ mirrors $\class{q2}{\vert S_{21}\vert}$: it is low where the filter passes and near $0$ dB where it rejects.
:::

| $\vert S_{21}\vert$ near 0 dB at | Filter |
| :-- | :-- |
| low frequencies only | low-pass |
| high frequencies only | high-pass |
| one band in the middle | band-pass |
| everywhere but one band | band-stop |

The passband is where $\vert S_{21}\vert$ sits near $0$ dB, and the stopband is
where it falls far below. Sweep wide enough to see both, then read the type off
the blue $\vert S_{21}\vert$ trace. The yellow $\vert S_{11}\vert$ trace should
mirror it, low where the filter passes and near $0$ dB where it rejects. A real
filter has a little loss, so $\vert S_{21}\vert$ in the passband reads a
fraction of a dB below zero. The figures on this page draw $\vert S_{21}\vert$
in teal and $\vert S_{11}\vert$ in purple; the NanoVNA draws them in blue and
yellow.
::::

::::{frame} The Cutoff Frequency
:::{present}
<img src="../../viz/img/L16-cutoff.svg"
     alt="The magnitude of S21 in dB against frequency for a low-pass filter, in teal. The trace is flat at 0 dB in the passband and falls in the stopband. A purple dot marks the point where the trace is 3 dB below the passband level, and a dashed line drops from it to the frequency axis at the cutoff frequency f c"
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **cutoff frequency** $\class{q1}{f_c}$ is the edge of the passband, where the transmitted power falls to half its passband value.
$$\class{q2}{\vert S_{21}\vert^2} = \frac{1}{2}$$
:::
:::{step} Power goes as the square of the wave amplitude, so half the power is an amplitude ratio of $1/\sqrt{2}$.
$$\class{q2}{\vert S_{21}\vert} = \frac{1}{\sqrt{2}} = 0.707$$
:::
:::{step} We convert that ratio to decibels, which is why we call the cutoff the $-3$ dB point.
:class: result
$$20\log_{10} 0.707 = \class{q1}{-3.01\ \text{dB}}$$
:::
:::{takeaway}
Move a marker along $\vert S_{21}\vert$ until it reads $3$ dB below the passband level. A band-pass or band-stop filter has two such points.
:::

The cutoff frequency is the edge of the passband, defined as the frequency
where the transmitted power falls to half its passband value. Power goes as the
square of the wave amplitude, so half the power means an amplitude ratio of
$1/\sqrt{2}$. Converting with $20\log_{10}$ gives $-3$ dB, which is why we
call the cutoff the $-3$ dB point. Set a marker on the $\vert S_{21}\vert$
trace and move it until it reads $3$ dB below the passband level. A band-pass
or band-stop filter has two such points. For a lossless filter, the power
balance puts $\vert S_{11}\vert$ at $-3$ dB at the same frequency.
::::

::::{frame} Reactance from the Smith Chart
:class: big-figure

:::{present}
<img src="../../viz/img/L16-reactance.svg"
     alt="A Smith chart. The upper half has a purple tint and the label X greater than 0, inductive. The lower half has a teal tint and the label X less than 0, capacitive"
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The Smith chart marker reads the impedance the DUT presents at port 1, and we record it as $R + jX$ at the marker frequency $f$.
$$Z = R + jX, \qquad \omega = 2\pi f$$
:::
:::{step} In the upper half of the chart $X$ is positive, so the DUT looks like an inductor at that frequency.
$$\class{q1}{X = \omega L \quad\Rightarrow\quad L = \frac{X}{\omega}}$$
:::
:::{step} In the lower half $X$ is negative, so the DUT looks like a capacitor at that frequency.
:class: result
$$\class{q2}{X = -\frac{1}{\omega C} \quad\Rightarrow\quad C = -\frac{1}{\omega X}}$$
:::
:::{takeaway}
The value holds at that one frequency. As the marker moves, the equivalent $L$ or $C$ changes, because a filter is a network of several elements.
:::

The Smith chart marker reads the impedance the DUT presents at port 1, and we
record it as $R + jX$. If your marker shows a resistance and an equivalent
capacitance or inductance instead, that value is already the $C$ or $L$ this
frame computes, and $X = -1/(\omega C)$ or $X = \omega L$ recovers the
reactance. The sign
of the reactance tells you which kind of element the DUT looks like at that
frequency: negative in the lower half of the chart, capacitive; positive in the
upper half, inductive. To get the equivalent element value, we set the measured
$X$ equal to the reactance of a capacitor or an inductor and solve. A capacitor
has $X = -1/(\omega C)$, so $C = -1/(\omega X)$. An inductor has $X = \omega L$,
so $L = X/\omega$. The value describes the DUT at that one frequency only; as
the marker moves, the equivalent value changes, because a filter is a network
of several elements, not one.
::::

::::{frame} Example: Reading a Marker
:class: read-only

:::{present}
| Marker | Element |
| :-- | :-- |
| $Z = 42 - j30\ \Omega$ at 10 MHz | $C = \frac{1}{2\pi(10^7)(30)} = 531$ pF |
| $Z = 55 + j40\ \Omega$ at 10 MHz | $L = \frac{40}{2\pi(10^7)} = 637$ nH |
:::

Suppose the marker reads $42 - j30\ \Omega$ at 10 MHz. The reactance is
negative, so the DUT looks capacitive there, and
$C = -1/(\omega X) = 1/(2\pi \times 10^7 \times 30) = 531$ pF. If at the same
frequency it read $55 + j40\ \Omega$ instead, the DUT would look inductive, with
$L = 40/(2\pi \times 10^7) = 637$ nH. In the lab, record the frequency range
over which the trace stays in each half of the chart, and one equivalent value
in each range.
::::

::::{frame} Equipment and Safety
:class: read-only

Your team works at its station from Lesson 15. Today the station has the
NanoVNA with its two SMA cables and a passive stylus, the SMA open, short, and
load calibration standards, an SMA thru adapter that joins the two cables, and
the DUT, a filter with tape over its label. The grabber-clip cable, the
SMA-to-BNC adapter, the resistors, and the capacitor stay in the kit. The
safety rules of Lesson 15 apply: tighten RF connectors finger tight, pause the
sweep before you change a connection, and leave the bench as you found it.
::::

::::{frame} Recalibrating with SMA Standards
:class: read-only

The DUT has SMA connectors, so the grabber-clip cable comes off and the
calibration from Lesson 15 no longer applies.

1. Pause the sweep. Remove the SMA-to-BNC adapter and the grabber-clip cable.
2. Choose **Stimulus** and set a range that covers your filter's band. Your
   instructor gives the starting range; widen it if you cannot see both the
   passband and the stopband.
3. Choose **Cal**, then **Reset**.
4. Connect an SMA cable to channel 0 in place of the adapter and, at its free end, attach the SMA open,
   short, and load standards in turn, tapping **Open**, **Short**, and **Load**.
5. Optionally, connect the channel 0 and channel 1 cables with the SMA thru
   adapter and tap **Thru**. The packet calls this adapter a coupler; it is not
   the directional coupler inside the VNA that Lesson 15 described.
6. Tap **Done** and confirm that the analyzer highlights **Correction**.
::::

::::{frame} Procedure: The Black Box
:class: read-only

Tape covers the label on the DUT. Leave the tape in place.

1. Connect the DUT between the channel 0 and channel 1 cables and restart the
   sweep.
2. From the $\vert S_{21}\vert$ and $\vert S_{11}\vert$ traces, name the filter
   type and say how you know.
3. Find the $-3$ dB cutoff frequency, or both of them for a band-pass or
   band-stop filter.
4. Move the Smith chart marker across the band. Record where the DUT looks
   capacitive and where it looks inductive, and compute an equivalent $C$ or $L$
   in each range.
5. Make at least one more observation about your measurements.
::::

::::{frame} Lab Packet
:class: read-only doc-links

- <a class="doc-link" href="../../labs/ECE343_Lab_L15_L16_Reflection_blank.pdf" target="_blank" rel="noopener">Reflection and Transmission Coefficient Lab packet (PDF)</a>
- <a class="doc-link" href="../../handouts/SmithChart_blank.pdf" target="_blank" rel="noopener">Blank Smith chart (PDF)</a>

:::{depth}
Today's questions are Measurement 6 of the same packet you started in Lesson 15.
Each team of two or three submits one combined report on Gradescope covering
both lab periods.
:::
::::

::::{frame} What's Next
:::{present}
- **Lesson 17**: Module 2 begins with vectors and coordinate systems, the language of fields.
:::

This lab closes Module 1. Everything so far has lived on a transmission line,
where voltage and current along one coordinate tell the whole story. Module 2
steps off the line into three-dimensional space, where the electric and
magnetic fields are vectors that vary in every direction. Lesson 17 reviews the
vector algebra and the three coordinate systems the rest of the course uses.

Before Lesson 17, read Chapter 4 of Ellingson.
::::
