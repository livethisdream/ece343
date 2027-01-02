---
frame_view: true
---

# L32 - Magnetostatics Lab

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Magnetostatics Lab</h1>

<div class="title-rule"></div>

Today you compute the magnetic fields of Module 3 in Python, then wind a coil and measure its field.

Module 3: Magnetostatics · Lesson 32

<div class="title-hero"><img src="../../viz/img/L32-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '7'">
  <li>I can apply the Biot-Savart law to simple magnetostatic systems to find the magnetic field at an observation point.</li>
  <li>I can articulate the meaning of both the integral form and point form of Gauss's Law for magnetism.</li>
  <li>I can use Ampere's Law to calculate the magnetic field at an observation point for simple magnetostatic systems.</li>
  <li>I can apply the magnetic field boundary conditions to calculate magnetic fields on both sides of a material boundary.</li>
</ol>

:::{depth}
Lessons 28 through 30 found magnetic fields with pencil and paper, one
symmetric geometry at a time. In Part A of this lab you hand the Biot-Savart
law to a computer, build the fields of a wire, a loop, a pair of loops, and a
solenoid by adding up short pieces of current, and check each against the
result you derived. You also test Gauss's law for magnetism and Ampere's law on
a grid. In Part B you wind a coil, measure the field on its axis with a Hall
sensor, and compare the measurement with Part A. You work in a team of two or
three and turn in one notebook.
:::
::::

::::{frame} Where We Were
:::{present}
| Lesson | Result the lab checks |
| :-- | :-- |
| 28 | $\mathbf{H}$ of a finite wire and on a loop's axis |
| 28 | $\oint \mathbf{B}\cdot d\mathbf{s} = 0$, $\nabla\cdot\mathbf{B} = 0$ |
| 29 | $\oint \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$; $H = I/(2\pi\rho)$ |
| 30 | $H = nI$ inside a long solenoid |
:::

Each part of the lab reproduces a result from Module 3. Lesson 28 integrated
the Biot-Savart law along a finite wire and around a loop, and showed that
magnetic field lines close, so the flux of $\mathbf{B}$ out of any closed
surface is zero. Lesson 29 derived Ampere's law and the field of an infinite
wire, which the finite wire approaches when it is long. Lesson 30 used Ampere's
law for the long solenoid and added up loops for a finite one.
::::

::::{frame} The Biot-Savart Law as a Sum
:::{present}
<img src="../../viz/img/L32-sum.svg"
     alt="A straight wire carrying current I, split into M short pieces with a dot at the center of each. One piece carries the label I delta l sub k, its current element; the vector R sub k runs from its center to a field point, and the field H at the field point points into the page"
     style="max-width: 500px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The notebook splits the wire into $M$ straight pieces and puts each piece's current element $\class{q1}{I\ \Delta\mathbf{l}_k}$ at the piece's center.
:::
:::{step} Each piece adds Lesson 28's field at the field point, with $\mathbf{R}_k$ drawn from the piece's center.
$$\Delta\mathbf{H}_k = \frac{\class{q1}{I\ \Delta\mathbf{l}_k}\times\mathbf{R}_k}{4\pi R_k^3}$$
:::
:::{step} The sum over the $M$ pieces replaces Lesson 28's integral.
:class: result
$$\class{q2}{\mathbf{H}} \approx \sum_{k=1}^{M} \frac{\class{q1}{I\ \Delta\mathbf{l}_k}\times\mathbf{R}_k}{4\pi R_k^3}$$
:::
:::{takeaway}
More pieces give a smaller error, as long as each piece is short compared with its distance $R_k$ to the field point.
:::

The notebook replaces Lesson 28's integral with a sum. It splits a wire into
$M$ straight pieces, treats each piece's current element $I\ \Delta\mathbf{l}_k$
as if it sat at the piece's center, and adds the contributions, with
$\mathbf{R}_k$ the vector from that center to the field point. The figure
marks one piece's current element in purple and the field at the field point
in teal; the gray lines run from the other pieces, whose fields the sum adds.
As $M$ grows the sum approaches the integral. The approximation is good only
when a piece is short compared with its distance to the field point; in Part
A1 you measure how many pieces one field point needs.
NumPy evaluates each piece's contribution at every field point at once, so
the only loop is over the pieces.
::::

::::{frame} A Helmholtz Pair
:class: read-only

:::{present}
Two loops at $z = \pm a/2$, each carrying $I$:

$$\begin{aligned} H_z(0) &= 2\ \frac{I a^2}{2\left(a^2 + a^2/4\right)^{3/2}} \\ &= \frac{I a^2}{\left(5/4\right)^{3/2} a^3} \\ &= \left(\frac{4}{5}\right)^{3/2}\frac{I}{a} = 0.716\ \frac{I}{a} \end{aligned}$$
:::

