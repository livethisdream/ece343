---
frame_view: true
---

# L2 - Fields, Parameters, and Field Quantities

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Fields, Parameters, and Field Quantities</h1>

<div class="title-rule"></div>

Today we set up the language of fields and phasors that the rest of the course uses.

Module 1: Foundations · Lesson 2

<div class="title-hero"><img src="../../viz/img/L02-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '2'">
  <li>I can recall the definition of scalar fields, vector fields, phasors, and Euler's identity.</li>
  <li>I can explain the basic terms and quantities used to describe electromagnetic fields.</li>
</ol>

:::{depth}
Lesson 1 wrote down Maxwell's equations in terms of four fields and said that
circuit theory is their small-circuit limit. Before we can use either, we need a
common language. Today we define what a field is, describe a traveling wave
mathematically, and develop **phasors**, which represent a sinusoid of known
frequency with a single complex number and turn derivatives in time into
multiplication. Then we define the four field quantities in Maxwell's equations,
their units, and the three material properties that connect them. Every later
lesson uses these definitions.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 1: Maxwell's equations**, in four fields:

$$\begin{aligned} \nabla \times \mathbf{E} &= -\frac{\partial \mathbf{B}}{\partial t} \\ \nabla \times \mathbf{H} &= \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t} \end{aligned}$$

**The wavelength**: $\lambda = c/f$ in free space.
:::

Lesson 1 introduced Maxwell's equations, which relate the electric field
$\mathbf{E}$, the electric flux density $\mathbf{D}$, the magnetic field
$\mathbf{H}$, the magnetic flux density $\mathbf{B}$, and the current density
$\mathbf{J}$. It also showed that the wavelength sets the scale at which
electromagnetic effects appear. Today we define each of those quantities
carefully, starting with what it means for a quantity to be a field.
::::

::::{frame} Four Ideas Set Up the Course
:class: figure-first

:::{present}
<img src="../../viz/img/L02-four-ideas.svg"
     alt="Four small pictures in a row: arrows at a grid of points, for a field; a pulse and the same pulse moved to the right, for a wave; an arrow at an angle in the complex plane, for a phasor; and a block of material marked epsilon, mu, and sigma"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **field** gives the value of a quantity at every point in space.
:::
:::{step} A **wave** is a field that moves and carries energy.
:::
:::{step} A **phasor** represents a sinusoid with one complex number.
:::
:::{step} Three **material properties** connect the four field quantities in Maxwell's equations.
:::

The lesson develops these four ideas in order, and each one uses the one before
it. A wave is a field that changes in time, the waves in this course are
sinusoids, and a phasor is the compact way to write a sinusoid. The field
quantities and material properties at the end are what the waves are made of.
The figure draws one picture for each idea, in the order the lesson takes them.
::::

::::{frame} A Field Has a Value at Every Point
:class: compare

:::{step} A **scalar field** has a magnitude at every point, such as the potential $V$ around two charges.
<img src="../../viz/img/L02-field-scalar.svg"
     alt="The potential of two charges, positive at left and negative at right, as a map in shades of blue: darkest near the positive charge and lightest near the negative, with equipotential lines around each">
:::
:::{step} A **vector field** has a magnitude and a direction at every point, such as the electric field $\mathbf{E}$ of the same charges.
<img src="../../viz/img/L02-field-vector.svg"
     alt="The electric field of the same two charges as an arrow at each point of a grid: the arrows point away from the positive charge and toward the negative one">
:::
:::{takeaway}
A **field** is the value of a quantity at every point in space, and at every instant. Both panels describe the same two charges.
:::

A **field** is the continuum of values of a quantity as a function of position
and time. A **scalar field** assigns a single number to each point: the
temperature in a room, the air pressure over a wing, or the electric potential
$V$ near a pair of charges, shown in the first figure as a map that is darker
where the potential is higher. A **vector field**
assigns a magnitude and a direction to each point: the wind velocity over an
airfield, or the electric field $\mathbf{E}$ of the same two charges, shown in
the second figure as arrows. The two fields describe the same physical
situation. Module 2 shows that the electric field points in the direction in
which the potential decreases fastest, which you can see by comparing the two
figures.
::::

