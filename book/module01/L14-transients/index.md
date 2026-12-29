---
frame_view: true
---

# L14 - Transients

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Transients</h1>

<div class="title-rule"></div>

Today we close a switch and follow the voltage step as it bounces between the ends of the line.

Module 1: Foundations · Lesson 14

<div class="title-hero"><img src="../../viz/img/L14-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '3'; counter-reset: lo 6">
  <li>I can plot the transient response of a load connected to a source through a transmission line.</li>
</ol>

:::{depth}
Every lesson so far assumed a sinusoidal source that had been running long
enough for the line to settle. Digital signals are not like that: a logic
gate switches from 0 to 3.3 V in a nanosecond, and the line has to carry that
step. Today we connect a DC source to a line through a switch and follow what
happens after it closes. The step travels down the line, reflects from the
load, travels back, reflects from the source, and keeps bouncing, and each
reflection changes the voltage at the load by a smaller amount. We draw the
whole history on a **bounce diagram**, read the load voltage off it, and show
that the bounces add up to exactly the voltage-divider answer from circuit
theory.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 5**: on a lossless line, a forward wave carries current $+\frac{V}{Z_0}$, a backward wave $-\frac{V}{Z_0}$, and both travel at

$$v_p = \frac{1}{\sqrt{L'C'}}$$

**Lesson 6**: a load reflects

$$\Gamma_L = \frac{Z_L - Z_0}{Z_L + Z_0}$$
:::

Lesson 5 showed that in a single traveling wave the ratio of voltage to current
is $Z_0$, with a minus sign on the current of a wave traveling in the $-z$
direction, and that on a lossless line the phase velocity does not depend on
frequency. Lesson 6 derived the reflection coefficient from the boundary
condition at a load. Both results came from sinusoidal phasors. Today the
source is a step, so the first task is to confirm that the same two results
hold for a step, and then we apply them at both ends of the line.
::::

::::{frame} A Step Travels Down a Lossless Line Unchanged
:::{present}
<img src="../../viz/img/L14-step-travel.svg"
     alt="Two plots along the line from z = minus l to z = 0. In the upper plot the voltage is a step of height f whose front has moved toward the load at the speed v p. In the lower plot the current is a step of height f over Z0 whose front has moved the same distance."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The lossless telegrapher's equations of Lesson 3 hold for any waveform, so we can test a step in the first one.
$$-\frac{\partial v}{\partial z} = L'\frac{\partial i}{\partial t}$$
:::
:::{step} We try a shape $f$ that moves toward the load at $v_p$, with a current of the same shape divided by $Z_0$.
$$v = \class{q1}{f\left(t - z/v_p\right)}, \qquad i = \class{q2}{f\left(t - z/v_p\right)/Z_0}$$
:::
:::{step} By the chain rule, each side brings out the same factor, so the guess satisfies the equation.
:class: result
$$\begin{aligned} -\frac{\partial v}{\partial z} &= \frac{1}{v_p} f' = \sqrt{L'C'}\ f' \\ L'\frac{\partial i}{\partial t} &= \frac{L'}{Z_0} f' = \sqrt{L'C'}\ f' \end{aligned}$$
:::
:::{takeaway}
Any shape travels unchanged at $v_p$, with current $\pm v/Z_0$, and the equations are linear, so separate waves add.
:::

The lossless telegrapher's equations from Lesson 3 hold for any waveform, not
only sinusoids, so we can test a step directly. We guess that the voltage is
any function $f$ of the single variable $t - z/v_p$, which describes a shape
moving in the $+z$ direction at speed $v_p$, and that the current is the same
shape divided by $Z_0$. The figure draws both for a step: the dashed line is
the front at an earlier time, and the front has moved toward the load since
then without changing. By the chain rule, differentiating with respect to $z$
brings out a factor of $-1/v_p$, and differentiating with respect to $t$ brings
out a factor of one, where $f'$ is the derivative of $f$ with respect to its
argument. Substituting $v_p = 1/\sqrt{L'C'}$ and $Z_0 = \sqrt{L'/C'}$, the two
sides are equal. The second equation checks the same way. So on a lossless
line a step travels at $v_p$ without changing shape, and its current is its
voltage over $Z_0$. A backward wave, $f(t + z/v_p)$, passes the same check with
$i = -f/Z_0$: the $z$ derivative changes sign, so the current must as well. The
equations are also linear, so the responses to several steps add, and we can
follow each wave separately and sum them.
::::

