---
frame_view: true
---

# L15 - Reflection and Transmission Coefficient Lab I

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Reflection and Transmission Coefficient Lab I</h1>

<div class="title-rule"></div>

Today you calibrate a network analyzer and measure loads whose reflection coefficients you can predict.

Module 1: Foundations · Lesson 15

<div class="title-hero"><img src="../../viz/img/L15-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 7">
  <li>I can measure the reflection coefficient across a range of frequencies and interpret the measurement using a network analyzer.</li>
</ol>

:::{depth}
Lessons 6 through 14 computed reflection coefficients on paper. This lab
measures them. A **vector network analyzer** (VNA) sends a wave down a cable,
measures the wave that comes back, and reports their ratio, $\Gamma$, in
magnitude and phase across a band of frequencies. Today you calibrate the
instrument, which removes the effect of the cable and connectors, and then
measure six loads: an open, a short, a capacitor, a matched $50\ \Omega$
resistor, and two mismatches, a $1\ \text{k}\Omega$ resistor and a complex
load. You predict each one first, so every measurement is a check on the theory
or on your setup. You work in a team of two or three at one station. Lesson 16 uses
the same instrument to identify a device you cannot see.
:::
::::

::::{frame} Where We Were
:class: read-only

:::{present}
**Lesson 6**: the reflection coefficient and the special loads

$$\Gamma = \frac{Z_L - Z_0}{Z_L + Z_0}$$

| Load | $\Gamma$ |
| :-- | :-- |
| Matched | $0$ |
| Short | $-1$, or $1\angle 180^\circ$ |
| Open | $+1$, or $1\angle 0^\circ$ |
:::

Lesson 6 derived the reflection coefficient from the boundary condition at the
load, and Lessons 10 through 13 put it on the Smith chart, where the matched
load is the center, the short is the left edge, and the open is the right
edge. Every measurement today lands on one of those points or on a curve you
can predict from them.
::::

::::{frame} What a VNA Measures
:class: figure-first

:::{present}
<img src="../../viz/img/L15-vna.svg"
     alt="Block diagram of a vector network analyzer. Inside the instrument a source feeds a coupler, which feeds port 1. A cable runs from port 1 to a load. One arrow marks the wave sent toward the load and a second marks the wave that returns. Two receivers under the coupler measure the sent wave and the returned wave. Port 2 is drawn faded."
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The source sends a wave of amplitude $\class{q1}{V_0^+}$ out of port 1 to the load, one frequency at a time.
:::
:::{step} The load reflects a wave $\class{q2}{V_0^-}$, and a **coupler** separates the two waves so that a receiver measures each.
:::
:::{step} The VNA divides the two, which gives the reflection coefficient of Lesson 6.
:class: result
$$S_{11} = \frac{\class{q2}{V_0^-}}{\class{q1}{V_0^+}} = \Gamma$$
:::

Lesson 6 wrote the voltage on a line as a wave $V_0^+$ traveling toward the
load and a wave $V_0^-$ traveling back, and defined the reflection coefficient
as their ratio. A VNA measures that ratio directly. Its source sends a sinusoid
out of port 1, and it steps the frequency of that sinusoid across the band you
set. Between the source and the port sits a **coupler**, a device that
separates the waves on a line by their direction of travel. It passes a sample
of the wave going out to one receiver and a sample of the wave coming back to
a second receiver. Each receiver measures a magnitude and a phase, so the ratio
of the two is a complex number at each frequency.

A VNA describes a device by its **scattering parameters**, or S-parameters,
which are ratios of waves rather than of voltages and currents. The subscripts
name the receiving port and then the sending port. $S_{11}$ is the wave
reflected back into port 1 over the wave sent out of port 1, so with a single
load connected to port 1, $S_{11} = \Gamma$. $S_{21}$ is the wave arriving at
port 2 over the wave sent from port 1, which is a transmission coefficient.
Today's loads have one port, so we do not use port 2; Lesson 16 uses $S_{21}$ as
well. The NanoVNA displays four traces at once: $\vert S_{11}\vert$ in dB in
yellow, $\vert S_{21}\vert$ in dB in blue, the phase of $S_{11}$ in magenta,
and $S_{11}$ on a Smith chart in green.
::::

::::{frame} Reflection in Decibels
:::{present}
<img src="../../viz/img/L15-db.svg"
     alt="The analyzer's magnitude grid from 50 kHz to 5 MHz, with 0 dB on the top line and 10 dB a division below it. A heavy line along the top marks a reflection coefficient of magnitude 1. A shaded band from minus 30 to minus 50 dB marks where a good 50 ohm load reads."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The receivers measure wave amplitudes, which are voltages, so the VNA converts the magnitude with $20\log_{10}$.