::::{frame} A Wave Keeps Its Shape and Moves
:class: figure-first

:::{present}
<img src="../../viz/img/L02-traveling-pulse.svg"
     alt="A pulse f of x, and the same pulse a time delta t later, shifted to the right by v delta t"
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A **wave** is a time-varying field that exists after its source stops, so it can carry energy.
:::
:::{step} A shape $f(x)$ that moves at speed $v$ has shifted by $\class{q1}{v\Delta t}$ after a time $\Delta t$.
$$f(x) \to f(x - \class{q1}{v\Delta t})$$
:::
:::{step} Any function of $x - vt$ moves in $+x$ at speed $v$.
:class: result
$$f(x - vt)$$
:::

A **wave** is a time-varying field that continues to exist in the absence of the
source that created it, and is therefore able to transport energy. To describe
one, start with any shape $f(x)$ at time $t$. A time $\Delta t$ later, the same
shape has moved a distance $v\Delta t$ in the $+x$ direction, so
$f(x - v\Delta t)$ describes it: the value that was at $x$ is now at $x + v\Delta t$. A
feature that sat at $x = a$ now sits where $x - v\Delta t = a$, which is
$x = a + v\Delta t$. In general, any function of $x - vt$ is a wave moving in
$+x$ at speed $v$, and any function of $x + vt$ moves in $-x$.
::::

::::{frame} A Sinusoidal Wave Repeats in Time and in Space
:::{present}
<img src="../../viz/img/L02-sinusoid.svg"
     alt="A sinusoidal wave plotted against time at one position, with one period T marked between two crests, and against position at one instant, with one wavelength lambda marked between two crests"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The wave is a cosine in both time and position.
$$y(x,t) = A\cos\left(\omega t - \beta x + \phi\right)$$
:::
:::{step} The argument changes by $2\pi$ in one period $\class{q1}{T}$, which sets the **angular frequency**, in rad/s.
$$\omega = \frac{2\pi}{\class{q1}{T}} = 2\pi f$$
:::
:::{step} It changes by $2\pi$ in one wavelength $\class{q2}{\lambda}$, which sets the **phase constant**, in rad/m.
$$\beta = \frac{2\pi}{\class{q2}{\lambda}}$$
:::
:::{step} We factor out $\omega$, and the wave is a function of $t - x/v_p$.
:class: result
$$y(x,t) = A\cos\left[\omega\left(t - \frac{x}{v_p}\right) + \phi\right], \qquad v_p = \frac{\omega}{\beta} = f\lambda$$
:::

The waves in this course are sinusoids. The argument of the cosine changes by
$2\pi$ over one period in time, so $\omega = 2\pi f$, and by $2\pi$ over one
wavelength in space, so $\beta = 2\pi/\lambda$. Factoring $\omega$ out of the
argument writes it as a function of $t - x/v_p$, with $v_p = \omega/\beta$, and
$\omega(t - x/v_p) = -\beta(x - v_p t)$ is a function of $x - v_p t$. So by the
previous frame, it is a wave moving in $+x$ at the **phase velocity** $v_p$. Substituting the two
definitions gives $v_p = (2\pi f)(\lambda/2\pi) = f\lambda$, which is the
relation $\lambda = v_p/f$. Lesson 5 derives the same result for a transmission
line by following a crest.
::::