::::{frame} At Turn-On the Source Sees Only Z₀
:::{present}
<img src="../../viz/img/L14-turn-on.svg"
     alt="A source V s with series resistance Z s connects through a switch, closed at t = 0, to a line of characteristic impedance Z0 that runs from z = minus l to z = 0. The voltage V1 plus appears across the input of the line and the current I1 plus flows into it. The load Z L at the far end appears in a faded gray."
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Just after the switch closes, the only wave on the line is the first one, so its current is its voltage over $Z_0$.
$$\class{q2}{I_1^+} = \frac{\class{q1}{V_1^+}}{Z_0}$$
:::
:::{step} We write Kirchhoff's voltage law around the source and the input of the line, then substitute the current.
$$V_s = \class{q2}{I_1^+} Z_s + \class{q1}{V_1^+} = V_1^+ \left(\frac{Z_s}{Z_0} + 1\right)$$
:::
:::{step} The first wave is a voltage divider between $Z_s$ and $Z_0$.
:class: result
$$\class{q1}{V_1^+} = V_s \frac{Z_0}{Z_s + Z_0}$$
:::
:::{takeaway}
The load does not appear in $V_1^+$. The step has not reached it, so the line looks to the source like a resistor $Z_0$.
:::

A source with voltage $V_s$ and internal resistance $Z_s$ connects to the line
at $z = -\ell$ through a switch that closes at $t = 0$. Immediately afterward,
the step has traveled only an infinitesimal distance, and it carries no
information about the load yet, which is why the figure draws the load faded.
The only wave on the line is the incident
wave, whose voltage $V_1^+$ and current $I_1^+$ are in the ratio $Z_0$, so the
line looks to the source like a resistor of value $Z_0$. Kirchhoff's voltage
law around the source and the line's input gives a voltage divider between
$Z_s$ and $Z_0$. The load does not appear in the result.
::::

::::{frame} The Load Reflects the Step at t = T
:class: figure-first

:::{present}
<img src="../../viz/img/L14-load-reflect.svg"
     alt="The voltage along the line at three times. Before T, a step of height V1 plus is partway to the load. At T, the step fills the line. Between T and 2T, a second step of height Gamma L times V1 plus sits on top of the first near the load and moves back toward the source."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The step crosses the line in the **one-way delay** $T$. Until then the load sees nothing.
$$T = \frac{\ell}{v_p}$$
:::
:::{step} At the load $V = Z_L I$ must hold, so the derivation of Lesson 6 applies and a reflected wave appears.
$$\class{q2}{V_1^- = \Gamma_L V_1^+}$$
:::
:::{step} The load voltage jumps from zero to the sum of the two waves.
:class: result
$$\begin{aligned} V(0) &= \class{q1}{V_1^+} + \class{q2}{\Gamma_L V_1^+} \\ &= V_1^+\left(1 + \Gamma_L\right) \end{aligned}$$
:::
:::{takeaway}
For a resistive load $\Gamma_L$ is a real number between $-1$ and $1$, so the reflected wave is another step, traveling back toward the source.
:::

The step takes a time $T = \ell/v_p$, the **one-way delay**, to reach the load.
Until then the load sees nothing. When the step arrives, the voltage and current
at the load must satisfy $V = Z_L I$, and the derivation of Lesson 6 applies
without change: a single incident wave satisfies the load only if
$Z_L = Z_0$, so a reflected wave appears with amplitude $\Gamma_L V_1^+$. For a
resistive load, $\Gamma_L$ is real. The load voltage jumps from zero to
$V_1^+(1 + \Gamma_L)$, the transmission coefficient times the incident step.
The figure draws the voltage along the line before the step arrives, as it
arrives, and afterward, when the reflected wave is on its way back and the
part of the line it has passed holds the sum of the two waves.
::::

