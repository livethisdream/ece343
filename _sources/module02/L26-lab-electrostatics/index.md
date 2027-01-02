---
frame_view: true
---

# L26 - Electrostatics Lab

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Electrostatics Lab</h1>

<div class="title-rule"></div>

Today you compute the fields of Module 2 on a grid in Python and check them against the results you derived by hand.

Module 2: Electrostatics · Lesson 26

<div class="title-hero"><img src="../../viz/img/L26-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '5'">
  <li>I can apply Coulomb's Law to use direct integration to calculate the electric field due to charge density in various geometries, including rectangular, cylindrical, and spherical coordinate systems.</li>
  <li>I can apply the integral and differential forms of Gauss's Law to calculate the electric field due to charge density in various geometries, including rectangular, cylindrical, and spherical coordinate systems.</li>
  <li>I can calculate the electric field from the scalar electric potential in a variety of geometries.</li>
  <li>I can apply the electric field boundary conditions to calculate electric fields on both sides of a material boundary.</li>
</ol>

:::{depth}
Lessons 18 through 25 derived fields, potentials, and capacitance with pencil
and paper, one symmetric geometry at a time. This lab hands the same physics
to a computer. In Part A you build fields from Coulomb's law by superposition
and test Gauss's law in both of its forms. In Part B you solve Laplace's
equation for the cross section of a coaxial cable and get its capacitance per
meter from the field. You check every computation against a result you can
work by hand, because a program that runs without an error can still be wrong.
The lab is a Python notebook, run in Google Colab or on your own machine, and
you work in a team of two or three.
:::
::::

::::{frame} Where We Were
:class: read-only

:::{present}
| Lesson | Result the lab checks |
| :-- | :-- |
| 18, 19 | $\mathbf{E}$ of point charges and of distributed charge |
| 20, 21 | Gauss's law, integral and point forms |
| 23 | Laplace's equation; $V(\rho)$ in a coax |
| 24, 25 | $\rho_s$ on a conductor; $C'$ of a coax |
:::

Each part of the lab reproduces a result from Module 2 numerically. Lessons 18
and 19 gave the field of point charges by superposition and of distributed
charge by direct integration; the lab's finite line is Lesson 18's. Lessons 20
and 21 gave Gauss's law in its integral and point forms. Lesson 23 derived
Laplace's equation and solved it for the coax. Lesson 24 put a conductor's
charge on its surface, and Lesson 25 turned the coax solution into the
capacitance per meter, the
$96.8\ \text{pF/m}$ that Lesson 6 quoted for RG-58.
::::

::::{frame} Superposition on a Grid
:::{present}
<img src="../../viz/img/L26-grid-sum.svg"
     alt="A row of six positive point charges on a grid of points. An arrow runs from one charge, q n, to one grid point, and the field E at that point points away from the row. Fainter arrows show the field at every other grid point."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 18's sum gives the field $\class{q2}{\mathbf{E}}$ at one point from every charge $q_n$.
$$\class{q2}{\mathbf{E}(\mathbf{r})} = \sum_n \frac{q_n}{4\pi\epsilon_0}\ \frac{\class{q1}{\mathbf{r} - \mathbf{r}_n}}{\vert\class{q1}{\mathbf{r} - \mathbf{r}_n}\vert^3}$$
:::
:::{step} NumPy applies each operation to the whole grid at once, so the code loops over the charges and never over the points.
:::
:::{step} A line of charge is many point charges in a row, each holding $\rho_\ell\ \Delta x$.
:::

The code evaluates Lesson 18's sum at every point of a $200 \times 200$ grid at
once. NumPy applies each arithmetic operation to a whole array, so the only
loop is over the charges, and the grid of forty thousand points takes about as
long as a single point would in a loop. Every charge sits in the $z = 0$
plane, and the code evaluates the field in that plane, where $E_z = 0$ by symmetry.
To model a line of charge, the code splits it into short pieces and puts a
point charge $\rho_\ell\ \Delta x$ at the center of each, which is the sum that
Lesson 18's integral is the limit of. The figure draws such a row: the purple
arrow is $\mathbf{r} - \mathbf{r}_n$ from one charge to one grid point, the
teal arrow is the field there, and the fainter arrows are the same sum at
every other point.
::::

::::{frame} A Hand Check for Every Field
:::{present}
The model, for $3\ \text{nC}$ at $0.5\ \text{m}$:

$$\vert\mathbf{E}\vert = \frac{q}{4\pi\epsilon_0 r^2} = \frac{(8.988 \times 10^9)(3 \times 10^{-9})}{(0.5)^2} = 108\ \text{V/m}$$

Questions A1 to A3 ask for the same check on the notebook's charge, dipole, and line.
:::