$$\vert\Gamma\vert_\text{dB} = 20\log_{10}\vert\Gamma\vert$$
:::
:::{step} A load that reflects everything reads 0 dB, the top line of the screen.
$$\class{q1}{\vert\Gamma\vert = 1} \ \longrightarrow\ 0\ \text{dB}$$
:::
:::{step} A perfect match would read $-\infty$ dB, and a good $50\ \Omega$ resistor reads far down the screen.
$$\vert\Gamma\vert = 0 \ \longrightarrow\ -\infty\ \text{dB}, \qquad \text{measured: } \class{q2}{{-30}\text{ to }{-50}\ \text{dB}}$$
:::
:::{takeaway}
Each 20 dB down the screen is a reflected wave 10 times smaller. How well you calibrated sets the lowest value the VNA can read.
:::

The analyzer measures wave amplitudes, which are voltages, so it converts the
magnitude of $\Gamma$ to decibels with $20\log_{10}$, not $10\log_{10}$. The
figure shows the grid the NanoVNA draws for this trace: 0 dB is the top line,
and each division below it is 10 dB. A load that reflects everything reads
$0$ dB. Each factor of 10 in $\vert\Gamma\vert$ is 20 dB, so
$\vert\Gamma\vert = 0.1$ reads $-20$ dB and $\vert\Gamma\vert = 0.01$ reads
$-40$ dB. A perfect match reads $-\infty$ dB, which no real measurement
reaches: a good $50\ \Omega$ resistor reads somewhere between $-30$ and $-50$
dB, and the floor is set by how well you calibrated.

| $\vert\Gamma\vert$ | $\vert\Gamma\vert_\text{dB}$ |
| :-- | :-- |
| $1$ (open, short) | $0$ dB |
| $0.905$ ($1\ \text{k}\Omega$) | $-0.87$ dB |
| $0$ (matched) | $-\infty$ dB |

The $1\ \text{k}\Omega$ value comes from
$\Gamma = \frac{1000 - 50}{1000 + 50} = 0.905$.
::::

::::{frame} Why Calibrate
:class: figure-first

:::{present}
<img src="../../viz/img/L15-cal-plane.svg"
     alt="Port 1 of the VNA, then a cable, an adapter, and a pair of clip leads, all marked as the hardware between the port and the load. A dashed line at the tips of the clips marks the calibration plane, z equals 0, and the load sits just past it."
     style="max-width: 1000px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The cable, the adapter, and the clip leads add delay and reflections, so the port sees the load through them.
:::
:::{step} At the clip tips we connect three loads whose $\Gamma$ we know: an open, a short, and $50\ \Omega$.
:::
:::{step} The VNA solves for the hardware's error at each frequency and removes it, which puts $z = 0$ at the clip tips.
:::
:::{takeaway}
The correction holds only for the hardware and the frequencies you calibrated with, so you must recalibrate after you change a cable or the frequency range.
:::

Between the analyzer's port and the load sit a cable, an SMA-to-BNC adapter,
and a pair of clip leads. Lesson 7 showed that a length of line transforms the
impedance at its end, so without correction the VNA would report the load as
seen through all of that hardware, not the load itself. Calibration fixes this.
You connect three loads whose reflection coefficients are known exactly, the
open, the short, and the $50\ \Omega$ load, at the exact point where the device
will go. From the three measurements the VNA solves for the error the hardware
introduces at each frequency, and it removes that error from every later
measurement. The point where you connected the three loads is the
**calibration plane**: after calibration the VNA reports every impedance as
seen at the tips of the clips, which is $z = 0$ in the notation of Lesson 6.
The correction holds only for the hardware and the frequencies you calibrated
with.
::::

::::{frame} Predicting a Capacitor
:class: big-figure

:::{present}
<img src="../../viz/img/L15-capacitor.svg"
     alt="Smith chart with the open at the right edge and the short at the left edge. An arrow from the center to a point on the rim in the lower right is the reflection coefficient of a capacitor, at an angle of minus 2 phi below the real axis. An arrow outside the rim shows the point moving clockwise toward the short as the frequency rises."
     style="max-width: 450px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A capacitor's impedance is a pure reactance, and it falls as the frequency rises.
