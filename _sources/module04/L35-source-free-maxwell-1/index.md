---
frame_view: true
---

# L35 - Maxwell's Equations in a Lossless, Source-Free Region I

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Maxwell's Equations in a Lossless, Source-Free Region I</h1>

<div class="title-rule"></div>

Today we write Maxwell's equations with phasors and turn them into one wave equation for each field.

Module 4: Dynamic Fields · Lesson 35

<div class="title-hero"><img src="../../viz/img/L35-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '9'">
  <li>I understand the process of decoupling and finding solutions for Maxwell's equations for dynamic fields.</li>
</ol>

:::{depth}
Lesson 34 collected Maxwell's equations for fields that change in time. Two of
them link the electric and magnetic fields to each other: a changing magnetic
field produces an electric field, and a changing electric field produces a
magnetic field. Today we follow the same path Lesson 4 took on the
transmission line. We write the equations with phasors, which turns every time
derivative into a factor of $j\omega$, and then we **decouple** them into one
equation for $\widetilde{\mathbf{E}}$ alone and one for
$\widetilde{\mathbf{H}}$ alone. The result is the **Helmholtz equation**, the
wave equation for fields. The objective has two halves, and today covers the
first, the decoupling. Lesson 36 covers the second: it solves the Helmholtz
equation and then adds loss.
:::
::::

::::{frame} Where We Were
:::{present}
**Lesson 34:** Maxwell's equations in point form:

$$\begin{aligned} \nabla\cdot\mathbf{D} &= \rho_v & \nabla\times\mathbf{E} &= -\frac{\partial\mathbf{B}}{\partial t} \\ \nabla\cdot\mathbf{B} &= 0 & \nabla\times\mathbf{H} &= \mathbf{J} + \frac{\partial\mathbf{D}}{\partial t} \end{aligned}$$
:::

The two divergence equations are Gauss's law from Lesson 21 and Gauss's law for
magnetism from Lesson 28. They hold unchanged when the fields vary in time. The
two curl equations are where time enters. Faraday's law, from Lesson 33, says
that a changing magnetic field creates an electric field that curls around it.
The Ampere–Maxwell law, Lesson 29's Ampere's law with Lesson 33's displacement
current $\partial\mathbf{D}/\partial t$ added, says that a changing electric
field creates a magnetic field that curls around it, just as a current does. In
a simple medium, $\mathbf{D} = \epsilon\mathbf{E}$, $\mathbf{B} = \mu\mathbf{H}$,
and $\mathbf{J} = \sigma\mathbf{E}$, with $\epsilon$, $\mu$, and $\sigma$
constant, as in Lesson 2.
::::

::::{frame} Vector Phasors
:class: math-under

:::{present}
<img src="../../viz/img/L35-components.svg"
     alt="Two components of the electric field at one point against time over two periods. Both are cosines of the same period. The x component is larger, and the y component is smaller and reaches its peak later."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Every source varies sinusoidally at one frequency $\omega$, so each component of $\mathbf{E}$ is a cosine at $\omega$.
:::
:::{step} Each component has its own amplitude and phase, which Lesson 2 wrote as one complex number, its phasor.
:::
:::{step} The **vector phasor** collects the three component phasors.
$$\widetilde{\mathbf{E}}(\mathbf{r}) = \hat{\mathbf{x}}\ \widetilde{E}_x + \hat{\mathbf{y}}\ \widetilde{E}_y + \hat{\mathbf{z}}\ \widetilde{E}_z$$
:::
:::{step} We multiply by $e^{j\omega t}$ and take the real part to recover the field at any instant.
:class: result
$$\mathbf{E}(\mathbf{r},t) = \text{Re}\left[\widetilde{\mathbf{E}}(\mathbf{r})\ e^{j\omega t}\right]$$
:::

We now assume that every source in the problem varies sinusoidally at one
angular frequency $\omega$, as Lesson 2 assumed for voltages and currents.
Every field then varies sinusoidally at the same frequency, so each component
of $\mathbf{E}$ is a cosine at $\omega$ with an amplitude and phase that depend
on position. The figure plots two components of $\mathbf{E}$ at one point over
two periods: $E_x$ is the solid curve, and $E_y$, dashed, is smaller and
reaches its peak later. Lesson 2 represented one such cosine by a single
complex number, its phasor. A vector field needs three of them, one for each
of its $x$, $y$, and $z$ components, and we collect the three into the
**vector phasor** $\widetilde{\mathbf{E}}(\mathbf{r})$.
The real part of $\widetilde{\mathbf{E}}\ e^{j\omega t}$ is the field at any
instant. The other fields, $\widetilde{\mathbf{H}}$, $\widetilde{\mathbf{D}}$,
$\widetilde{\mathbf{B}}$, and $\widetilde{\mathbf{J}}$, and the charge density
$\widetilde{\rho}_v$, follow the same definition.
::::