Every computation in Part A has a hand answer to compare with, and the
notebook asks for it in Questions A1 through A3. You can work all three before
the period. The model above is one line of Coulomb's law, for a charge and a
distance that are not the notebook's. Question A1 asks for the same line for
$1\ \text{nC}$ at $0.1\ \text{m}$. The dipole of Question A2 is
$+1\ \text{nC}$ at $(-0.1, 0)$ and $-1\ \text{nC}$ at $(0.1, 0)\ \text{m}$;
work its field at $(0, 0.3)\ \text{m}$, on the bisector, by superposition, as
in Lesson 18. The line of Question A3 is $0.8\ \text{m}$ long and carries
$\rho_\ell = 12.5\ \text{nC/m}$; use Lesson 18's finite-line result and its
infinite-line limit at $d = 0.1\ \text{m}$, and note how far apart they are.
::::

::::{frame} A Trap in Two Dimensions
:class: compare

:::{step} The grid lies in the plane $z = 0$, so the code can take derivatives along $x$ and $y$ only.
<img src="../../viz/img/L26-trap-plane.svg"
     alt="The grid seen from above, with a positive point charge at its center and the field pointing away from it. At one grid point, lines join it to its two neighbors along x and its two neighbors along y.">
:::
:::{step} In the plane $E_z = 0$, but the field tilts up above the plane and down below it.
<img src="../../viz/img/L26-trap-side.svg"
     alt="The same plane seen edge-on, with the z axis pointing up. The field at a point in the plane is horizontal, so E z is zero. At the point above it the field tilts up, so E z is positive, and at the point below it tilts down, so E z is negative.">
:::
:::{step} The divergence has three terms, and a grid in one plane takes only the first two.
:class: result
$$\nabla\cdot\mathbf{E} = \frac{\partial E_x}{\partial x} + \frac{\partial E_y}{\partial y} + \frac{\partial E_z}{\partial z}$$
:::
:::{takeaway}
Question A6 asks what the third term equals in the plane, and for which sources a grid in one plane misses nothing.
:::

The point form of Gauss's law says $\nabla\cdot\mathbf{E} = 0$ wherever there is
no charge. The tempting test is to take the divergence of a point charge's
field on the grid and look for zero. It does not come out zero. The grid lies
in one plane, so it can take derivatives along $x$ and $y$ but not across the
plane, and the divergence has a third term. In Question A6 you work out the
two-term sum by hand, find what the third term equals in the plane, and say
which sources a grid in one plane can test. The first figure shows the grid from above, with the two
differences the code can take at one point. The second shows the same plane
edge-on: the field at a point in the plane is horizontal, and it tilts up
above the plane and down below it.
::::

::::{frame} Line Charges Are 2D Fields
:class: read-only

:::{present}
$$\mathbf{E} = \frac{\rho_\ell}{2\pi\epsilon_0}\ \frac{\boldsymbol{\rho}}{\vert\boldsymbol{\rho}\vert^2}$$

The same field in every plane, so $\partial/\partial z = 0$, and

$$\oint \epsilon_0\ \mathbf{E}\cdot\hat{\mathbf{n}}\ d\ell = \rho_{\ell,\text{enc}}$$
:::

The two-term sum is the whole divergence only for a field that is the same in
every plane. An infinite line charge along $z$ has such a field, the one
Lesson 20 found with a cylindrical Gaussian surface. Nothing changes along
$z$, so the grid can test the point form. The integral
form becomes a statement per meter of length: the flux of
$\epsilon_0\mathbf{E}$ out through any closed contour in the plane equals the
line charge inside it. The notebook integrates around squares that enclose
one line, two lines of opposite charge, and none, and you explain each result
with Gauss's law.
::::

::::{frame} Laplace's Equation on a Grid
:class: math-under

:::{present}
<img src="../../viz/img/L26-relax.svg"
     alt="The cross section of a coaxial cable on a square grid of points. The inner conductor is at 1 volt and the outer conductor at 0 volts. Lines join one grid point between them to its four nearest neighbors."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We fix $V$ on the conductors of RG-58: $1\ \text{V}$ on the inner and $0\ \text{V}$ on the outer.
:::
:::{step} Lesson 23 showed that, with no charge between them, each point's potential is the average of its four neighbors.
$$V_{i,j} = \tfrac{1}{4}\left(\class{q1}{V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1}}\right)$$
:::
:::{step} The code starts from a guess and replaces every point with that average until nothing changes.
:::
:::{takeaway}
Lesson 23 showed that the conductors' potentials allow only one solution, so the values the grid settles to are the answer.
:::

Lesson 23 showed that in a charge-free region Laplace's equation makes each
point's potential the average of its neighbors, and that the solution is
unique once we fix the potential on the boundaries. Part B uses both facts.
The inner conductor of RG-58, of radius $a = 0.405\ \text{mm}$, is held at
$1\ \text{V}$, and the outer, of radius $b = 1.475\ \text{mm}$, at $0\ \text{V}$.
The code replaces every point between them with its neighbors' average, half
the grid at a time like the two colors of a checkerboard, and slightly
over-corrects each step so the guess settles in a few hundred sweeps. You then
compare the result with Lesson 23's $V(\rho)$. The figure draws the cross
section on a coarse grid, with one point joined to the four neighbors it is
the average of; the lab's grid is about ten times finer. A square grid cannot
follow a circle: the code assigns each grid point whole to a conductor or to
the space between them, so each conductor's edge on the grid is a staircase.
::::