::::{frame} Euler's Identity Links Exponentials to Sinusoids
:::{present}
<img src="../../viz/img/L02-unit-circle.svg"
     alt="The complex number e to the j theta as an arrow from the origin to the unit circle at angle theta. A horizontal leg of length cosine theta along the real axis and a vertical leg j sine theta reach the same point. The top of the circle is the point j."
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The complex number $e^{j\theta}$ is a point on the unit circle at angle $\theta$ from the real axis.
$$\left\vert e^{j\theta} \right\vert = 1$$
:::
:::{step} We reach the point by going $\class{q1}{\cos\theta}$ along the real axis, then $\class{q2}{\sin\theta}$ in the $\class{q2}{j}$ direction.
:class: result
$$e^{j\theta} = \class{q1}{\cos\theta} + \class{q2}{j\sin\theta}$$
:::
:::{step} At $\theta = 90^\circ$ the point is $j$, so multiplying by $j$ turns a complex number $90^\circ$ counterclockwise.
$$e^{j90^\circ} = j$$
:::

**Euler's identity** connects the complex exponential to the sinusoids. It is a
result from calculus, and we use it here without proof. The complex number
$e^{j\theta}$ has magnitude 1, so it is a point on the unit circle in the
complex plane, at angle $\theta$ from the real axis. In the figure, the purple leg
is the real part, $\cos\theta$, and the teal leg is the imaginary part,
$j\sin\theta$; together they reach the same point as the arrow.
As $\theta$ increases, the point moves counterclockwise around the circle. At
$\theta = 90^\circ$ it reaches $j$, which is why multiplying a complex number
by $j$ rotates it $90^\circ$ counterclockwise.
::::

::::{frame} Two More Forms of Euler's Identity
:class: compare

:::{step} The cosine is half the $\class{q1}{\text{sum}}$ of $e^{j\theta}$ and its mirror image, $e^{-j\theta}$.
<img src="../../viz/img/L02-conjugates.svg"
     alt="The complex numbers e to the j theta and e to the minus j theta as arrows to the unit circle, mirror images across the real axis, and their sum, an arrow of length two cosine theta along the real axis">

$$\cos\theta = \frac{\class{q1}{e^{j\theta} + e^{-j\theta}}}{2}$$
:::
:::{step} The sine is their $\class{q2}{\text{difference}}$, divided by $2j$.
<img src="../../viz/img/L02-conjugates-diff.svg"
     alt="The complex number e to the j theta and the negative of e to the minus j theta as arrows to the unit circle, mirror images across the imaginary axis, and their sum, an arrow of length two sine theta along the imaginary axis">

$$\sin\theta = \frac{\class{q2}{e^{j\theta} - e^{-j\theta}}}{2j}$$
:::
:::{takeaway}
The cosine is the real part of a point on the unit circle, $\cos\theta = \text{Re}\left[e^{j\theta}\right]$, which is the idea behind phasors.
:::

We can turn Euler's identity around to write a cosine or a sine in terms of
exponentials. The first figure shows why the first form works: $e^{-j\theta}$
is the mirror image of $e^{j\theta}$ across the real axis, so their imaginary
parts cancel when we add them, and the sum is the real number $2\cos\theta$.
The second figure subtracts instead, by adding $-e^{-j\theta}$: the real parts
cancel, and the difference is the imaginary number $j2\sin\theta$.
You derive both forms in the first practice problem. The first one also says
that $\cos\theta = \text{Re}\left[e^{j\theta}\right]$, the real part of a
point on the unit circle, which is the idea behind phasors.
::::

::::{frame} A Phasor Is the Amplitude and Phase in One Number
:::{present}
<img src="../../viz/img/L02-phasor.svg"
     alt="A phasor drawn in the complex plane as an arrow of length A at angle phi from the real axis; its projection on the real axis is A cosine phi, the value of the sinusoid at time zero"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A sinusoid at a known frequency has an amplitude $\class{q1}{A}$ and a phase $\class{q2}{\phi}$.
$$v(t) = \class{q1}{A}\cos\left(\omega t + \class{q2}{\phi}\right)$$
:::
:::{step} By Euler's identity, the cosine is the real part of an exponential.
$$v(t) = \text{Re}\left[A e^{j(\omega t + \phi)}\right]$$
:::
:::{step} We separate the factor that does not depend on time.
$$v(t) = \text{Re}\left[\left(A e^{j\phi}\right) e^{j\omega t}\right]$$
:::
:::{step} That factor is the **phasor** $\widetilde{V}$.
:class: result
$$\widetilde{V} = \class{q1}{A} e^{j\class{q2}{\phi}} = \class{q1}{A}\angle\class{q2}{\phi}, \qquad v(t) = \text{Re}\left[\widetilde{V} e^{j\omega t}\right]$$
:::