::::{frame} Faraday's Law in Phasor Form
:class: chain

:::{step} We substitute the phasor form of each field into Faraday's law.
$$\nabla\times\text{Re}\left[\widetilde{\mathbf{E}}\ e^{j\omega t}\right] = -\frac{\partial}{\partial t}\text{Re}\left[\widetilde{\mathbf{B}}\ e^{j\omega t}\right]$$
:::
:::{step} The curl acts on position, so it reaches $\widetilde{\mathbf{E}}$ alone. The time derivative acts on $e^{j\omega t}$ alone and brings down $j\omega$.
$$\text{Re}\left[\left(\nabla\times\widetilde{\mathbf{E}}\right) e^{j\omega t}\right] = \text{Re}\left[\left(-j\omega\widetilde{\mathbf{B}}\right) e^{j\omega t}\right]$$
:::
:::{step} The equation holds at every instant, so the two complex vectors are equal.
:class: result
$$\nabla\times\widetilde{\mathbf{E}} = -j\omega\widetilde{\mathbf{B}}$$
:::
:::{takeaway}
The time derivative becomes a factor of $j\omega$, as in Lesson 2, and Faraday's law has no time left in it.
:::

We substitute the phasor form of each field into Faraday's law. On the left,
the curl takes derivatives with respect to position, and the real part and the
factor $e^{j\omega t}$ do not depend on position. The curl therefore passes
through both and acts on $\widetilde{\mathbf{E}}$ alone. On the right, the time
derivative passes through the real part and acts on $e^{j\omega t}$ alone,
bringing down $j\omega$, exactly as in Lesson 2. Both sides are now the real
part of a complex vector times $e^{j\omega t}$, and the equation must hold at
every instant. Setting $\omega t = 0$ matches the real parts of the two complex
vectors, and setting $\omega t = \pi/2$ matches their imaginary parts, so the
complex vectors themselves are equal. Faraday's law becomes an equation with no
time in it.
::::

::::{frame} Four Equations in Phasor Form
:class: compare

:::{step} Faraday's law: a changing $\class{q1}{\mathbf{H}}$ creates an $\class{q2}{\mathbf{E}}$ that curls around it, against the right-hand rule.
<img src="../../viz/img/L35-faraday.svg"
     alt="A straight arrow labeled the time derivative of H points up through a horizontal loop of E. Seen from above, E runs clockwise around the arrow.">

$$\nabla\times\class{q2}{\widetilde{\mathbf{E}}} = -j\omega\mu\class{q1}{\widetilde{\mathbf{H}}}$$
:::
:::{step} Ampere–Maxwell law: a current or a changing $\class{q2}{\mathbf{E}}$ creates an $\class{q1}{\mathbf{H}}$ that curls around it, by the right-hand rule.
<img src="../../viz/img/L35-ampere.svg"
     alt="A straight arrow labeled the time derivative of E points up through a horizontal loop of H. Seen from above, H runs counterclockwise around the arrow.">

$$\nabla\times\class{q1}{\widetilde{\mathbf{H}}} = \widetilde{\mathbf{J}} + j\omega\epsilon\class{q2}{\widetilde{\mathbf{E}}}$$
:::
:::{step} The divergence equations hold no time derivative, so each holds for the phasors as written.
:class: result
$$\nabla\cdot\widetilde{\mathbf{E}} = \frac{\widetilde{\rho}_v}{\epsilon}$$

$$\nabla\cdot\widetilde{\mathbf{H}} = 0$$
:::

The other three equations convert the same way. The Ampere–Maxwell law has
the time derivative of $\mathbf{D}$, which becomes
$j\omega\widetilde{\mathbf{D}}$. We then use the simple medium to write
everything in terms of $\widetilde{\mathbf{E}}$ and $\widetilde{\mathbf{H}}$:
$\widetilde{\mathbf{D}} = \epsilon\widetilde{\mathbf{E}}$ and
$\widetilde{\mathbf{B}} = \mu\widetilde{\mathbf{H}}$. The divergence equations
contain no time derivative, so each simply holds for the phasors. Because
$\epsilon$ and $\mu$ are constant, they come outside the divergence, which is
how $\nabla\cdot\widetilde{\mathbf{D}} = \widetilde{\rho}_v$ and
$\nabla\cdot\widetilde{\mathbf{B}} = 0$ become the two equations of the last
panel. Each time derivative in Lesson 34's equations is now a factor of
$j\omega$.