$$Z_L = -jX, \qquad X = \frac{1}{\omega C}$$
:::
:::{step} We substitute it into $\Gamma$ of Lesson 6 and multiply the numerator and the denominator by $j$.
$$\Gamma = \frac{-jX - Z_0}{-jX + Z_0} = \frac{X - jZ_0}{X + jZ_0}$$
:::
:::{step} The numerator is the conjugate of the denominator, so the magnitude is 1 and the angle is minus twice the denominator's.
:class: result
$$\Gamma = e^{\class{q1}{-j2\phi}}, \qquad \phi = \tan^{-1}\frac{Z_0}{X}$$
:::
:::{takeaway}
$\vert\Gamma\vert = 1$ at every frequency, so the trace stays on the rim. As the frequency rises, it moves clockwise from the open toward the short.
:::

A capacitor stores energy and dissipates none, so Lesson 6 predicts
$\vert\Gamma\vert = 1$. To get the phase, we multiply the numerator and
denominator by $j$. The numerator becomes the complex conjugate of the
denominator, so the ratio has magnitude one and a phase of minus twice the
denominator's angle. At low frequency $X$ is large, $\phi$ is small, and the
capacitor looks like an open. As the frequency rises, $X$ falls and the phase
grows more negative, so on the Smith chart the measurement traces the outer
circle clockwise from the open toward the short. The rim of the chart is
$r = 0$, a pure reactance (Lesson 10), and the lower half holds the capacitive
loads, which is where the figure draws the point.
::::

::::{frame} Pre-Lab: The 470 pF Capacitor
:::{present}
A 470 pF capacitor is the load on a $50\ \Omega$ system. Before the lab:

- Find $Z_C$ at the packet's ten frequencies.
- Plot the ten points on the Smith chart.
- Be ready to explain the path they trace as frequency rises.
:::

The packet asks you to fill in the expected impedance of the 470 pF capacitor at
ten frequencies from 50 kHz to 5 MHz and plot them on the Smith chart before the
lab. The table shows four of them, worked with the result of the previous frame.

| $f$ | $Z_C$ | $\Gamma$ |
| :-- | :-- | :-- |
| 50 kHz | $-j6773\ \Omega$ | $1\angle -0.8^\circ$ |
| 500 kHz | $-j677\ \Omega$ | $1\angle -8.4^\circ$ |
| 2 MHz | $-j169\ \Omega$ | $1\angle -32.9^\circ$ |
| 5 MHz | $-j67.7\ \Omega$ | $1\angle -72.9^\circ$ |

At 5 MHz, for example,

$$X = \frac{1}{2\pi \times 5 \times 10^6 \times 470 \times 10^{-12}} = 67.7\ \Omega, \qquad \phi = \tan^{-1}\frac{50}{67.7} = 36.4^\circ$$

so $\Gamma = 1\angle -72.9^\circ$. Work the other six the same way. Over the
band you will measure, the capacitor covers only the lower right quarter of
the Smith chart's outer circle, clockwise from the open at the right edge. It
would reach the bottom of the chart, $\Gamma = 1\angle -90^\circ$, where its
reactance equals $50\ \Omega$ at 6.8 MHz, just above the top of the sweep.
::::

::::{frame} Pre-Lab: The Complex Load
:class: read-only

:::{present}
The $50\ \Omega$ resistor and the 470 pF capacitor in series, at 2 MHz:

$$Z_L = 50 - j169\ \Omega$$

$$\Gamma = \frac{-j169}{100 - j169} = 0.861\angle -30.6^\circ = -1.30\ \text{dB}$$
:::

The second mismatched load puts a resistor and a capacitor in series, so it has
both a real and an imaginary part. Its impedance at 2 MHz is the resistor plus
the capacitor's reactance from the previous frame. In the numerator the two
$50\ \Omega$ terms cancel, which leaves only the reactance. Dividing the
magnitudes, $169/196.6 = 0.861$, and subtracting the angles,
$-90^\circ - (-59.4^\circ) = -30.6^\circ$, gives $\Gamma$. The resistance equals
$Z_0$ at every frequency, so on the Smith chart the trace rides the $r = 1$
circle, starting near the open at 50 kHz and moving toward the center as the
reactance shrinks. The packet asks you to work this before the lab and to
explain the path in the lab.
::::

::::{frame} Equipment and Safety
:class: read-only

Each team of two or three cadets works at one station, and keeps it for both
lab periods. The station has a NanoVNA with its SMA cables, a black SMA-to-BNC adapter, a
BNC-to-grabber-clip cable, a $50\ \Omega$ resistor, a $1\ \text{k}\Omega$
resistor, and a 470 pF capacitor.