A sinusoid at a known frequency has only two things to specify: its amplitude
$A$ and its phase $\phi$. By Euler's identity, the cosine is the real part of a
complex exponential. The exponent splits into a part that does not depend on
time, $j\phi$, and a part that does, $j\omega t$. The time-independent factor
$A e^{j\phi}$ is the **phasor** $\widetilde{V}$: a single complex number whose
magnitude is the amplitude and whose angle is the phase. Every voltage and
current in a circuit driven at one frequency shares the same factor
$e^{j\omega t}$, so we can work with the phasors alone and restore the time
dependence at the end.
::::

::::{frame} A Phasor Is the Rotating Arrow at t = 0
:class: viz-frame

:::{present}
<iframe src="../../viz/phasor-rotation.html"
        width="100%" height="430"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A rotating phasor in the complex plane and the sinusoid traced by its real part"
        data-autosize>
</iframe>
:::

The left panel shows the complex number $\widetilde{V} e^{j\omega t}$. Its
length is the amplitude $A$, and it rotates counterclockwise at $\omega$
radians per second; the faint arrow is the phasor $\widetilde{V}$ itself, its
position at $t = 0$. The purple dot on the real axis is its real part, which is
the voltage $v(t)$ at this instant, and the same value appears as the purple dot
on the sinusoid at right. Change $\phi$ and the whole sinusoid shifts in time;
change $A$ and it grows or shrinks. A phasor is a snapshot of the rotating arrow
at $t = 0$, and that snapshot is enough to rebuild the whole signal.
::::

::::{frame} A Derivative in Time Becomes Multiplication by jω
:class: chain

:::{step} The phasor does not depend on time, so the derivative acts only on $e^{j\omega t}$.
$$\frac{dv}{dt} = \frac{d}{dt}\text{Re}\left[\widetilde{V} e^{j\omega t}\right] = \text{Re}\left[\widetilde{V} \frac{d}{dt} e^{j\omega t}\right]$$
:::
:::{step} Differentiating the exponential brings down a factor of $j\omega$.
$$\frac{dv}{dt} = \text{Re}\left[j\omega\widetilde{V} e^{j\omega t}\right]$$
:::
:::{step} The phasor of $dv/dt$ is $j\omega$ times the phasor of $v$.
:class: result
$$\frac{dv}{dt} \ \longrightarrow\ j\omega\widetilde{V}$$
:::
:::{takeaway}
The same rule gives an inductor the impedance $j\omega L$ and a capacitor the impedance $1/j\omega C$.
:::

Because $\widetilde{V}$ does not depend on time, differentiating the signal
differentiates only $e^{j\omega t}$, which brings down a factor of $j\omega$.
So the phasor of the derivative is $j\omega$ times the phasor. This is the same
rule that gives a capacitor the impedance $1/j\omega C$ and an inductor
$j\omega L$ in circuit analysis. Lesson 4 uses it to turn the time derivatives
in the transmission line equations into multiplications, which reduces partial
differential equations to ordinary ones.
::::

::::{frame} Worked Example: Adding Two Sinusoids
:::{present}
<img src="../../viz/img/L02-phasor-sum.svg"
     alt="The phasors 3 and minus j 4 added head to tail in the complex plane; their sum has length 5 at an angle of minus 53.1 degrees"
     style="max-width: 400px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We write the sine as a cosine, so both terms have the same form.