Two identical loops on one axis, a distance $d$ apart, both carrying $I$ the
same way, make a field that is unusually uniform near the middle when $d = a$.
That arrangement is a **Helmholtz pair**, and laboratories use it to calibrate
magnetic sensors. The center field is the sum of two of Lesson 28's on-axis
fields, each evaluated at $z = a/2$: the $a^2$ in the numerator and the
$a^3$ that comes out of the denominator leave $(4/5)^{3/2} I/a$. For a pair
with $a = 5\ \text{cm}$ and $I = 2\ \text{A}$ that is $28.6\ \text{A/m}$. In
Part A3 you plot the axial field of the notebook's pair for spacings of $a/2$,
$a$, and $2a$. You find how the field near the center changes with the
spacing, and how far from the center the Helmholtz pair's field stays within
1% of its center value.
::::

::::{frame} Gauss's Law for Magnetism on a Grid
:class: read-only

:::{present}
Two long wires along $z$: $\partial/\partial z = 0$, so

$$\nabla\cdot\mathbf{B} = \frac{\partial B_x}{\partial x} + \frac{\partial B_y}{\partial y}$$

Around any square: flux of $\mathbf{B}$ is 0; $\oint \mathbf{H}\cdot d\mathbf{l} = I_\text{encl}$.
:::

Part A5 puts two long wires on a grid in the $x$–$y$ plane, $3\ \text{A}$ out
of the page and $2\ \text{A}$ into it, each with Lesson 29's field. A long
wire's field is the same in every plane of constant $z$, so the derivative
along $z$ is zero and the two terms on the grid are the whole divergence, and
you judge how close their sum comes to zero. The notebook then integrates
around four squares in the plane: one around each wire, one around both, and
one around neither. For each square it adds up $\mathbf{H}$ around the edge,
counterclockwise, and finds the flux of $\mathbf{B}$ out through it. Lesson
29's Ampere's law and Lesson 28's Gauss's law for magnetism give all eight
numbers, so predict them, with their signs, before you run the cell. Lesson 26
ran the same flux test on $\epsilon_0\mathbf{E}$ around line charges, and
Question A5 asks you to compare the two results.
::::

::::{frame} The Loop's Cross Section
:class: read-only

:::{present}
In the $x$–$z$ plane through the loop's axis, the grid takes two terms:

$$\frac{\partial H_x}{\partial x} + \frac{\partial H_z}{\partial z}$$

Lesson 17's divergence, for a field that is symmetric about the $z$ axis:

$$\nabla\cdot\mathbf{H} = \frac{1}{\rho}\frac{\partial(\rho H_\rho)}{\partial\rho} + \frac{\partial H_z}{\partial z}$$
:::

Question A6 runs the divergence test on the loop's field, in the $x$–$z$
plane that contains the loop's axis, and the two-term sum does not come out
zero. Lesson 26's test on a point charge's field failed the same way. Lesson
17's divergence in cylindrical coordinates is the tool for finding what the
grid leaves out. The loop's field is symmetric about the axis, so it has no
$\phi$ component and no $\phi$ dependence, and the divergence has the two
terms above. In the $x$–$z$ plane, $\rho = \vert x\vert$ and $H_\rho$ is $H_x$
with the sign of $x$. In Question A6 you compare this divergence with the two
terms the grid takes, find the term the grid misses, and add it in the code.
::::

::::{frame} How a Hall Sensor Measures B
:class: math-under

:::{present}
<img src="../../viz/img/L32-hall.svg"
     alt="A thin slab of width w and thickness t. A bias current I runs along its length, the field B points up through its face, a carrier moving with velocity u curves toward the near edge, positive charge sits along the near edge and negative charge along the far edge, and the Hall voltage V sub H spans the width"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A field $\class{q2}{B}$ through the slab pushes the drifting carriers sideways, until the electric field $E_H$ of the piled-up charge pushes back as hard.
$$q E_H = q u \class{q2}{B}$$
:::
:::{step} Across the width $w$, that electric field makes the **Hall voltage** $\class{q1}{V_H}$.
$$\class{q1}{V_H} = E_H w = u \class{q2}{B} w$$
:::
:::{step} The bias current sets the drift velocity $u$, so the Hall voltage is proportional to $\class{q2}{B}$.
:class: result
$$I = n q u\ w t \ \Rightarrow\ \class{q1}{V_H} = \frac{I \class{q2}{B}}{n q t}$$
:::
:::{takeaway}
The chip amplifies $V_H$ and adds an offset, so its output is $V = V_q + SB$, with $V_q \approx 2.5\ \text{V}$.
:::