::::{frame} The Source Resistance Reflects the Returning Wave
:class: chain

:::{step} At $t = 2T$ the reflected wave reaches the source, and a new forward wave $V_2^+$ appears. Kirchhoff's voltage law now holds three waves.
$$V_s = Z_s\frac{V_1^+ - V_1^- + V_2^+}{Z_0} + V_1^+ + V_1^- + V_2^+$$
:::
:::{step} We subtract the equation the source satisfied at turn-on, which removes $V_s$ and $V_1^+$.
$$0 = Z_s\frac{V_2^+ - V_1^-}{Z_0} + V_1^- + V_2^+$$
:::
:::{step} We multiply by $Z_0$ and collect the terms in each wave.
$$V_2^+\left(Z_s + Z_0\right) = V_1^-\left(Z_s - Z_0\right)$$
:::
:::{step} The source reflects the returning wave with the **source reflection coefficient** $\Gamma_s$.
:class: result
$$V_2^+ = \Gamma_s V_1^-, \qquad \Gamma_s = \frac{Z_s - Z_0}{Z_s + Z_0}$$
:::
:::{takeaway}
The returning wave sees $Z_s$ as its load. The ideal source adds no new wave, because its voltage does not change after $t = 0$.
:::

When the reflected wave arrives back at the source, the source must again
satisfy Kirchhoff's voltage law, and a new forward wave $V_2^+$ appears. The
total voltage at the source end is now the sum of three waves, and the total
current is the sum of their currents, with the backward wave's current
subtracting. Subtracting the equation the source satisfied at $t = 0^+$
removes $V_s$ and $V_1^+$, which leaves a boundary condition on $V_1^-$ and
$V_2^+$ alone. Collecting terms gives
$V_2^+(Z_s + Z_0) = V_1^-(Z_s - Z_0)$. The returning wave sees the source
resistance as its load, and the source reflects it with
$\Gamma_s$, the **source reflection coefficient**. The ideal voltage
source itself does not reflect anything new, because its voltage never changes
after $t = 0$.
::::

::::{frame} A Bounce Diagram Tracks Every Wave
:class: big-figure

:::{present}
<img src="../../viz/img/L14-bounce-general.svg"
     alt="Bounce diagram. Two vertical lines stand for the source at z = minus l and the load at z = 0, and time runs down from 0 to 4T. The wave V1 plus crosses from the source to the load by T. V1 minus, equal to Gamma L times V1 plus, crosses back by 2T. V2 plus, equal to Gamma s times V1 minus, crosses to the load by 3T, and V2 minus, equal to Gamma L times V2 plus, crosses back by 4T."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Position runs across, from the source to the load, and time runs down. Each wave crosses in one delay $T$.
:::
:::{step} The first wave leaves the source at $t = 0$.
$$\class{q1}{V_1^+} = V_s\frac{Z_0}{Z_s + Z_0}$$
:::
:::{step} Each wave that reaches an end produces the next one, multiplied by that end's reflection coefficient.
$$\class{q2}{V_1^- = \Gamma_L V_1^+}, \qquad \class{q1}{V_2^+ = \Gamma_s V_1^-}$$
:::
:::{step} The voltage at any point and time is the sum of every wave that has passed that point by then.
:class: result
:::

Each wave produces the next when it reaches an end, so the amplitudes form a
sequence: $V_1^+$, then $\Gamma_L V_1^+$, then $\Gamma_s\Gamma_L V_1^+$, and so on,
each one multiplied by the reflection coefficient at the end it just reached.
A **bounce diagram** keeps track of them. Position runs across, from the source
at $z = -\ell$ to the load at $z = 0$, and time runs down. Each wave is a line
that crosses the diagram in one delay $T$, labeled with its amplitude. The
figure names the first four waves, with the waves traveling toward the load in
purple and the waves traveling back toward the source in teal. To find the
voltage at any point and time, we add every wave that has reached that point
by that time.
::::