The two figures give the direction of each curl. They draw
$\mathbf{E}$ in teal and $\mathbf{H}$ in purple, the colors the rest of this
module uses, and we see each loop from above and in front, so its heavier half
is the near half. In the Ampere–Maxwell law, we point the thumb of the right
hand along the current or along $\partial\mathbf{E}/\partial t$, and the
fingers curl the way $\mathbf{H}$ does: counterclockwise as seen from above.
Faraday's law has a minus sign, which is Lenz's law from Lesson 33, so
$\mathbf{E}$ curls the opposite way around $\partial\mathbf{H}/\partial t$:
clockwise as seen from above.
::::

::::{frame} No Sources and No Loss
:class: math-under

:::{present}
<img src="../../viz/img/L35-region.svg"
     alt="An antenna at the left carries charge on its two arms and a current I. Wavefronts leave it to the right and pass through a dashed square region far from the antenna, marked with zero charge density and zero conductivity."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The charges and currents that create the fields are somewhere else, such as on an antenna. We study the fields after they have left.
:::
:::{step} A **source-free** region holds no charge, so $\widetilde{\rho}_v = 0$.
$$\nabla\cdot\widetilde{\mathbf{E}} = 0$$
:::
:::{step} A **lossless** region has $\sigma = 0$, so no conduction current $\widetilde{\mathbf{J}} = \sigma\widetilde{\mathbf{E}}$ flows.
:class: result
$$\nabla\times\widetilde{\mathbf{H}} = j\omega\epsilon\widetilde{\mathbf{E}}$$
:::
:::{takeaway}
Faraday's law and $\nabla\cdot\widetilde{\mathbf{H}} = 0$ do not change. The two curl equations now hold only $\widetilde{\mathbf{E}}$ and $\widetilde{\mathbf{H}}$.
:::

A **source-free** region contains no charge and no impressed current. The
sources that create the fields, such as the charges and currents on an antenna,
are somewhere else, and we study the fields after they have left. The figure
draws the antenna at the left and the region as the dashed square. A
**lossless** region also has $\sigma = 0$, so no conduction current
$\widetilde{\mathbf{J}} = \sigma\widetilde{\mathbf{E}}$ can flow in it. Free
space and good insulators such as polyethylene are close to this ideal. With
both sources removed, the four equations are

$$\begin{aligned} \nabla\cdot\widetilde{\mathbf{E}} &= 0 \\ \nabla\cdot\widetilde{\mathbf{H}} &= 0 \\ \nabla\times\widetilde{\mathbf{E}} &= -j\omega\mu\widetilde{\mathbf{H}} \\ \nabla\times\widetilde{\mathbf{H}} &= j\omega\epsilon\widetilde{\mathbf{E}} \end{aligned}$$

The divergence of each field is zero, and the two curl equations contain only
$\widetilde{\mathbf{E}}$ and $\widetilde{\mathbf{H}}$. Lesson 36 puts $\sigma$
back.
::::

::::{frame} Two Coupled Equations
:class: big-figure

:::{present}
<img src="../../viz/img/L35-chain.svg"
     alt="Five loops linked like a chain, from left to right: a flat loop of H, an upright loop of E that passes through it, a flat loop of H that passes through that, another upright loop of E, and another flat loop of H."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Where $\class{q1}{\widetilde{\mathbf{H}}}$ changes, $\class{q2}{\widetilde{\mathbf{E}}}$ curls around it.
$$\nabla\times\class{q2}{\widetilde{\mathbf{E}}} = -j\omega\mu\class{q1}{\widetilde{\mathbf{H}}}$$
:::
:::{step} Where $\class{q2}{\widetilde{\mathbf{E}}}$ changes, $\class{q1}{\widetilde{\mathbf{H}}}$ curls around it.
$$\nabla\times\class{q1}{\widetilde{\mathbf{H}}} = j\omega\epsilon\class{q2}{\widetilde{\mathbf{E}}}$$
:::
:::{step} The equations are **coupled**: each holds both fields, so neither gives its field alone.
:class: result
:::
:::{takeaway}
Each field sustains the other, with no charge or current in the region. As in Lesson 4, we decouple by differentiating one equation and substituting the other.
:::