A Hall sensor is a thin slab of semiconductor, of width $w$ and thickness $t$,
carrying a bias current $I$. Its carriers, of charge $q$ and density $n$, drift
at velocity $u$, and a field $B$ across the slab pushes them sideways with
Lesson 28's force $q\mathbf{u}\times\mathbf{B}$. The figure draws $B$ in teal,
up through the slab's face, and a positive carrier curving toward the near
edge. The carriers pile up on one edge until the electric field $E_H$ of the
piled-up charge pushes back just as hard, which gives the first line. Across
the width that field makes the Hall voltage $V_H = uBw$, in purple. Lesson
27's $J = \rho_v u = nqu$, times the slab's cross section $wt$, gives the bias
current, and solving it for $u$ gives the last line: the Hall voltage is
proportional to $B$. The chip amplifies it and adds an offset, so its output
is $V_q + SB$, with $V_q \approx 2.5\ \text{V}$ and a sensitivity $S$ of
about $14\ \text{mV/mT}$ for the SS49E or $50\ \text{mV/mT}$ for the A1324.
It responds only to the component of $\mathbf{B}$ through its face.
::::

::::{frame} The Coil You Wind
:class: big-figure

:::{present}
<img src="../../viz/img/L32-setup.svg"
     alt="Side view of a coil of N turns wound on the end of a tube of radius a, with two leads carrying the current I to and from the supply. A Hall sensor on the coil's axis, a distance z away, slides along a ruler marked in centimeters. The axial field B sub z points along the axis"
     style="max-width: 640px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} You wind 100 turns of magnet wire on a tube about 4 cm across, and slide the sensor along the coil's axis.
:::
:::{step} Set the supply's current limit to $1.0\ \text{A}$ first, and turn the current on only while you read. The coil warms within minutes.
:::
:::{step} At each position you read the sensor with the coil off, then on. The difference is the coil's field.
:class: result
$$\class{q2}{B_z} = \frac{V_\text{on} - V_\text{off}}{S}$$
:::
:::{takeaway}
The offset $V_q$ and Earth's field, about $0.05\ \text{mT}$, are the same in both readings, so the difference is the coil's field alone.
:::

Each team winds 100 turns of 26 AWG magnet wire on a tube about 4 cm across,
in a band about 1 cm wide, and slides the sensor along the coil's axis on a
ruler. At each position you read the sensor with the coil off, then on. The
offset $V_q$ and Earth's field, about $0.05\ \text{mT}$, are the same in both
readings, so the difference is the coil's field alone. The coil raises an
SS49E's output by a few tens of millivolts at the center and by a few
millivolts at $z = 4\ \text{cm}$, still well above a millivolt meter's
$0.1\ \text{mV}$ step; the pre-lab asks for your sensor's number. Part A's
Biot-Savart sum, with your coil's measured radius, gives the curve to compare
against. The coil warms while it carries current, so the supply's current
limit and the time the current is on both matter; Heat and Safety, below,
has the rules.
::::

::::{frame} Heat and Safety
:class: read-only

:::{present}
At $1.0\ \text{A}$ the coil dissipates a couple of watts and warms within minutes.

- Set the current limit to $1.0\ \text{A}$ before you connect the coil.
- Keep the current on only while you read.
- Turn the supply off if the coil is too warm to hold.
- Sand the enamel off each end.
:::

The coil's resistance comes from its wire: the length is the number of turns
times the circumference, and 26 AWG copper has $0.134\ \Omega$ per meter. The
pre-lab asks for the resistance and for the power at $1.0\ \text{A}$. The
power is a couple of watts, which a small bundle of wire cannot shed quickly,
so the coil warms within a few minutes. The coil needs only a volt or two
from the supply. Set the supply's current limit to $1.0\ \text{A}$ before you connect
the coil, turn the current on only while you take a reading, and turn the
supply off if the coil is too warm to hold. Magnet wire carries a coat of
enamel that does not conduct, so sand the last centimeter of each end to bare
copper before you connect it.
::::

::::{frame} Pre-Lab: Predictions
:::{present}
A flat coil of $N = 100$ turns and radius $a = 2.0\ \text{cm}$ carries $I = 1.0\ \text{A}$. Predict $B$ on its axis at $z = 0$, $2.0\ \text{cm}$, and $4.0\ \text{cm}$.

<img src="../../viz/img/L32-prelab.svg"
     alt="The coil seen edge-on, with its current out of the page at the top and into the page at the bottom, its radius a, and three points marked on its axis at z equals 0, 2 centimeters, and 4 centimeters"
     style="max-width: 760px; width: 100%; display: block; margin: 0 auto;">