::::{frame} The Load Voltage Is a Staircase
:::{present}
<img src="../../viz/img/L14-staircase.svg"
     alt="The voltage at the load against time. It is zero until T, jumps up at T, and jumps again at 3T, 5T, and 7T by smaller and smaller amounts. One arrow marks the height of the first jump and a second arrow marks the height of the jump at 3T."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} At $t = T$ the first wave arrives and the load reflects it, so two waves add at the load until $3T$.
$$V_L = \class{q1}{V_1^+\left(1 + \Gamma_L\right)}$$
:::
:::{step} At $3T$ the wave $\Gamma_s\Gamma_L V_1^+$ arrives with its own reflection. The pair adds the first jump times $\Gamma_L\Gamma_s$.
$$\begin{aligned} V_L &= \class{q1}{V_1^+\left(1 + \Gamma_L\right)} + \class{q2}{\Gamma_L\Gamma_s V_1^+\left(1 + \Gamma_L\right)} \\ &= V_1^+\left(1 + \Gamma_L\right)\left(1 + \Gamma_L\Gamma_s\right) \end{aligned}$$
:::
:::{step} Each round trip adds one more power of $\Gamma_L\Gamma_s$. This is the voltage from $5T$ to $7T$.
:class: result
$$V_L = V_1^+\left(1 + \Gamma_L\right)\left[1 + \Gamma_L\Gamma_s + \left(\Gamma_L\Gamma_s\right)^2\right]$$
:::
:::{takeaway}
The load voltage changes only at odd multiples of $T$, and each jump is the one before it times $\Gamma_L\Gamma_s$.
:::

The load sees two new waves at each odd multiple of $T$: one arriving and the one
it reflects. At $t = T$ those are $V_1^+$ and $\Gamma_L V_1^+$. The next forward
wave, $\Gamma_s\Gamma_L V_1^+$, arrives at $t = 3T$, together with its
reflection, which multiplies it by $(1 + \Gamma_L)$ again. Factoring out
$V_1^+(1 + \Gamma_L)$, each round trip adds one more power of
$\Gamma_L\Gamma_s$:

$$\begin{aligned} V_L &= V_1^+(1 + \Gamma_L), & T < t < 3T \\ V_L &= V_1^+(1 + \Gamma_L)\left(1 + \Gamma_L\Gamma_s\right), & 3T < t < 5T \\ V_L &= V_1^+(1 + \Gamma_L)\left[1 + \Gamma_L\Gamma_s + \left(\Gamma_L\Gamma_s\right)^2\right], & 5T < t < 7T \end{aligned}$$

The load voltage is a staircase with a step every $2T$. The figure draws it
for a line whose $\Gamma_L\Gamma_s$ is positive, so every jump is upward; when
the product is negative the jumps alternate in sign, as they do in the worked
example below.
::::

::::{frame} The Jumps Add Up to a Geometric Series
:class: chain

:::{step} After many round trips the load voltage is a **geometric series** with ratio $\Gamma_L\Gamma_s$. It converges when $\vert\Gamma_L\Gamma_s\vert < 1$.
$$\begin{aligned} V_L(\infty) &= V_1^+\left(1 + \Gamma_L\right)\sum_{n=0}^{\infty}\left(\Gamma_L\Gamma_s\right)^n \\ &= \frac{V_1^+\left(1 + \Gamma_L\right)}{1 - \Gamma_L\Gamma_s} \end{aligned}$$
:::
:::{step} We put the two terms of the denominator over the product of the two sums.
$$\begin{aligned} &1 - \Gamma_L\Gamma_s \\ &\quad = \frac{(Z_L + Z_0)(Z_s + Z_0) - (Z_L - Z_0)(Z_s - Z_0)}{(Z_L + Z_0)(Z_s + Z_0)} \end{aligned}$$
:::
:::{step} In the numerator the $Z_LZ_s$ and $Z_0^2$ terms cancel, and the four cross terms remain.
:class: result
$$= \frac{2Z_0(Z_L + Z_s)}{(Z_L + Z_0)(Z_s + Z_0)}$$
:::