The two curl equations are **coupled**: $\widetilde{\mathbf{H}}$ sets the
curl of $\widetilde{\mathbf{E}}$, and $\widetilde{\mathbf{E}}$ sets the curl
of $\widetilde{\mathbf{H}}$. Neither equation gives its field alone. The
figure draws what the pair describes, with $\widetilde{\mathbf{E}}$ in teal
and $\widetilde{\mathbf{H}}$ in purple. A changing magnetic field creates an
electric field that curls around it, that changing electric field creates a
magnetic field that curls around it, and so on, loop linked to loop like a
chain. The region holds no charge and no current, so each field has only the
other to sustain it. The figure is a sketch of that linking and not a map of
the fields; Lesson 36 finds the fields themselves.

Lesson 4 met the same situation on a transmission line, where
$\widetilde{I}$ set the derivative of $\widetilde{V}$ and $\widetilde{V}$ set
the derivative of $\widetilde{I}$. Lesson 4 decoupled its two equations by
differentiating one and substituting the other, and we do the same with the
curl.
::::

::::{frame} Decoupling the Electric Field
:class: chain

:::{step} We take the curl of both sides of Faraday's law. The constant $j\omega\mu$ comes outside the curl.
$$\nabla\times\left(\nabla\times\widetilde{\mathbf{E}}\right) = -j\omega\mu\ \nabla\times\widetilde{\mathbf{H}}$$
:::
:::{step} The Ampere–Maxwell law says what the curl of $\widetilde{\mathbf{H}}$ is, and substituting it removes $\widetilde{\mathbf{H}}$.
$$\nabla\times\left(\nabla\times\widetilde{\mathbf{E}}\right) = -j\omega\mu\left(j\omega\epsilon\widetilde{\mathbf{E}}\right)$$
:::
:::{step} The identity Lesson 29 used, $\nabla\times\nabla\times\mathbf{F} = \nabla\left(\nabla\cdot\mathbf{F}\right) - \nabla^2\mathbf{F}$, expands the left side.
$$\nabla\left(\nabla\cdot\widetilde{\mathbf{E}}\right) - \nabla^2\widetilde{\mathbf{E}} = \omega^2\mu\epsilon\ \widetilde{\mathbf{E}}$$
:::
:::{step} The region is source-free, so $\nabla\cdot\widetilde{\mathbf{E}} = 0$ and the gradient term vanishes.
:class: result
$$-\nabla^2\widetilde{\mathbf{E}} = \omega^2\mu\epsilon\ \widetilde{\mathbf{E}}$$
:::
:::{takeaway}
What remains holds $\widetilde{\mathbf{E}}$ alone. The decoupling used all of Maxwell's equations except $\nabla\cdot\widetilde{\mathbf{H}} = 0$.
:::

We take the curl of both sides of Faraday's law. On the right, $j\omega\mu$ is
a constant and comes outside the curl, which leaves the curl of
$\widetilde{\mathbf{H}}$. The Ampere–Maxwell law says exactly what that is,
$j\omega\epsilon\widetilde{\mathbf{E}}$, and substituting it removes
$\widetilde{\mathbf{H}}$ from the equation. On the right,
$-j\omega\mu \times j\omega\epsilon = -j^2\omega^2\mu\epsilon = \omega^2\mu\epsilon$.

On the left, we expand the curl of a curl with a vector identity that holds
for any vector field $\mathbf{F}$, the one Lesson 29 used to derive Ampere's
law:

$$\nabla\times\left(\nabla\times\mathbf{F}\right) = \nabla\left(\nabla\cdot\mathbf{F}\right) - \nabla^2\mathbf{F}$$

The last term is the **vector Laplacian**. In Cartesian coordinates it is the
scalar Laplacian of Lesson 17 applied to each component:

$$\nabla^2\mathbf{F} = \hat{\mathbf{x}}\ \nabla^2 F_x + \hat{\mathbf{y}}\ \nabla^2 F_y + \hat{\mathbf{z}}\ \nabla^2 F_z$$

The region is source-free, so $\nabla\cdot\widetilde{\mathbf{E}} = 0$ and the
gradient term vanishes. What remains contains $\widetilde{\mathbf{E}}$ alone.
::::

::::{frame} The Helmholtz Equation
:class: math-under

:::{present}
<img src="../../viz/img/L35-beta.svg"
     alt="The phase constant beta against frequency from 0 to 1.2 gigahertz. In free space it is a straight line through the origin that reaches 20.96 radians per meter at 1 gigahertz. In polyethylene it is a steeper straight line."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We move every term to one side and name the constant $\beta^2$. This is the **Helmholtz equation**.