::::{frame} Capacitance by Gauss's Law
:::{present}
<img src="../../viz/img/L26-gauss.svg"
     alt="The coaxial cross section with the field pointing radially from the inner conductor, which carries positive charge rho l per meter, to the outer. A dashed square contour surrounds the inner conductor, with one element of it and its outward normal marked."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The relaxed potential gives the field by finite differences.
$$\class{q2}{\mathbf{E}} = -\nabla V$$
:::
:::{step} The flux of $\epsilon\mathbf{E}$ out through a contour around the inner conductor is its charge per meter (Lesson 20).
$$\rho_\ell = \oint \epsilon\ \class{q2}{\mathbf{E}}\cdot\class{q1}{\hat{\mathbf{n}}\ d\ell}$$
:::
:::{step} We divide by the voltage between the conductors and compare with Lesson 25's $C'$ for a coax.
:class: result
$$C' = \frac{\rho_\ell}{V_0}$$
:::

The relaxed potential gives the field, $\mathbf{E} = -\nabla V$, by finite
differences. Lesson 24's boundary condition puts the charge on the inner
conductor's surface, and Gauss's law collects it: the flux of
$\epsilon\mathbf{E}$ out through any contour around the inner conductor is the
charge per meter, $\rho_\ell$. Dividing by the $1\ \text{V}$ between the
conductors gives $C'$, which you compare with Lesson 25's formula for
polyethylene, $\epsilon_r = 2.25$. You then run the boundary condition the
other way: from $\rho_\ell$ you find the surface charge density
$\rho_s = \epsilon E_n$ on the inner conductor and the field just outside
it, and compare that field with Lesson 23's at $\rho = a$. The two values of
$C'$ will not agree exactly, and the notebook asks you to find out why by
changing the grid.
::::

::::{frame} Checking a Computation
:class: read-only

:::{present}
- Test against a case you can work by hand.
- Change the grid and watch the answer move.
- A program that runs without an error can still answer the wrong question.
:::

The habits this lab practices carry into every simulation you will run. A
computed field earns trust only after it reproduces a result you know, which
is why each part starts with one. A grid answer carries a grid error, and the
only way to see its size is to refine the grid and watch how the answer
changes, which also tells you what the error comes from. The divergence trap is
the third habit: the code ran, the plot looked plausible, and it was answering
a question about a different field.
::::

::::{frame} Part C: Measuring C′ on the Bench
:class: read-only

:::{present}
For $\beta\ell \ll 1$, an open line is a capacitor:

$$Z_\text{in} = -jZ_0\cot\beta\ell \approx \frac{1}{j\omega C'\ell}$$

Two lengths cancel the connectors: $C' = \dfrac{C_2 - C_1}{\ell_2 - \ell_1}$
:::

If your instructor assigns Part C, you measure $C'$ with the NanoVNA of
Lessons 15 and 16. Lesson 7 gave the input impedance of an open-circuited
line; when the line is a small fraction of a wavelength, $\cot\beta\ell
\approx 1/\beta\ell$ and the line looks like its total capacitance
$C'\ell$. At 2 MHz a 2 m cable is $0.02\lambda$ long, close enough that the
error is under 1%. You read the reactance of two open-ended cables of
different length, and the difference removes the adapter's few picofarads,
which add equally to both. If Part C is not assigned, leave its two readings
at zero in the notebook; the cell prints a note and computes nothing.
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
- For Part C, if assigned: the NanoVNA with its SMA calibration standards, the
  SMA-to-BNC adapter, and two RG-58 cables of different length.
::::

::::{frame} Lab Notebook
:class: read-only doc-links

- <a class="doc-link" href="https://colab.research.google.com/github/livethisdream/ece343/blob/main/book/extras/labs/ECE343_Lab_L26_Electrostatics.ipynb" target="_blank" rel="noopener">Open the Electrostatics Lab notebook in Google Colab</a>
- <a class="doc-link" href="../../labs/ECE343_Lab_L26_Electrostatics.ipynb" download>Download the notebook (.ipynb)</a>

:::{depth}
The notebook is the lab packet and the turn-in document. It holds the
instructions, the code you finish, and the questions you answer. Colab runs it
in the browser with nothing to install; a local copy needs Python 3 with NumPy
and Matplotlib. Questions A1 through A3 ask for hand answers, which you can
work before the period.
:::
::::

::::{frame} What's Next
:::{present}
- **Lesson 27**: charges in motion: current density, conductivity, and resistance.
- **Module 3**: magnetostatics, where Ampere's law gives the coax its $L'$.
:::

Module 2 kept every charge still. Module 3 lets charge move. Lesson 27 starts
with steady current in conductors, and the rest of the module finds the
magnetic field that current makes. That field completes the coax: Lesson 25
derived $C'$, and Ampere's law will derive the $L'$ that Lesson 6 also quoted,
so that $Z_0 = \sqrt{L'/C'}$ is derived from start to finish.
::::