After many round trips, the load voltage is the sum of a **geometric series**
with ratio $\Gamma_L\Gamma_s$. For passive resistors each reflection coefficient
lies between $-1$ and $1$, and unless both are $\pm 1$ the magnitude of the
ratio is less than one, so the series converges to
$1/(1 - \Gamma_L\Gamma_s)$. To simplify the result, we write each factor in
terms of the impedances, starting with the denominator. We put both terms over the
product of the two sums and expand the numerator: the $Z_L Z_s$ and $Z_0^2$
terms cancel, and the four cross terms leave $2Z_0Z_L + 2Z_0Z_s$.
::::

::::{frame} The Steady State Is the DC Voltage Divider
:class: chain

:::{step} We write the other factor, $1 + \Gamma_L$, in terms of the impedances as well.
$$1 + \Gamma_L = \frac{2Z_L}{Z_L + Z_0}$$
:::
:::{step} We substitute $V_1^+$ from turn-on and both factors into the sum of the series.
$$V_L(\infty) = V_s\ \frac{2Z_0 Z_L (Z_L + Z_0)(Z_s + Z_0)}{2Z_0 (Z_s + Z_0)(Z_L + Z_0)(Z_L + Z_s)}$$
:::
:::{step} The factors $Z_s + Z_0$, $Z_L + Z_0$, and $2Z_0$ cancel, which leaves the voltage divider of circuit theory.
:class: result
$$V_L(\infty) = V_s\frac{Z_L}{Z_L + Z_s}$$
:::
:::{takeaway}
The line does not appear in the final value. At DC the wavelength is infinite, so every line is electrically short and behaves as a pair of wires.
:::

Adding one to $\Gamma_L$ over a common denominator gives
$2Z_L/(Z_L + Z_0)$. We substitute it, $V_1^+$ from the turn-on divider, and
the denominator from the previous frame:

$$V_L(\infty) = V_s\frac{Z_0}{Z_s + Z_0} \cdot \frac{2Z_L}{Z_L + Z_0} \cdot \frac{(Z_L + Z_0)(Z_s + Z_0)}{2Z_0(Z_L + Z_s)}$$

The factors of $Z_s + Z_0$, $Z_L + Z_0$, and $2Z_0$ all cancel.
What remains is the voltage divider between the source resistance and the load,
the answer circuit theory gives for a source wired directly to a load. The line
changes how the voltage gets there, not where it ends up. This agrees with
Lesson 3: at DC the wavelength is infinite, every line is electrically short,
and the line behaves as an ideal pair of wires.
::::

::::{frame} Worked Example: A 400 m Line
:::{present}
<img src="../../viz/img/L14-example.svg"
     alt="A 10 volt source with a 25 ohm series resistance drives a 50 ohm line 400 meters long, from z = minus l to z = 0, that ends in a 150 ohm load."
     style="max-width: 620px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The line is 400 m long with $v_p = 2 \times 10^8$ m/s, which sets the one-way delay.
$$T = \frac{\ell}{v_p} = \frac{400}{2 \times 10^8} = 2\ \mu\text{s}$$
:::
:::{step} The first wave is the divider between $Z_s$ and $Z_0$.
$$V_1^+ = 10 \times \frac{50}{25 + 50} = 6.67\ \text{V}$$
:::
:::{step} The two reflection coefficients set every later wave.
:class: result
$$\Gamma_L = \frac{150 - 50}{150 + 50} = 0.5, \qquad \Gamma_s = \frac{25 - 50}{25 + 50} = -\frac{1}{3}$$
:::

The rest of the lesson uses one circuit. A 10 V source with
$Z_s = 25\ \Omega$ closes onto 400 m of $50\ \Omega$ line that ends in
$150\ \Omega$, and waves travel on the line at $v_p = 2 \times 10^8$ m/s. Three
numbers set everything that follows: the one-way delay, the first wave, and
the pair of reflection coefficients. The load is larger than $Z_0$, so
$\Gamma_L$ is positive, and the source resistance is smaller than $Z_0$, so
$\Gamma_s$ is negative.
::::