$$\nabla^2\widetilde{\mathbf{E}} + \beta^2\widetilde{\mathbf{E}} = 0$$
:::
:::{step} The **phase constant** $\beta$, in rad/m, grows in proportion to the frequency, and the medium sets the slope.
$$\beta = \omega\sqrt{\mu\epsilon}$$
:::
:::{step} In free space at 1 GHz, $\beta = 20.96$ rad/m, and $\lambda = 2\pi/\beta = 0.300$ m.
:::
:::{step} The vector Laplacian acts on each Cartesian component, so the Helmholtz equation is three scalar equations.
:class: result
:::

Moving every term to one side gives the **Helmholtz equation** for the
electric field. We name the constant $\beta$, the **phase constant**, because
Lesson 36 shows that it plays the same part it played on the line: it is the
phase change per meter of the wave. Its units are rad/m, since
$\omega\sqrt{\mu\epsilon}$ has units of $(1/\text{s})\cdot(\text{s/m})$. The
figure plots $\beta$ against frequency: a straight line through the origin,
steeper in polyethylene than in free space. In
free space, $\mu_0 = 4\pi\times10^{-7}$ H/m and
$\epsilon_0 = 8.854\times10^{-12}$ F/m, so at 1 GHz

$$\begin{aligned} \beta &= 2\pi\times10^{9}\sqrt{4\pi\times10^{-7}\times 8.854\times10^{-12}} \\ &= 2\pi\times10^9\times 3.336\times10^{-9} \\ &= 20.96\ \text{rad/m} \end{aligned}$$

The Helmholtz equation is three scalar equations, one for each Cartesian
component, because the vector Laplacian acts on each component separately.
::::

::::{frame} H Obeys the Same Equation
:class: chain

:::{step} We take the curl of the Ampere–Maxwell law and bring $j\omega\epsilon$ outside.
$$\nabla\times\left(\nabla\times\widetilde{\mathbf{H}}\right) = j\omega\epsilon\ \nabla\times\widetilde{\mathbf{E}}$$
:::
:::{step} Faraday's law replaces the curl of $\widetilde{\mathbf{E}}$, and the identity expands the left side.
$$\nabla\left(\nabla\cdot\widetilde{\mathbf{H}}\right) - \nabla^2\widetilde{\mathbf{H}} = j\omega\epsilon\left(-j\omega\mu\widetilde{\mathbf{H}}\right)$$
:::
:::{step} Gauss's law for magnetism gives $\nabla\cdot\widetilde{\mathbf{H}} = 0$, and the product on the right is $\omega^2\mu\epsilon$ again.
:class: result
$$\nabla^2\widetilde{\mathbf{H}} + \beta^2\widetilde{\mathbf{H}} = 0$$
:::
:::{takeaway}
Both fields obey the same equation with the same $\beta$. They are still linked: once we know $\widetilde{\mathbf{E}}$, Faraday's law gives $\widetilde{\mathbf{H}}$.
:::

The same steps, starting from the Ampere–Maxwell law, decouple the magnetic
field. We take the curl of both sides, bring $j\omega\epsilon$ outside, and
substitute Faraday's law for the curl of $\widetilde{\mathbf{E}}$. Gauss's law
for magnetism gives $\nabla\cdot\widetilde{\mathbf{H}} = 0$, which removes the
gradient term, and $j\omega\epsilon\times(-j\omega\mu) = \omega^2\mu\epsilon$
again. The magnetic field obeys exactly the same Helmholtz equation, with the
same $\beta$. The two fields are still linked: once we know
$\widetilde{\mathbf{E}}$, Faraday's law gives $\widetilde{\mathbf{H}}$, and
Lesson 37 uses it to find the magnetic field of a plane wave.
::::

::::{frame} The Speed of the Wave
:class: math-under

:::{present}
<img src="../../viz/img/L35-speed.svg"
     alt="The electric field along z at one instant, a sinusoid, and the same sinusoid a time delta t later, moved to the right. Each crest has moved the distance v p times delta t."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A factor of $j\omega$ is a time derivative, so $-\omega^2 = (j\omega)^2$ is a second one. This is the **vector wave equation**.
$$\nabla^2\class{q2}{\mathbf{E}} - \mu\epsilon\ \frac{\partial^2\class{q2}{\mathbf{E}}}{\partial t^2} = 0$$
:::
:::{step} Lesson 5 showed that a wave with phase constant $\beta$ travels at the phase velocity $\omega/\beta$.
$$v_p = \frac{\omega}{\beta} = \frac{1}{\sqrt{\mu\epsilon}}$$
:::
:::{step} In free space, $\mu_0$ and $\epsilon_0$ give $v_p = 2.998\times10^8$ m/s, the measured speed of light.
:class: result
:::
:::{takeaway}
Two constants measured with charges, currents, and magnets predict the speed of light.
:::