:::

Work the predictions before the lab period. The coil's 100 turns sit close
together, so on its axis they act like a single loop carrying $NI$.
Lesson 28's on-axis field, multiplied by $N$ and by $\mu_0$ to give $B$, is

$$B(z) = \frac{\mu_0 N I a^2}{2\left(a^2 + z^2\right)^{3/2}}$$

As a model, take a different coil: $N = 50$ turns of radius
$a = 3.0\ \text{cm}$ carrying $I = 2.0\ \text{A}$. At its center,

$$B(0) = \frac{\mu_0 N I}{2a} = \frac{(4\pi\times10^{-7})(50)(2.0)}{2(0.030)} = 2.09\ \text{mT},$$

and at $z = 4.0\ \text{cm}$ the factor $a^2/(a^2 + z^2)$ is $9/25$, so the
field is $(9/25)^{3/2} = 0.216$ of its center value, or $0.452\ \text{mT}$.

The notebook also asks for your sensor's change in voltage and for your
coil's resistance and power, and the model coil shows the method for each. An SS49E's output rises by
$14\ \text{mV}$ for each millitesla, so the model coil's center field raises
it by $14 \times 2.09 = 29\ \text{mV}$. The model coil's wire is
$N\ 2\pi a = 9.42\ \text{m}$ long, so in 26 AWG magnet wire, at
$0.134\ \Omega$ per meter, its resistance is $1.26\ \Omega$. At
$2.0\ \text{A}$ it dissipates $I^2 R = 5.1\ \text{W}$.
::::

::::{frame} Where Measurement and Prediction Differ
:class: read-only

:::{present}
- The Hall element sits inside the package, not at the face you set on the ruler.
- 100 turns make a band with a range of radii.
- The notebook fits both dimensions from your data.
:::

Two dimensions are hard to know to better than a couple of millimeters. The
sensing element is inside the package, so its distance from the coil is not
the one you read on the ruler. The turns stack in layers on the tube, in a
band about 1 cm wide, so the coil has a range of radii and the mean radius you
measured carries an error of its own. Before you look at the fit, decide which
way each error moves the predicted curve near the coil and far from it,
because Question B asks where your data sit against the prediction. The
notebook tries a range of sensor offsets and coil radii and reports the pair
that fits your data best; you judge whether the pair is physically reasonable
for your sensor and coil.
::::

::::{frame} Teams and the Report
:class: read-only

Work in a team of two or three, and submit one report per team.

- Open the notebook in Colab (link below), choose **File**, then **Save a copy
  in Drive**, and share the copy with your teammates. Or download it and run
  it locally with Python 3, NumPy, and Matplotlib.
- Run the cells in order. A cell marked `TODO` is yours to finish; the rest are
  given. Answer every **Answer** cell.
- Before you submit, choose **Runtime**, then **Run all**, so every output is
  current. Put every member's name and a Documentation line in the first
  cell.
- Export to PDF and upload it to Gradescope as one team submission, adding
  every member.
- For Part B: about 13 m of 26 AWG magnet wire, a tube about 4 cm in diameter,
  sandpaper, tape, the bench DC supply, two digital multimeters, a linear Hall
  sensor (SS49E or A1324) with a 5 V supply, and a ruler. For the optional
  solenoid, about 25 m more wire.
::::

::::{frame} Lab Notebook
:class: read-only doc-links

- <a class="doc-link" href="https://colab.research.google.com/github/livethisdream/ece343/blob/main/book/extras/labs/ECE343_Lab_L32_Magnetostatics.ipynb" target="_blank" rel="noopener">Open the Magnetostatics Lab notebook in Google Colab</a>
- <a class="doc-link" href="../../labs/ECE343_Lab_L32_Magnetostatics.ipynb" download>Download the notebook (.ipynb)</a>

:::{depth}
The notebook is the lab packet and the turn-in document. It holds the
instructions, the code you finish, the data you record, and the questions you
answer. Colab runs it in the browser with nothing to install; a local copy
needs Python 3 with NumPy and Matplotlib. Work the pre-lab predictions before
the period.
:::
::::

::::{frame} What's Next
:::{present}
- **Lesson 33**: a changing magnetic flux drives a voltage around a loop: Faraday's law.
- **Module 4**: the static laws become Maxwell's equations.
:::

Everything in Module 3 held still: steady currents and the fields they make.
Lesson 33 lets the field change in time. A changing flux through the coil you
wound today would drive a voltage around it, which is Faraday's law, and a
changing electric field acts as a current in Ampere's law. With those two
changes, the four static laws of Modules 2 and 3 become Maxwell's equations,
and the fields can travel as a wave.
::::