$$v(t) = 3\cos\omega t + 4\sin\omega t = 3\cos\omega t + 4\cos\left(\omega t - 90^\circ\right)$$
:::
:::{step} We add the two phasors as complex numbers.
$$\widetilde{V} = 3 + 4\angle{-90^\circ} = 3 - j4$$
:::
:::{step} We convert the sum to polar form.
$$\widetilde{V} = \sqrt{3^2 + 4^2}\ \angle \tan^{-1}\left(\frac{-4}{3}\right) = \class{q1}{5\angle{-53.1^\circ}}$$
:::
:::{step} The sum is one cosine at the same frequency.
:class: result
$$v(t) = 5\cos\left(\omega t - 53.1^\circ\right)$$
:::

:::{admonition} Worked example — the sum of a cosine and a sine
:class: tip
Two signals at the same frequency add to a third at that frequency, and phasors
find it without trigonometric identities. First we write the sine as a cosine,
using $\sin\omega t = \cos(\omega t - 90^\circ)$, so both terms have the form
$A\cos(\omega t + \phi)$. Their phasors are $3\angle 0^\circ = 3$ and
$4\angle{-90^\circ} = -j4$. Adding complex numbers adds their real and imaginary
parts, so $\widetilde{V} = 3 - j4$. In polar form, the magnitude is
$\sqrt{3^2 + 4^2} = 5$ and the angle is $\tan^{-1}(-4/3) = -53.1^\circ$, so the
sum is a cosine of amplitude 5 that lags $\cos\omega t$ by $53.1^\circ$.
:::
::::

::::{frame} Example Problem: A Wave on a Cable
:::{present}
A $150$ MHz wave of amplitude $2$ V travels in $+x$ at $2 \times 10^8$ m/s. Its phase at $x = 0$, $t = 0$ is $60^\circ$.

- Write $v(x,t)$.
- Find its phasor at $x = 0$ and at $x = 0.5$ m.
:::

:::{admonition} Example problem — solution
:class: tip
A wave that travels in $+x$ has the form $A\cos(\omega t - \beta x + \phi)$, so
we need $\omega$ and $\beta$. The angular frequency is

$$\omega = 2\pi f = 2\pi \times 150 \times 10^6 = 9.42 \times 10^8\ \text{rad/s}$$

We find the wavelength from $v_p = f\lambda$, and the phase constant from the
wavelength:

$$\begin{aligned} \lambda &= \frac{v_p}{f} = \frac{2 \times 10^8}{150 \times 10^6} = 1.33\ \text{m} \\ \beta &= \frac{2\pi}{\lambda} = \frac{2\pi}{1.33} = 4.71\ \text{rad/m} \end{aligned}$$

With $A = 2$ V and $\phi = 60^\circ$, the wave is

$$v(x,t) = 2\cos\left(9.42 \times 10^8\ t - 4.71\ x + 60^\circ\right)\ \text{V}$$

At a fixed position the wave is a sinusoid in time. Its phase is every term in
the argument that does not depend on $t$:

$$\phi_x = 60^\circ - \beta x$$

At $x = 0$ the phase is $60^\circ$, so the phasor is

$$\widetilde{V} = 2\angle 60^\circ = 2\cos 60^\circ + j2\sin 60^\circ = 1.00 + j1.73\ \text{V}$$

At $x = 0.5$ m, $\beta x = 4.71 \times 0.5 = 2.36$ rad, which is $135^\circ$.
The phase is $60^\circ - 135^\circ = -75^\circ$, so the phasor is

$$\widetilde{V} = 2\angle{-75^\circ} = 2\cos 75^\circ - j2\sin 75^\circ = 0.52 - j1.93\ \text{V}$$

The amplitude is the same at both points. The phase lags by $135^\circ$ at
$x = 0.5$ m because that point is $3/8$ of a wavelength farther along the
cable:

$$\frac{0.5}{1.33} \times 360^\circ = 135^\circ$$
:::
::::

::::{frame} E Is the Force on a Unit Charge
:::{present}
<img src="../../viz/img/L02-e-force.svg"
     alt="Two charged plates, positive above and negative below, with the electric field E pointing down between them through a dielectric of permittivity epsilon; a positive test charge q between the plates feels a downward force F equal to q E"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **electric field intensity** $\mathbf{E}$ is the force on a unit charge, in V/m.