The Helmholtz equation has a time-domain form. A factor of $j\omega$ in phasor
form is a time derivative, so $-\omega^2 = (j\omega)^2$ is a second time
derivative, and $\nabla^2\widetilde{\mathbf{E}} + \omega^2\mu\epsilon\widetilde{\mathbf{E}} = 0$
is the phasor form of the **vector wave equation**. Lesson 5 showed
that a wave with phase constant $\beta$ travels at the phase velocity
$\omega/\beta$, and with $\beta = \omega\sqrt{\mu\epsilon}$ that speed is

$$v_p = \frac{\omega}{\beta} = \frac{\omega}{\omega\sqrt{\mu\epsilon}} = \frac{1}{\sqrt{\mu\epsilon}}$$

The figure draws $\mathbf{E}$ along $z$ at one instant and, dashed, a time
$\Delta t$ later: every crest has moved $v_p\Delta t$. Lesson 36 solves the
Helmholtz equation and confirms that its solutions are
waves with this phase constant. In free
space the speed is $2.998\times10^8$ m/s, the measured speed of light. Two
constants measured with charges, currents, and magnets at rest predict how fast
light travels, which is how Maxwell identified light as an electromagnetic wave.
::::

::::{frame} Fields and Lines Side by Side
:class: compare

:::{step} On Lesson 4's lossless line, $\class{q2}{\widetilde{V}}$ and $\class{q1}{\widetilde{I}}$ each set the other's derivative in $z$.
<img src="../../viz/img/L35-loop-line.svg"
     alt="The phasor V and the phasor I joined in a loop: an arrow from V to I labeled j omega C prime, and an arrow from I back to V labeled j omega L prime.">

$$\frac{d^2\class{q2}{\widetilde{V}}}{dz^2} + \beta^2\class{q2}{\widetilde{V}} = 0, \quad \beta = \omega\sqrt{L'C'}$$
:::
:::{step} In the region, $\class{q2}{\widetilde{\mathbf{E}}}$ and $\class{q1}{\widetilde{\mathbf{H}}}$ each set the other's curl. $\mu$ plays the part of $L'$, and $\epsilon$ of $C'$.
:class: result
<img src="../../viz/img/L35-loop-fields.svg"
     alt="The phasor E and the phasor H joined in a loop: an arrow from E to H labeled j omega epsilon, and an arrow from H back to E labeled j omega mu.">

$$\nabla^2\class{q2}{\widetilde{\mathbf{E}}} + \beta^2\class{q2}{\widetilde{\mathbf{E}}} = 0, \quad \beta = \omega\sqrt{\mu\epsilon}$$
:::
:::{takeaway}
Lesson 30 showed that $L'C' = \mu\epsilon$ for a coax, so the two phase constants are equal. The wave on the line is the wave of these fields in its dielectric.
:::

Line by line, the two problems match. Each figure draws one pair as a loop:
an arrow runs from the quantity that sets a derivative to the quantity whose
derivative it sets, and its label is the factor between them. On the line,
$\widetilde{I}$ sets the derivative of $\widetilde{V}$ through the series
impedance $R' + j\omega L'$, and $\widetilde{V}$ sets the derivative of
$\widetilde{I}$ through the shunt admittance $G' + j\omega C'$; the lossless
line of the figure has $R' = 0$ and $G' = 0$. In the region,
$\widetilde{\mathbf{H}}$ sets the curl of $\widetilde{\mathbf{E}}$ through
$j\omega\mu$, and $\widetilde{\mathbf{E}}$ sets the curl of
$\widetilde{\mathbf{H}}$ through $j\omega\epsilon$. The voltage and the
electric field are teal, and the current and the magnetic field are purple.

| | Line (Lesson 4) | Fields (today) |
| :-- | :-- | :-- |
| Unknowns | $\widetilde{V}$, $\widetilde{I}$ | $\widetilde{\mathbf{E}}$, $\widetilde{\mathbf{H}}$ |
| Lossless coupling | $j\omega L'$, $j\omega C'$ | $j\omega\mu$, $j\omega\epsilon$ |
| Wave equation | $\frac{d^2\widetilde{V}}{dz^2} + \beta^2\widetilde{V} = 0$ | $\nabla^2\widetilde{\mathbf{E}} + \beta^2\widetilde{\mathbf{E}} = 0$ |
| Phase constant | $\omega\sqrt{L'C'}$ | $\omega\sqrt{\mu\epsilon}$ |