::::{frame} Worked Example: The Bounce Diagram
:class: big-figure

:::{present}
<img src="../../viz/img/L14-bounce.svg"
     alt="Bounce diagram for a 10 volt step through 25 ohms into a 50 ohm line ending in 150 ohms: waves of plus 6.67, plus 3.33, minus 1.11, minus 0.56, and plus 0.19 volts zigzag between the source and the load, one delay T apart. Beside the load line the load voltage reads 0 volts before T, 10.00 volts from T to 3T, 8.33 volts from 3T to 5T, and 8.61 volts after 5T."
     style="max-width: 520px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Each wave is the one before it times the coefficient of the end it reached.
$$\class{q1}{6.67} \xrightarrow{\Gamma_L} \class{q2}{3.33} \xrightarrow{\Gamma_s} \class{q1}{-1.11} \xrightarrow{\Gamma_L} \class{q2}{-0.56} \xrightarrow{\Gamma_s} \class{q1}{0.19}\ \text{V}$$
:::
:::{step} Adding the pair of waves that meets at the load at $T$, $3T$, and $5T$ gives the load voltage.
:class: result
$$V_L = 10.00,\quad 8.33,\quad 8.61\ \text{V}$$
:::
:::{takeaway}
The load sees nothing for $2\ \mu$s, jumps to 10 V, and is within 0.01 V of its final value after $7T = 14\ \mu$s.
:::

:::{admonition} Worked example — the first three steps at the load
:class: tip
The one-way delay is $T = \ell/v_p = 400/(2 \times 10^8) = 2\ \mu$s. At turn-on,

$$V_1^+ = 10 \times \frac{50}{25 + 50} = 6.67\ \text{V}$$

and the two reflection coefficients are

$$\Gamma_L = \frac{150 - 50}{150 + 50} = 0.5, \qquad \Gamma_s = \frac{25 - 50}{25 + 50} = -\frac{1}{3}$$

The waves are $6.67$, $0.5 \times 6.67 = 3.33$,
$-\frac{1}{3} \times 3.33 = -1.11$, $0.5 \times (-1.11) = -0.56$, then
$0.19$ and $0.09$ V. Adding the pairs that reach the load gives the table:

| $t$ | New waves at the load | $V_L$ |
| :-- | :-- | :-- |
| $0$ to $T$ | none | $0$ |
| $T$ to $3T$ | $6.67 + 3.33$ | $10.00$ V |
| $3T$ to $5T$ | $-1.11 - 0.56$ | $8.33$ V |
| $5T$ to $7T$ | $0.19 + 0.09$ | $8.61$ V |

The load sees nothing for $2\ \mu$s, jumps to 10 V, and then settles in smaller
and smaller steps toward the DC divider value,
$V_L(\infty) = 10 \times 150/175 = 8.57$ V. After $7T = 14\ \mu$s it is within
$0.01$ V of the final value. The bounce diagram writes the load voltage for
each interval beside the load line.
:::
::::

::::{frame} The Load Voltage Settles to the DC Value in Shrinking Steps
:class: figure-first

:::{present}
<img src="../../viz/img/L14-load-voltage.svg"
     alt="Voltage at the load and at the source against time for the worked example: the load jumps to 10 volts at T, drops to 8.33 at 3T, rises to 8.61 at 5T, and settles toward 8.57 volts; the source starts at 6.67 volts and settles to the same value"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The load overshoots to 10 V at $T$, because the load is larger than $Z_0$ and $\Gamma_L$ is positive.
:::
:::{step} The source reflection is negative, so the next jump pulls the load down to 8.33 V, and the jumps alternate in sign.
:::
:::{step} Each jump is $\vert\Gamma_L\Gamma_s\vert = 1/6$ of the one before, and both ends settle to the DC divider, $10 \times 150/175$.
:class: result
$$V_L(\infty) = 8.57\ \text{V}$$
:::