$$\class{q1}{\mathbf{F}} = q\mathbf{E}$$
:::
:::{step} The **electric flux density** $\mathbf{D}$ describes the same field by the charge that produces it, in C/m².
$$\mathbf{D} = \epsilon\mathbf{E}$$
:::
:::{step} The **permittivity** $\epsilon$ is the response of the material to an electric field.
$$\epsilon = \epsilon_r\epsilon_0, \qquad \epsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$$
:::

The **electric field intensity** $\mathbf{E}$ is the force per unit charge that
a small test charge feels, so a charge $q$ in the field feels the force
$q\mathbf{E}$. Its units are newtons per coulomb, which equal volts per meter.
The **electric flux density** $\mathbf{D}$ describes the same field in terms of
the charge that produces it, in coulombs per square meter. The **permittivity**
$\epsilon$ of the material relates the two, and it describes how the
material responds to an electric field. In free space $\epsilon = \epsilon_0$;
a material has a **relative permittivity** $\epsilon_r$, for example 2.25 for
the polyethylene in RG-58 cable. For a given charge, a larger $\epsilon$ means a
smaller $\mathbf{E}$, which is why a dielectric increases a capacitor's
capacitance.
::::

::::{frame} B Sets the Force on a Moving Charge
:::{present}
<img src="../../viz/img/L02-b-force.svg"
     alt="A positive charge q moving to the right with velocity v through a magnetic flux density B that points into the page; the force F equal to q v cross B points up, and the path of the charge curves upward"
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **magnetic flux density** $\mathbf{B}$ sets the force on a moving charge, in T.
$$\class{q1}{\mathbf{F}} = q\mathbf{v} \times \mathbf{B}$$
:::
:::{step} The **magnetic field intensity** $\mathbf{H}$ describes the same field by the current that produces it, in A/m.
$$\mathbf{B} = \mu\mathbf{H}$$
:::
:::{step} The **permeability** $\mu$ is the response of the material to a magnetic field.
$$\mu = \mu_r\mu_0, \qquad \mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$$
:::

A moving charge feels a magnetic force perpendicular to both its velocity and
the **magnetic flux density** $\mathbf{B}$, measured in teslas. The
**magnetic field intensity** $\mathbf{H}$ describes the same field in terms of
the current that produces it, in amperes per meter. The **permeability** $\mu$
relates the two, and it describes how the material responds to a magnetic
field. Most materials, including copper, air, and the dielectrics in cables,
have $\mu_r \approx 1$; ferromagnetic materials such as iron have $\mu_r$ in the
thousands, which is why transformer cores are made of them. The two free-space
constants together set the speed of light:
$c = 1/\sqrt{\mu_0\epsilon_0} = 3.00 \times 10^8$ m/s. We quote this result
here; Lesson 35 derives it from Maxwell's equations.
::::

::::{frame} In a Conductor, the Field Drives a Current
:class: figure-first

:::{present}
<img src="../../viz/img/L02-conductor.svg"
     alt="At left, a cylindrical conductor of conductivity sigma, with the electric field E along its length and the current density J flowing in the same direction. At right, a logarithmic axis of conductivity with three materials marked: polyethylene at 10 to the minus 15 siemens per meter, seawater at 4, and copper at 5.8 times 10 to the 7."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The **current density** $\mathbf{J}$ is the current through a unit area, in A/m².
:::
:::{step} In a conductor it is proportional to $\mathbf{E}$, and the **conductivity** $\sigma$, in S/m, is the constant.
$$\class{q1}{\mathbf{J}} = \sigma\mathbf{E}$$
:::
:::{step} From polyethylene to copper, conductivity spans more than twenty orders of magnitude.
:::