The inductance per meter plays the part
of $\mu$, and the capacitance per meter plays the part of $\epsilon$. On a
lossless line, $\gamma = j\beta$, so Lesson 4's wave equation
$d^2\widetilde{V}/dz^2 - \gamma^2\widetilde{V} = 0$ becomes the entry in the
table. The Laplacian replaces the second derivative in $z$ because fields can
vary in all three directions, while the voltage on a line varies only along it.
The match is more than an analogy for a coaxial line: Lesson 30 showed that
$L'C' = \mu\epsilon$ for the coax, so the two phase constants are equal, and
the wave on the line is the wave of these fields traveling in the dielectric
between the conductors.
::::

::::{frame} Worked Example: Polyethylene at 100 MHz
:::{present}
<img src="../../viz/img/L35-wavelength.svg"
     alt="A 100 megahertz wave along 6 meters of free space and of polyethylene. One wavelength is 3.00 meters in free space and 2.00 meters in polyethylene."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Polyethylene, the dielectric of RG-58, has $\epsilon_r = 2.25$ and $\mu_r = 1$, and $\sqrt{\mu_0\epsilon_0} = 1/c$. At 100 MHz,
$$\beta = \frac{\omega\sqrt{\epsilon_r}}{c} = \frac{2\pi\times10^8\times1.5}{2.998\times10^8} = 3.14\ \text{rad/m}$$
:::
:::{step} The wavelength is two thirds of the 3.00 m of free space.
$$\lambda = \frac{2\pi}{\beta} = 2.00\ \text{m}$$
:::
:::{step} The wave travels at two thirds of the speed of light.
:class: result
$$v_p = \frac{\omega}{\beta} = 2.00\times10^8\ \text{m/s}$$
:::
:::{takeaway}
Lesson 4 found $\beta = \omega\sqrt{L'C'} = 3.15$ rad/m for RG-58 at 100 MHz, from rounded $L'$ and $C'$. The line's phase constant is its dielectric's.
:::

:::{admonition} Worked example — the phase constant in polyethylene
:class: tip
The dielectric of RG-58 is polyethylene, with $\epsilon_r = 2.25$. Since
$\sqrt{\mu_0\epsilon_0} = 1/c$, the phase constant in the dielectric is
$\beta = \omega\sqrt{\epsilon_r}/c$. At 100 MHz,
$\beta = 2\pi\times10^8\times1.5/(2.998\times10^8) = 3.144$ rad/m, so the
wavelength is $2\pi/3.144 = 2.00$ m and the phase velocity is
$c/\sqrt{\epsilon_r} = 2.00\times10^8$ m/s. The figure draws the same 100 MHz
wave in free space, where the wavelength is $c/f = 3.00$ m, and in
polyethylene. Lesson 4 found
$\beta = \omega\sqrt{L'C'} = 3.15$ rad/m for RG-58 at the same frequency, from
the rounded values $L' = 259$ nH/m and $C' = 96.8$ pF/m. Computed from
Lessons 25 and 30 without rounding, $L'C' = 2.503\times10^{-17}\ \text{s}^2/\text{m}^2$,
exactly $\mu_0\epsilon_r\epsilon_0$, and both give $3.144$ rad/m: the line's
phase constant is the phase constant of the dielectric that fills it.
:::
::::

::::{frame} Example Problem: The Electric Field from H
:::{present}
In polystyrene, $\epsilon_r = 2.56$ and $\mu = \mu_0$, a 500 MHz field is

$$\widetilde{\mathbf{H}} = \hat{\mathbf{y}}\ 0.2\ e^{-j\beta z}\ \ \text{A/m}$$

Find $\beta$ and $\lambda$. Then use the Ampere–Maxwell law in phasor form to find $\widetilde{\mathbf{E}}$ and $\mathbf{E}(z,t)$.
:::

:::{admonition} Example problem — solution
:class: tip
We treat polystyrene as lossless, so the phase constant is the one from the
frame The Helmholtz Equation, with $\sqrt{\mu_0\epsilon_0} = 1/c$:

$$\begin{aligned} \omega &= 2\pi \times 5\times10^8 = 3.142\times10^9\ \text{rad/s} \\ \beta &= \omega\sqrt{\mu_0\epsilon_r\epsilon_0} = \frac{\omega\sqrt{\epsilon_r}}{c} \\ &= \frac{3.142\times10^9 \times 1.6}{2.998\times10^8} = 16.77\ \text{rad/m} \\ \lambda &= \frac{2\pi}{\beta} = 0.375\ \text{m} \end{aligned}$$