The figure plots the staircase for the worked example, at both ends of the line.
The load voltage overshoots to 10 V at $t = T$, because the load is larger than
$Z_0$ and $\Gamma_L$ is positive. The source reflection is negative, so the next
correction pulls it back down to 8.33 V, and the corrections alternate in sign
from then on. The voltage at the source starts at the divider value
$V_1^+ = 6.67$ V and changes every $2T$ as well. Both ends settle to the same
value, 8.57 V, as the steps shrink by a factor of
$\vert\Gamma_L\Gamma_s\vert = 1/6$ each round trip.
::::

::::{frame} Watch the Step Bounce
:class: viz-frame

:::{present}
<iframe src="../../viz/line-transient.html"
        width="100%" height="504"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A 10 volt step bouncing on a 50 ohm line: the voltage along the line at one instant, and the voltage at the source and load against time"
        data-autosize>
</iframe>
:::

The widget runs the worked example. The top panel shows the voltage along the
line at the time on the slider, and the bottom panel traces the voltage at the
source and at the load up to that time. The animation starts when the page loads; the **Animate** toggle pauses it. Watch the 6.67 V step
cross the line in one delay $T$, then watch each reflection add or subtract a
smaller step. Now set $R_L = 50\ \Omega$: the load is matched, nothing
reflects, and the line settles at $T$. Set $R_s = 50\ \Omega$ with any load:
the source absorbs the first reflection, and the line settles at $2T$. Set
$R_L = 1000\ \Omega$ and $R_s = 0$ to see a nearly open line driven by a
near-ideal source ring for a long time.
::::

::::{frame} Matching Either End Stops the Bounces
:class: compare

:::{step} A **matched load**, $Z_L = Z_0$, absorbs the first wave. The whole line settles at $T$.
<img src="../../viz/img/L14-case-matched-load.svg"
     alt="Voltage against time for a matched load. The source end sits at V1 plus from time zero, and the load rises to V1 plus at T and stays there.">
:::
:::{step} A **matched source**, $Z_s = Z_0$, absorbs the first reflection. The whole line settles at $2T$.
<img src="../../viz/img/L14-case-matched-source.svg"
     alt="Voltage against time for a matched source. The load jumps above V1 plus at T and stays. The source end sits at V1 plus until 2T, then rises to the same value and stays.">
:::
:::{step} An **open** load, $\Gamma_L = 1$, doubles the arriving step to $2V_1^+$, and an unmatched source keeps the bounces going.
<img src="../../viz/img/L14-case-open.svg"
     alt="Voltage against time for an open load and an unmatched source. The load jumps to twice V1 plus at T, drops at 3T, and rises a little at 5T. The source end starts at V1 plus and steps at 2T and 4T.">
:::
:::{takeaway}
A **shorted** load, $\Gamma_L = -1$, cancels every arriving wave and stays at zero. In every case the final value is the DC divider.
:::

Four cases cover most of what you will meet in practice. A **matched load**
absorbs the first wave completely, so the load voltage rises once and stays,
which is why high-speed digital lines end in a resistor equal to $Z_0$. A
**matched source** absorbs the first reflection instead, so the load voltage
steps once at $T$ and the whole line settles after one round trip; this is the idea behind series termination of a digital
driver. An **open** end doubles the arriving step, and a **short** cancels it.
In every case the final value is the DC divider. Each figure plots the voltage
at the load and at the source end: the first two use the worked example's
line with one resistor changed to $50\ \Omega$, and the third leaves its load
open.

| Case | Result |
| :-- | :-- |
| Matched load, $Z_L = Z_0$ | Settled everywhere at $T$ |
| Matched source, $Z_s = Z_0$ | Settled everywhere at $2T$ |
| Open load, $\Gamma_L = 1$ | Load jumps to $2V_1^+$ |
| Shorted load, $\Gamma_L = -1$ | Load stays at zero |
::::

::::{frame} Example Problem: A Reflection at the Source End
:::{present}
A $2\ \text{V}$ step source with $Z_s = 50\ \Omega$ drives a $50\ \Omega$ line with $v_p = 2\times10^{8}\ \text{m/s}$. The voltage at the source end is $1.00\ \text{V}$, then steps to $1.25\ \text{V}$ at $t = 15\ \text{ns}$ and stays.