The **current density** $\mathbf{J}$ is the current per unit area flowing
through a surface, in amperes per square meter. In a conductor it is
proportional to the electric field, and the constant of proportionality is the
**conductivity** $\sigma$, in siemens per meter. This is Ohm's law at a point,
and Module 3 derives the circuit form $V = IR$ from it. Conductivity spans more
than twenty orders of magnitude, from copper, which carries current easily, to
polyethylene, which is an insulator. The axis in the figure is logarithmic, and
it marks three materials:

| Material | $\sigma$ (S/m) |
| :-- | :-- |
| copper | $5.8 \times 10^7$ |
| seawater | about 4 |
| polyethylene | about $10^{-15}$ |

The three material properties $\epsilon$,
$\mu$, and $\sigma$ describe everything a material does to an electromagnetic
field in this course.
::::

::::{frame} A Simple Material Has Constant ε, μ, and σ
:::{present}
| Property | $\epsilon$, $\mu$, $\sigma$ do not depend on |
| :-- | :-- |
| homogeneous | position |
| isotropic | the direction of the field |
| linear | the strength of the field |
| nondispersive | frequency |
:::
:::{takeaway}
This course assumes all four, which is accurate for air, copper, and the dielectrics in common cables.
:::

The relations $\mathbf{D} = \epsilon\mathbf{E}$, $\mathbf{B} = \mu\mathbf{H}$,
and $\mathbf{J} = \sigma\mathbf{E}$ are simple only when the material is simple.
A **homogeneous** material has the same properties everywhere. An **isotropic**
material responds the same way to a field in any direction, so $\epsilon$ is a
number rather than a matrix. A **linear** material responds in proportion to the
field, so doubling $\mathbf{E}$ doubles $\mathbf{D}$. A **nondispersive**
material has the same properties at every frequency. This course assumes all
four unless a problem says otherwise, which is accurate for air, copper, and the
dielectrics in common cables.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Number to remember |
| :-- | :-- | :-- |
| Scalar, vector field | A magnitude, or a magnitude and direction, at every point | $V$; $\mathbf{E}$, $\mathbf{H}$ |
| Wave | A function of $x - vt$ | moves in $+x$ at speed $v$ |
| Sinusoidal wave | $A\cos(\omega t - \beta x + \phi)$ | $\omega = 2\pi f$, $\beta = 2\pi/\lambda$, $v_p = f\lambda$ |
| Euler's identity | A point on the unit circle at angle $\theta$ | $e^{j\theta} = \cos\theta + j\sin\theta$ |
| Phasor | Amplitude and phase as one complex number | $v(t) = \text{Re}[\widetilde{V} e^{j\omega t}]$ |
| Time derivative | Multiplies the phasor by $j\omega$ | $\frac{dv}{dt} \to j\omega\widetilde{V}$ |
| $\mathbf{E}$, $\mathbf{D}$ | Electric field, flux density | V/m, C/m²; $\epsilon_0 = 8.854 \times 10^{-12}$ F/m |
| $\mathbf{H}$, $\mathbf{B}$ | Magnetic field, flux density | A/m, T; $\mu_0 = 4\pi \times 10^{-7}$ H/m |
| $\mathbf{J} = \sigma\mathbf{E}$ | Ohm's law at a point | copper: $5.8 \times 10^7$ S/m |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L02_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L02_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 3**: when the wavelength is short compared to a circuit, a pair of wires becomes a transmission line.
- **Lesson 4**: phasors turn the transmission line equations into a wave equation.
:::

Today we set up the vocabulary: fields, waves, phasors, and the four field
quantities with the three material properties that connect them. Lesson 3 uses
the wavelength to decide when a pair of wires stops behaving like an ideal
connection, and models it instead as a chain of small circuits with inductance
and capacitance per meter, which come from $\mu$ and $\epsilon$. Lesson 4 then
uses the phasor rule $d/dt \to j\omega$ to solve that model, and the solution is
a sinusoidal wave of exactly the form we wrote today.

Before Lesson 3, read sections 3.1 through 3.4 of Ellingson, *Electromagnetics*,
Vol. 1.
::::