In a lossless, source-free region, the Ampere–Maxwell law in phasor form is

$$\nabla\times\widetilde{\mathbf{H}} = j\omega\epsilon\widetilde{\mathbf{E}}$$

The field has only a $y$ component, and it varies only with $z$, so the one
term of the curl that survives is

$$\begin{aligned} \nabla\times\widetilde{\mathbf{H}} &= -\hat{\mathbf{x}}\ \frac{\partial\widetilde{H}_y}{\partial z} \\ &= -\hat{\mathbf{x}}\left(-j\beta\right)0.2\ e^{-j\beta z} \\ &= \hat{\mathbf{x}}\ j\beta\ 0.2\ e^{-j\beta z} \end{aligned}$$

Setting this equal to $j\omega\epsilon\widetilde{\mathbf{E}}$ and dividing by
$j\omega\epsilon$ gives

$$\widetilde{\mathbf{E}} = \hat{\mathbf{x}}\ \frac{\beta}{\omega\epsilon}\ 0.2\ e^{-j\beta z}$$

We compute the factor $\beta/(\omega\epsilon)$ and then the amplitude:

$$\begin{aligned} \omega\epsilon &= 3.142\times10^9 \times 2.56 \times 8.854\times10^{-12} = 0.0712\ \text{S/m} \\ \frac{\beta}{\omega\epsilon} &= \frac{16.77}{0.0712} = 235.5\ \Omega \\ \widetilde{\mathbf{E}} &= \hat{\mathbf{x}}\ 47.1\ e^{-j16.77z}\ \ \text{V/m} \end{aligned}$$

The $j$ cancels, so $\widetilde{\mathbf{E}}$ and $\widetilde{\mathbf{H}}$ are
in phase. Multiplying by $e^{j\omega t}$ and taking the real part gives

$$\mathbf{E}(z,t) = \hat{\mathbf{x}}\ 47.1\cos\left(\pi\times10^9\ t - 16.77z\right)\ \ \text{V/m}$$

The electric field is perpendicular to the magnetic field, and both are
perpendicular to $z$, the direction in which the phase advances.
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Vector phasor | One complex amplitude per component | $\mathbf{E} = \text{Re}\left[\widetilde{\mathbf{E}}\ e^{j\omega t}\right]$ |
| Phasor Maxwell | $\partial/\partial t \to j\omega$ | $\nabla\times\widetilde{\mathbf{E}} = -j\omega\mu\widetilde{\mathbf{H}}$, $\nabla\times\widetilde{\mathbf{H}} = \widetilde{\mathbf{J}} + j\omega\epsilon\widetilde{\mathbf{E}}$ |
| Lossless, source-free | $\widetilde{\rho}_v = 0$, $\sigma = 0$ | $\nabla\cdot\widetilde{\mathbf{E}} = 0$, $\nabla\cdot\widetilde{\mathbf{H}} = 0$ |
| Curl of a curl | Identity that expands the left side | $\nabla\times\nabla\times\mathbf{F} = \nabla(\nabla\cdot\mathbf{F}) - \nabla^2\mathbf{F}$ |
| Helmholtz equation | Wave equation for each field | $\nabla^2\widetilde{\mathbf{E}} + \beta^2\widetilde{\mathbf{E}} = 0$ |
| Phase constant | $\beta = \omega\sqrt{\mu\epsilon}$ | free space, 1 GHz: $20.96$ rad/m |
| Speed | $1/\sqrt{\mu\epsilon}$ | free space: $2.998\times10^8$ m/s |
| Line analogy | $L' \leftrightarrow \mu$, $C' \leftrightarrow \epsilon$ | coax: $L'C' = \mu\epsilon$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L35_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L35_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 36**: solve the Helmholtz equation for a field that varies only along $z$.
- **Lesson 36**: restore $\sigma$, and derive the attenuation constant and the skin depth.
:::

Today we wrote Maxwell's equations with phasors and decoupled the two curl
equations into a Helmholtz equation for each field. Lesson 36 solves that
equation for the simplest field it allows, one that varies only along $z$,
which turns out to be the same pair of traveling waves Lesson 4 found on the
line. It then puts conductivity back into the Ampere–Maxwell law, which makes
the phase constant complex and the wave decay as it travels, and derives the
skin depth that Lesson 27 quoted.

Before Lesson 36, read sections 9.1 and 9.2 of Ellingson, *Electromagnetics*,
Vol. 1, and review the solution of the wave equation in Lesson 4.
::::