- Find $\ell$ and $Z_L$.
:::

:::{admonition} Example problem — solution
:class: tip
When the switch closes, the source sees only $Z_0$, so the first wave is

$$V_1^+ = V_s \frac{Z_0}{Z_s + Z_0} = 2 \times \frac{50}{50 + 50} = 1.00\ \text{V}$$

which is the first voltage the source end shows.

The voltage at the source end cannot change until the step has traveled to the
load and its reflection has returned, a round trip of $2T$. That time gives the
length of the line:

$$\begin{aligned} 2T &= 15\ \text{ns} \\ T &= 7.5\ \text{ns} \\ \ell &= v_p T = \left(2\times10^{8}\right)\left(7.5\times10^{-9}\right) = 1.5\ \text{m} \end{aligned}$$

The source resistance equals $Z_0$, so the source reflects nothing:

$$\Gamma_s = \frac{Z_s - Z_0}{Z_s + Z_0} = \frac{50 - 50}{50 + 50} = 0$$

The step at $2T$ is therefore the reflected wave alone, and it gives the
reflection coefficient of the load:

$$\begin{aligned} V_1^- &= 1.25 - 1.00 = 0.25\ \text{V} \\ \Gamma_L &= \frac{V_1^-}{V_1^+} = \frac{0.25}{1.00} = 0.25 \end{aligned}$$

We solve the definition of $\Gamma_L$ for the load:

$$\begin{aligned} \Gamma_L &= \frac{Z_L - Z_0}{Z_L + Z_0} \\ Z_L &= Z_0\frac{1 + \Gamma_L}{1 - \Gamma_L} = 50 \times \frac{1.25}{0.75} = 83.3\ \Omega \end{aligned}$$

We check the answer with the DC voltage divider. With $\Gamma_s = 0$ no wave
leaves the source after $2T$, so $1.25\ \text{V}$ must be the steady state:

$$V_L(\infty) = V_s \frac{Z_L}{Z_L + Z_s} = 2 \times \frac{83.3}{83.3 + 50} = 1.25\ \text{V}$$

The load reached $1.25\ \text{V}$ earlier, at $T = 7.5\ \text{ns}$, when the
first wave arrived and reflected.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Waveform on a lossless line | Any shape travels unchanged at $v_p$, with current $\pm\frac{V}{Z_0}$ | $f\left(t - \frac{z}{v_p}\right)$ |
| Turn-on | The source sees only $Z_0$ | $V_1^+ = V_s\frac{Z_0}{Z_s + Z_0}$ |
| $T$ | One-way delay | $\frac{\ell}{v_p}$ |
| $\Gamma_L$, $\Gamma_s$ | Reflection at the load and at the source | $\frac{Z_L - Z_0}{Z_L + Z_0}$, $\frac{Z_s - Z_0}{Z_s + Z_0}$ |
| Bounce diagram | Position across, time down, each wave labeled | each wave $\times$ the next end's $\Gamma$ |
| Steady state | Geometric series in $\Gamma_L\Gamma_s$ | $V_s\frac{Z_L}{Z_L + Z_s}$, the DC divider |
| Matched load or source | Settles at $T$ or $2T$ | no ringing |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L14_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L14_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lessons 15 and 16**: the reflection coefficient, measured. You calibrate a network analyzer, measure known loads, and identify an unknown device.
:::

Today closes the theory of Module 1: a line's waves, its impedance, its
reflections, matching, the Smith chart, and now its response to a step. The
next two periods put a vector network analyzer in your hands. It launches a
wave down a cable, measures the wave that comes back, and reports $\Gamma$
across a band of frequencies, which is every quantity from Lessons 6 through 13
on one screen. Lesson 15 calibrates the instrument and measures loads whose
reflection coefficients you can predict; Lesson 16 uses it to identify a device
you cannot see.

Before Lesson 15, read the whole lab packet and the
[NanoVNA user's guide](https://nanorfe.com/nanovna-v2-user-manual.html), and work the
predictions the packet asks for.
::::