- RF connectors are fragile. Tighten them finger tight, and never cross-thread
  one.
- Pause the sweep before you change any connection.
- No food or drink at the bench. At least two people must be in the room while
  equipment is in use.
- Leave the bench as you found it: equipment in its original configuration,
  cables returned, trash removed.
::::

::::{frame} Procedure: Setup and Calibration
:class: read-only

1. Turn on the NanoVNA. Tap the screen, choose **Display**, and tap **Flip
   Display** so the ports face away from you. Tap **Pause Sweep**.
2. Connect the SMA-to-BNC adapter to channel 0 (labeled "1" on the board), and
   the grabber-clip cable to the adapter. Connect the blue SMA cable to
   channel 1, and leave its other end free.
3. Choose **Stimulus** and set the range from 50 kHz to 5 MHz with **Start** and
   **Stop**.
4. Choose **Cal**, then **Reset**.
5. Leave the clips apart (an open) and tap **Open**. Wait for the label to turn
   black.
6. Clip the leads together (a short) and tap **Short**.
7. Clip the leads across the $50\ \Omega$ resistor and tap **Load**. Do not
   perform a **Thru**.
8. Tap **Done**, save the calibration to slot 0 if you wish, and confirm that
   the analyzer highlights **Correction**.
::::

::::{frame} Procedure: Measurements
:class: read-only

Pause the sweep before each change, then restart it to measure. Read values
from the markers at the top of the screen; move a marker by dragging it with a
stylus or with **Markers**, **Select Marker**, and the side buttons. Record
every impedance as $Z = R + jX$. If your marker shows a resistance and an
equivalent capacitance or inductance instead, convert it at the marker
frequency $f$ with $X = -\frac{1}{2\pi f C}$ or $X = 2\pi f L$.

1. **Open.** Leave the clips apart. Record the magnitude and phase of $S_{11}$,
   and where the trace sits on the Smith chart.
2. **Short.** Clip the leads together and record the same quantities.
3. **Capacitor.** Clip the 470 pF capacitor across the leads. At each frequency
   in the packet's table, record the measured impedance in the
   **Measured $Z_C$** column beside your prediction, and compare the trace on
   the Smith chart with your predicted points.
4. **Matched load.** Clip the $50\ \Omega$ resistor across the leads. Record
   $\vert S_{11}\vert$ in dB and the resistance the marker reports.
5. **Two mismatches.** Clip the $1\ \text{k}\Omega$ resistor across the
   leads, and record the magnitude and phase of $S_{11}$ and the resistance.
   Then clip the $50\ \Omega$ resistor and the capacitor in series across the
   leads. Record $S_{11}$ and the impedance at 2 MHz, and watch the trace as the
   marker sweeps the band.

For each load, write at least one observation comparing your measurement with
your prediction.
::::

::::{frame} Lab Packet
:class: read-only doc-links

- <a class="doc-link" href="../../labs/ECE343_Lab_L15_L16_Reflection_blank.pdf" target="_blank" rel="noopener">Reflection and Transmission Coefficient Lab packet (PDF)</a>
- <a class="doc-link" href="../../handouts/SmithChart_blank.pdf" target="_blank" rel="noopener">Blank Smith chart (PDF)</a>
- <a class="doc-link" href="https://nanorfe.com/nanovna-v2-user-manual.html" target="_blank" rel="noopener">NanoVNA V2 user's guide (nanorfe.com)</a>

:::{depth}
The packet is the turn-in document for both lab periods, and each team of two
or three submits one combined report on Gradescope, with every member's name on
it. It holds the predictions table for the capacitor, a blank Smith chart for
plotting it, and the questions for each measurement. Bring your predictions to the lab already worked.
Read the NanoVNA user's guide before the lab as well; it maps the menus the
procedure uses.
:::
::::

::::{frame} What's Next
:::{present}
- **Lesson 16**: recalibrate with SMA standards and identify a filter you cannot see from its $S_{11}$ and $S_{21}$.
:::

Today you measured loads you already understood, which tests the instrument and
your calibration as much as the theory. Lesson 16 reverses the roles. The device
under test is a filter with its label taped over, and you identify what it is,
where its cutoff falls, and whether it looks capacitive or inductive in each
part of its band, using only the analyzer.

Before Lesson 16, read Measurement 6 of the lab packet.
::::
