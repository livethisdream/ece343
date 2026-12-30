---
frame_view: true
---

# L33 - Faraday's Law and Displacement Current

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Faraday's Law and Displacement Current</h1>

<div class="title-rule"></div>

Today we let the fields change in time.

Module 4: Dynamic Fields · Lesson 33

<div class="title-hero"><img src="../../viz/img/L33-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '8'">
  <li>I can articulate the significance of the displacement current and calculate it, given a time-varying electric field.</li>
  <li>I can articulate the meaning of and calculate the relaxation time for a variety of materials.</li>
</ol>

:::{depth}
Modules 2 and 3 held every charge and current steady. Today we let the
fields change in time, which changes two of the laws we have. **Faraday's
law** says a magnetic flux that changes through a loop drives a voltage
around it, so the electric field is no longer conservative. The
**displacement current** adds a term to Ampere's law, so that a changing
electric field produces a magnetic field the same way a current does. The
same argument that finds the displacement current also gives the
**relaxation time**, the time a material takes to move free charge out of its
interior. Lesson 34 collects the results into Maxwell's equations.
:::
::::

::::{frame} Where We Were
:::{present}
| Law | Static form | Lesson |
| :-- | :-- | :-- |
| Circulation of $\mathbf{E}$ | $\nabla\times\mathbf{E} = 0$ | 22 |
| Ampere's law | $\nabla\times\mathbf{H} = \mathbf{J}$ | 29 |
| Charge continuity | $\nabla\cdot\mathbf{J} = 0$ | 27 |
:::

Three results from the static modules are about to change. Lesson 22 showed
that a static electric field does no net work around a closed path, so its
circulation and its curl are zero; that is why a potential $V$ described it
completely. Lesson 29 derived Ampere's law for steady currents, and Lesson 27
showed that a steady current leaves no charge behind, so the net current out
of every closed surface is zero. Each of these assumed that nothing changes
with time. Today we drop that assumption, one law at a time, starting with
the electric field around a loop.
::::

::::{frame} Lenz's Law
:class: compare

:::{step} As the north pole approaches, the flux of $\class{q2}{\mathbf{B}}$ through the ring grows, so the field of $\class{q1}{I_\text{ind}}$ points left, against the growth.
<img src="../../viz/img/L33-lenz-approach.svg"
     alt="A bar magnet with its north pole facing a ring moves toward the ring. The magnet's field B passes through the ring to the right. The induced current runs up the near side of the ring, and its field inside the ring points left, back toward the magnet.">
:::
:::{step} As the magnet recedes, the flux shrinks, so $\class{q1}{I_\text{ind}}$ reverses and its field points right, to hold the flux up.
:class: result
<img src="../../viz/img/L33-lenz-recede.svg"
     alt="The same magnet moves away from the ring. The induced current runs down the near side of the ring, and its field inside the ring points right, the same way as the magnet's field.">
:::
:::{takeaway}
**Lenz's law**: the induced current's field opposes the change in flux. With the right fingers curled along the current, the thumb points along its field.
:::

Michael Faraday found by experiment that a magnet moving near a closed wire loop
drives a current around the loop, and that the current stops when the magnet
stops. The current depends on the motion, not on the magnet's position.
**Lenz's law** gives its direction: the induced current flows the way that
makes its own magnetic field oppose the change in flux through the loop. The
figures draw the magnet's field $\mathbf{B}$ and the induced field
$\mathbf{B}_\text{ind}$ in teal, and the ring with its induced current in
purple. We see the ring from the right and in front, so its heavier left half
is the near half. As the north pole approaches, the flux through the ring to
the right grows, and the induced field points left, against the growth. As
the magnet recedes, the flux shrinks, and the induced field points right, to
hold the flux up. The induced current reverses between the two panels. The
right-hand rule of Lesson 28 connects the current to its field: with the
fingers of the right hand curled along the current, the thumb points along
the field inside the ring. In the first panel the current runs up the near
side of the ring, so the thumb points left. The
same opposition explains the diamagnetism of Lesson 31: an applied field
induces atomic currents whose fields oppose it.
::::

::::{frame} Faraday's Law
:class: math-under

:::{present}
<img src="../../viz/img/L33-faraday.svg"
     alt="A closed path C traversed counterclockwise as seen from above, around a flat surface S. The normal n-hat points up, and the field B passes up through the surface. The induced current runs clockwise, against the direction of C."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The flux $\Phi$ adds up $\class{q2}{\mathbf{B}}$ over a surface $S$ whose edge is the closed path $\class{q1}{C}$.
$$\Phi = \int_S \class{q2}{\mathbf{B}}\cdot d\mathbf{s}$$
:::
:::{step} **Faraday's law**: the **EMF**, the work per unit charge that $\mathbf{E}$ does around $\class{q1}{C}$, is minus the rate of change of the flux.
$$\oint_{\class{q1}{C}} \mathbf{E}\cdot d\mathbf{l} = -\frac{d\Phi}{dt}$$
:::
:::{step} The right-hand rule sets the normal: the fingers curl along $\class{q1}{C}$, and the thumb gives $\hat{\mathbf{n}}$.
:::
:::{step} The minus sign is Lenz's law. When the flux along $\hat{\mathbf{n}}$ grows, the EMF is negative and drives the current against $\class{q1}{C}$.
:class: result
:::

**Faraday's law** puts Lenz's law into an equation. The left side is the
**electromotive force**, or **EMF**: the work per unit charge the electric
field does on a charge carried once around the closed path $C$, in volts.
The right side is the rate of change of the magnetic flux $\Phi$ through a
surface $S$ bounded by $C$, the same flux Lesson 30 used for inductance. The
figure draws the path in purple and $\mathbf{B}$ in teal. We
use the right-hand rule of Lesson 29: curl the fingers along $C$, and the
thumb gives the normal of $S$. The path in the figure runs counterclockwise as
seen from above, so $\hat{\mathbf{n}}$ points up. The minus sign is Lenz's
law. If the flux
along the normal grows, the EMF is negative, so the current it drives
circulates against the direction of $C$, and its field points against the
normal. The figure shows that case: the induced current runs clockwise as seen
from above. Faraday's law is an experimental law, like Coulomb's law in
Lesson 18: we do not derive it from the static laws, because the static laws
say nothing about fields that change. A coil of $N$ turns is $N$ loops in
series, each linking the same flux, so its EMF is $N$ times one loop's.

Faraday's law changes the result of Lesson 22. A static electric field has
$\oint \mathbf{E}\cdot d\mathbf{l} = 0$, but a field driven by a changing
flux does net work around a closed path. The EMF is not a potential
difference, because a potential would give zero around any closed path.
::::

::::{frame} Explore: A Loop Crossing a Field
:class: viz-frame

:::{present}
<iframe src="../../viz/faraday-loop.html"
        width="100%" height="513"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A rectangular loop moving through a region of uniform magnetic field, with the flux through the loop and the induced EMF against its position"
        data-autosize>
</iframe>
:::

The widget moves a loop 20 cm wide and 10 cm tall to the right at speed $v$
through a region 30 cm wide that holds a uniform $\mathbf{B}$ out of the
page. We take the path $C$ counterclockwise, so its normal points out of the
page, along $\mathbf{B}$. The field and its flux are teal, and the loop and the
EMF around it are purple. The upper plot is the flux through the loop against
the position of its front edge, and the lower plot is the EMF, $-d\Phi/dt$.
While the loop enters, the flux grows at the steady rate $B\ell v$, where
$\ell = 10$ cm is the side that crosses the field's edge, and the EMF is
$-B\ell v = -100$ mV at the default settings: the current runs clockwise, and
its field inside the loop points into the page, against the growing flux.
Once the loop is entirely inside, the flux is constant at its largest value
and the EMF is zero. As the loop leaves, the flux falls and the current
reverses. Double the speed, and the EMF doubles while the flux curve keeps
its shape: the EMF depends on how fast the flux changes, not on how large it
is.
::::

::::{frame} A Loop in a Changing Field
:::{present}
<img src="../../viz/img/L33-ac-loop.svg"
     alt="The flux through a fixed loop and the EMF around it over one period. The flux is a cosine and the EMF is a sine, so the EMF reaches its peak a quarter period later, where the flux passes through zero."
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A uniform field $\mathbf{B} = \hat{\mathbf{z}}\ B_0\cos\omega t$ passes through a fixed loop of area $A$ in the $xy$ plane. Counterclockwise travel makes $\hat{\mathbf{n}} = \hat{\mathbf{z}}$.
$$\class{q2}{\Phi} = B_0 A\cos\omega t$$
:::
:::{step} Faraday's law differentiates the flux. The EMF is largest where the flux passes through zero, because the flux changes fastest there.
$$\class{q1}{\oint_C \mathbf{E}\cdot d\mathbf{l}} = -\frac{d\Phi}{dt} = \omega B_0 A\sin\omega t$$
:::
:::{step} A loop of radius 5 cm in a 1 mT field at 60 Hz has $A = 7.85\times10^{-3}\ \text{m}^2$ and $\omega = 377$ rad/s.
$$\omega B_0 A = (377)(10^{-3})(7.85\times10^{-3}) = 2.96\ \text{mV}$$
:::
:::{step} A coil of 100 turns is 100 loops in series that link the same flux, so its EMF is 100 times one loop's.
:class: result
$$100 \times 2.96\ \text{mV} = 0.296\ \text{V}$$
:::

The simplest case holds the loop still and lets the field change. A uniform
field along $\hat{\mathbf{z}}$ that oscillates at angular frequency $\omega$
passes through a flat loop of area $A$ in the $xy$ plane. We traverse the
loop counterclockwise as seen from $+z$, so its normal is $\hat{\mathbf{z}}$
and the flux is $B_0 A\cos\omega t$. Differentiating gives the EMF, whose
amplitude $\omega B_0 A$ grows with frequency, with field strength, and with
area. The figure plots the flux in teal and the EMF in purple over one period
$T$. For a loop of radius 5 cm, the area is
$\pi \times 0.05^2 = 7.85 \times 10^{-3}\ \text{m}^2$, and a 1 mT field at
60 Hz, with $\omega = 377$ rad/s, gives
$377 \times 10^{-3} \times 7.85 \times 10^{-3} = 2.96$ mV. A coil of 100
turns gives 0.296 V. The EMF is largest as the field passes through zero, because
the field changes fastest there. This is how a transformer's
secondary winding produces its voltage, which Lesson 34 takes up.
::::

::::{frame} A Moving Bar
:class: big-figure

:::{present}
<img src="../../viz/img/L33-sliding-bar.svg"
     alt="A conducting bar of length l slides to the right at velocity v on two rails closed at the left end, at distance x from the closed end, in a uniform field B into the page. A charge q in the bar feels a force F up the bar. The path C runs counterclockwise around the loop, its normal n-hat points out of the page, and the induced current runs counterclockwise."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A charge in the bar feels Lesson 28's force. Fingers along $\mathbf{v}$, curled into $\class{q2}{\mathbf{B}}$, put the thumb up the bar.
$$\mathbf{F} = q\mathbf{v}\times\class{q2}{\mathbf{B}} = q\ vB\ \hat{\mathbf{y}}$$
:::
:::{step} Only the bar moves, so the force per unit charge adds up to $vB\ell$ around $\class{q1}{C}$. That is the EMF.
$$\oint_{\class{q1}{C}} \frac{\mathbf{F}}{q}\cdot d\mathbf{l} = vB\ell$$
:::
:::{step} The flux gives the same EMF. Counterclockwise travel makes $\hat{\mathbf{n}} = +\hat{\mathbf{z}}$, against $\class{q2}{\mathbf{B}}$, so $\Phi = -B\ell x$, and $dx/dt = v$.
:class: result
$$-\frac{d\Phi}{dt} = B\ell\ \frac{dx}{dt} = vB\ell$$
:::
:::{takeaway}
The current runs counterclockwise. Its field points out of the page, against the growing flux into it.
:::

The flux can also change because the loop moves. A conducting bar slides at
speed $v$ along two rails a distance $\ell$ apart, closed at the left end, in
a uniform field $\mathbf{B} = -\hat{\mathbf{z}}\ B$ into the page, drawn as
teal crosses. Each
charge in the bar moves with it, and Lesson 28's magnetic force on a moving
charge gives

$$\begin{aligned} q\mathbf{v}\times\mathbf{B} &= q\ vB\ \left(\hat{\mathbf{x}}\times(-\hat{\mathbf{z}})\right) \\ &= q\ vB\ \hat{\mathbf{y}}, \end{aligned}$$

up the bar. The right-hand rule gives the same direction: point the fingers
of the right hand along $\mathbf{v}$, to the right, and curl them toward
$\mathbf{B}$, into the page, and the thumb points up the bar. Only the bar
moves, so only the bar contributes, and the integral of the
force per unit charge around the purple path $C$, counterclockwise, is $vB\ell$. That is the EMF,
and it drives the current counterclockwise, up the bar.

The rate of change of flux gives the same EMF. Counterclockwise travel makes the normal
$+\hat{\mathbf{z}}$, against $\mathbf{B}$, so the flux is $\Phi = -B\ell x$,
and $-d\Phi/dt = B\ell\ dx/dt = vB\ell$. The current flows counterclockwise,
so its own field inside the loop points out of the page and opposes the
growing flux into it, as Lenz's law requires. For a bar 0.5 m long moving at
2 m/s in 0.2 T, the EMF is $0.2 \times 0.5 \times 2 = 0.2$ V.
::::

::::{frame} The Point Form
:class: chain

:::{step} **Stokes' theorem**, from Lesson 17, turns the circulation of $\mathbf{E}$ around $C$ into the flux of its curl through $S$.
$$\oint_C \mathbf{E}\cdot d\mathbf{l} = \int_S \left(\nabla\times\mathbf{E}\right)\cdot d\mathbf{s}$$
:::
:::{step} Faraday's law sets the same circulation equal to minus the rate of change of the flux of $\mathbf{B}$.
$$\int_S \left(\nabla\times\mathbf{E}\right)\cdot d\mathbf{s} = -\frac{d}{dt}\int_S \mathbf{B}\cdot d\mathbf{s}$$
:::
:::{step} The path and the surface do not move, so the time derivative acts on $\mathbf{B}$ alone and moves inside the integral.
$$\int_S \left(\nabla\times\mathbf{E}\right)\cdot d\mathbf{s} = -\int_S \frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{s}$$
:::
:::{step} That holds for every surface, however small, so the integrands are equal at every point. This is the **point form**.
:class: result
$$\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$$
:::
:::{takeaway}
Wherever $\mathbf{B}$ changes with time, $\mathbf{E}$ has a curl. When nothing changes, we recover Lesson 22's $\nabla\times\mathbf{E} = 0$.
:::

We find the point form the way Lesson 29 did for Ampere's law. Stokes'
theorem from Lesson 17 turns the circulation of $\mathbf{E}$ around $C$ into the flux of
$\nabla\times\mathbf{E}$ through $S$. When the path and the surface stay
still, the time derivative of the flux acts only on $\mathbf{B}$, so it moves
inside the integral as a partial derivative. The two surface integrals are
equal for every surface, however small, so the integrands are equal at every
point. The result is the **point form** of Faraday's law: wherever
$\mathbf{B}$ changes with time, the electric field has a curl. When nothing
changes, the right side is zero and we recover Lesson 22's
$\nabla\times\mathbf{E} = 0$. The moving bar is not covered by this form,
because its path moves; its EMF comes from the magnetic force, as in the
previous frame.
::::

::::{frame} The Telegrapher's L′ Term
:class: math-under

:::{present}
<img src="../../viz/img/L33-coax-strip.svg"
     alt="A section of coaxial line in side view: current i to the right in the inner conductor and back in the shield, and a strip of length delta z between them. The path C runs counterclockwise around the strip: along the inner conductor from z to z plus delta z, across to the shield, back along the shield, and across to the inner conductor. The two short sides carry the voltages v of z and v of z plus delta z, and B points out of the page through the strip."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} We apply Faraday's law to a strip of coax of length $\Delta z$. Its edge $\class{q1}{C}$ runs counterclockwise, so $\hat{\mathbf{n}}$ points along $\class{q2}{\mathbf{B}}$.
:::
:::{step} The sides along the perfect conductors add nothing, because tangential $\mathbf{E}$ is zero there (Lesson 24). The short sides give the two voltages.
$$\oint_{\class{q1}{C}} \mathbf{E}\cdot d\mathbf{l} = v(z+\Delta z) - v(z)$$
:::
:::{step} Lesson 30 gave the flux through the strip as $L'\Delta z\ i$. Faraday's law sets the circulation equal to minus its rate of change.
:::
:::{step} We divide by $\Delta z$ and take the limit. This is Lesson 3's first telegrapher's equation, without its $R'$ term.
:class: result
$$-\frac{\partial v}{\partial z} = L'\frac{\partial i}{\partial t}$$
:::
:::{takeaway}
The series inductance in Lesson 3's lumped section is Faraday's law for the flux between the conductors.
:::

Lesson 30 defined inductance as flux per amp, $\Phi = Li$, and Faraday's law
turns that flux into a voltage. For a lumped inductor, a changing current
changes $\Phi$, and the EMF it induces appears across the terminals as
$v = L\ di/dt$, the circuit law; for a coil of $N$ turns, $\Phi$ counts the
flux linked by all the turns. A strip of coaxial line is the same statement
per unit length, with the inductance per meter $L'$ of Lesson 30. We take the
strip of the figure, of length $\Delta z$, and its edge $C$, in purple: out
along the inner conductor from $z$ to $z+\Delta z$, across to the shield,
back along the shield, and across to the inner conductor. With this direction
the right-hand rule makes the strip's normal $\hat{\boldsymbol{\phi}}$, out of
the page, the
direction of $\mathbf{B}$, in teal, so the flux is $L'\Delta z\ i$. The two sides along
perfect conductors contribute nothing, because the tangential electric field
at a conductor is zero (Lesson 24). The side from the inner conductor to the
shield at $z+\Delta z$ contributes the voltage $v(z+\Delta z)$ between them,
and the return side at $z$ contributes $-v(z)$. Faraday's law then gives

$$\begin{aligned} \oint_C \mathbf{E}\cdot d\mathbf{l} &= v(z+\Delta z) - v(z) \\ &= -\frac{\partial}{\partial t}\left(L'\Delta z\ i\right) \\ -\frac{\partial v}{\partial z} &= L'\frac{\partial i}{\partial t} \end{aligned}$$

where the last line divides by $\Delta z$ and takes the limit. Each of the two voltages is still a
voltage, although the fields change with time: $\mathbf{B}$ points along
$\hat{\boldsymbol{\phi}}$, so no flux passes through a surface that lies in one
transverse plane, and the integral of $\mathbf{E}$ from the inner conductor to
the shield is the same along every path in that plane. The result is the first
telegrapher's equation of Lesson 3, without
its $R'$ term. Conductors with resistance add an electric field along the two
long sides, and their contribution is the $R'\Delta z\ i$ that Lesson 3 put in
series with $L'$.
::::

::::{frame} Charge Continuity
:::{present}
<img src="../../viz/img/L33-continuity.svg"
     alt="A closed surface S with the current density J pointing outward across it all the way around, and the charge Q enclosed inside it."
     style="max-width: 420px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Lesson 27 said the current out of a closed surface $\class{q1}{S}$ drains the charge inside it. Today we keep that rate.
$$\oint_{\class{q1}{S}} \class{q2}{\mathbf{J}}\cdot d\mathbf{s} = -\frac{dQ_\text{encl}}{dt}$$
:::
:::{step} Lesson 17's divergence theorem turns the left side into a volume integral. The volume does not change, so the time derivative moves inside.
$$\int_V \nabla\cdot\class{q2}{\mathbf{J}}\ dv = -\int_V \frac{\partial\rho_v}{\partial t}\ dv$$
:::
:::{step} The equality holds for every volume, so the integrands are equal. This is the **continuity equation**.
:class: result
$$\nabla\cdot\class{q2}{\mathbf{J}} = -\frac{\partial\rho_v}{\partial t}$$
:::
:::{takeaway}
Where current diverges, the charge density falls. Where current converges, charge accumulates.
:::

Now we turn to Ampere's law, starting from the conservation of charge.
Lesson 27 said the current out of a closed surface equals the rate at which
the charge inside decreases, and then set that rate to zero for steady
currents. Here we keep it. The figure draws the closed surface in purple and
the current density that leaves it in teal, the colors Lesson 27 used. The
divergence theorem of Lesson 17 turns the
surface integral on the left into a volume integral of $\nabla\cdot\mathbf{J}$,
and with the volume held fixed, the time derivative moves inside the integral
on the right. The equality holds for every volume, so the integrands are
equal. This **continuity equation** says that wherever current converges,
charge accumulates, and wherever it diverges, the charge decreases.
::::

::::{frame} Two Surfaces Disagree
:class: figure-first

:::{present}
<img src="../../viz/img/L33-capacitor.svg"
     alt="A wire carrying current i into a parallel-plate capacitor. A closed path C circles the wire. The wire crosses a flat surface S1 inside C; a bag-shaped surface S2 with the same edge passes between the plates and the wire does not cross it."
     style="max-width: 900px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Ampere's law equates the circulation of $\mathbf{H}$ around $\class{q1}{C}$ to the current through any surface with that edge.
:::
:::{step} The wire crosses the flat surface $\class{q1}{S_1}$.
$$\int_{S_1} \mathbf{J}\cdot d\mathbf{s} = i$$
:::
:::{step} The bag $\class{q1}{S_2}$ passes between the plates, where no charge crosses it.
$$\int_{S_2} \mathbf{J}\cdot d\mathbf{s} = 0$$
:::
:::{step} The divergence of a curl is zero, but continuity makes $\nabla\cdot\mathbf{J}$ nonzero where charge accumulates.
:class: result
$$\nabla\cdot\mathbf{J} = -\frac{\partial\rho_v}{\partial t} \neq 0$$
:::
:::{takeaway}
The circulation around $C$ cannot equal both $i$ and zero, so the static law fails where charge accumulates.
:::

The static Ampere's law cannot hold while charge accumulates. Lesson 29
showed that the divergence of any curl is zero, so taking the divergence of
$\nabla\times\mathbf{H} = \mathbf{J}$ would require $\nabla\cdot\mathbf{J} = 0$:

$$\begin{aligned} \nabla\cdot\left(\nabla\times\mathbf{H}\right) &= 0 \\ \nabla\cdot\mathbf{J} &= -\frac{\partial\rho_v}{\partial t} \neq 0 \end{aligned}$$

The continuity equation says the second line holds wherever $\rho_v$ changes,
so the static law contradicts the conservation of charge there.

The capacitor shows the failure with two surfaces, drawn in purple with the
path they share. A current $i$ charges the
plates, and the path $C$ circles the wire. Ampere's law says the circulation
of $\mathbf{H}$ around $C$ equals the current through any surface bounded by
$C$. The wire crosses the flat surface $S_1$, which gives $i$. The bag
$S_2$ has the same edge, but it passes between the plates, where no charge
crosses it, and gives zero. The circulation around $C$ cannot equal both. In
Lesson 29's frame Any Surface Will Do, the two-surface argument worked because a steady current leaves
no charge inside the volume between the surfaces; here the charge on the
plate inside that volume grows.
::::

::::{frame} The Displacement Current
:class: chain

:::{step} We start from the continuity equation, which the static Ampere's law contradicts.
$$\nabla\cdot\mathbf{J} = -\frac{\partial\rho_v}{\partial t}$$
:::
:::{step} Gauss's law from Lesson 21, $\rho_v = \nabla\cdot\mathbf{D}$, replaces the charge density.
$$\nabla\cdot\mathbf{J} = -\frac{\partial}{\partial t}\left(\nabla\cdot\mathbf{D}\right)$$
:::
:::{step} We swap the order of the two derivatives and collect both terms under one divergence.
$$\nabla\cdot\left(\mathbf{J} + \frac{\partial\mathbf{D}}{\partial t}\right) = 0$$
:::
:::{step} This sum has zero divergence, so it can equal a curl. Maxwell added the **displacement current density** $\partial\mathbf{D}/\partial t$ to Ampere's law.
:class: result
$$\nabla\times\mathbf{H} = \mathbf{J} + \frac{\partial\mathbf{D}}{\partial t}$$
:::
:::{takeaway}
Between the capacitor's plates $D = Q/A$, so the displacement current through $S_2$ is $dQ/dt = i$, the same current that crosses $S_1$.
:::

Gauss's law supplies the missing term. Lesson 21 gave $\rho_v = \nabla\cdot\mathbf{D}$,
so the continuity equation becomes a statement that the sum of
$\mathbf{J}$ and $\partial\mathbf{D}/\partial t$ has zero divergence, with
the time derivative and the divergence taken in either order. That sum can
be the curl of $\mathbf{H}$ without contradiction. James Clerk Maxwell added
the term and called $\partial\mathbf{D}/\partial t$ the
**displacement current density**, in A/m², and the curl equation with it is
the **Ampere–Maxwell law**. The divergence argument shows
that continuity requires the term, and Lesson 35 shows that, with it, the equations
predict a wave that travels at the speed of light, which experiments
confirm. In integral form, through Stokes' theorem,

$$\oint_C \mathbf{H}\cdot d\mathbf{l} = \int_S \mathbf{J}\cdot d\mathbf{s} + \frac{d}{dt}\int_S \mathbf{D}\cdot d\mathbf{s}$$

for a surface that does not move. For the capacitor, the plates carry charge
$Q$ on area $A$, and Lesson 25 gave $D = \rho_s = Q/A$ between them, so the
displacement current through $S_2$ is $A\ d(Q/A)/dt = dQ/dt = i$. Both
surfaces now give the same circulation: the conduction
current crosses $S_1$, and the same current, as displacement current,
crosses $S_2$. The figure on the next frame draws the growing $\mathbf{D}$
that crosses $S_2$.
::::

::::{frame} Worked Example: Displacement Current in a Capacitor
:::{present}
<img src="../../viz/img/L33-displacement.svg"
     alt="The charging capacitor again: the current i in the wire crosses the flat surface S1, and the growing field D between the plates crosses the bag S2."
     style="max-width: 460px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} An air capacitor has $A = 10\ \text{cm}^2$, $d = 1$ mm, and $v = 10\sin\omega t$ V at 1 MHz. Its field is uniform.
$$E = \frac{v}{d} = 10^4\sin\omega t\ \ \text{V/m}$$
:::
:::{step} The displacement current density is the time derivative of $\class{q2}{D} = \epsilon_0 E$.
$$J_d = \epsilon_0\frac{\partial E}{\partial t} = 0.556\cos\omega t\ \ \text{A/m}^2$$
:::
:::{step} It crosses the bag $\class{q1}{S_2}$ over the plate area.
$$i_d = J_d A = 0.556\cos\omega t\ \ \text{mA}$$
:::
:::{step} The wire carries the same current through $\class{q1}{S_1}$, with $C = \epsilon_0 A/d = 8.85$ pF from Lesson 25.
:class: result
$$C\frac{dv}{dt} = \omega C V_0\cos\omega t = 0.556\cos\omega t\ \ \text{mA}$$
:::

:::{admonition} Worked example — the displacement current between the plates
:class: tip
A parallel-plate capacitor has plates of area $A = 10\ \text{cm}^2 = 10^{-3}\ \text{m}^2$
separated by $d = 1$ mm of air, and a 1 MHz source applies
$v = 10\sin\omega t$ V. Ignoring fringing, the field between the plates is
uniform, $E = v/d$, with amplitude $E_0 = 10/10^{-3} = 10^4$ V/m. The
displacement current density is

$$\begin{aligned} J_d &= \epsilon_0\frac{\partial E}{\partial t} = \epsilon_0\omega E_0\cos\omega t \\ \epsilon_0\omega E_0 &= 8.854\times10^{-12} \cdot 2\pi\times10^{6} \cdot 10^{4} \\ &= 0.556\ \text{A/m}^2 \end{aligned}$$

The displacement current density is $0.556\cos\omega t$ A/m², and over the
plate area the displacement current is $0.556$ mA in amplitude.
The capacitance from Lesson 25 is $C = \epsilon_0 A/d = 8.85$ pF, and the
current in the wire is $C\ dv/dt = \omega C V_0\cos\omega t$, with amplitude
$2\pi \times 10^6 \times 8.85 \times 10^{-12} \times 10 = 0.556$ mA, where
$V_0 = 10$ V is the amplitude of the source. The
current in the wire continues across the gap as displacement current, with
the same value. The figure draws $\mathbf{D}$ in teal and the path and its two
surfaces in purple: the conduction current crosses $S_1$, and the
displacement current crosses $S_2$.
:::
::::

::::{frame} Conduction or Displacement Current?
:class: figure-first

:::{present}
<img src="../../viz/img/L33-ratio.svg"
     alt="The ratio of conduction to displacement current, sigma over omega epsilon, against frequency on logarithmic axes. Copper and seawater fall in proportion to one over frequency, and copper stays far above one. Seawater crosses one at 0.89 gigahertz. Polyethylene stays at two ten-thousandths."
     style="max-width: 900px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} A field $E = E_0\cos\omega t$ in a material drives a conduction current, from Lesson 27, and a displacement current.
$$\begin{aligned} J_c &= \sigma E_0\cos\omega t \\ J_d &= -\omega\epsilon E_0\sin\omega t \end{aligned}$$
:::
:::{step} Their amplitudes compare as one ratio, which falls as the frequency rises.
$$\frac{\sigma E_0}{\omega\epsilon E_0} = \frac{\sigma}{\omega\epsilon}$$
:::
:::{step} A ratio much greater than one makes the material a good conductor. A ratio much less than one makes it a good insulator.
:::
:::{step} Copper conducts at every frequency we use. Seawater changes sides at 0.89 GHz, and RG-58's polyethylene stays at its loss tangent, $2\times10^{-4}$.
:class: result
:::

In a material with conductivity $\sigma$, a sinusoidal field drives two
currents. The conduction current density is $\sigma E_0\cos\omega t$, from
Lesson 27, and the displacement current density is
$\epsilon\ \partial E/\partial t = -\omega\epsilon E_0\sin\omega t$. Their
amplitudes compare as $\sigma/(\omega\epsilon)$, the ratio Lesson 27 used to
give its conductor and insulator thresholds a meaning. Where the ratio is much
greater than one, the material behaves as a good conductor at that frequency;
where it is much less than one, it behaves as a good insulator; near one it is
neither. The figure plots the ratio against frequency, and the table lists four
points on it.

| Material | Frequency | $\sigma/(\omega\epsilon)$ |
| :-- | :-- | :-- |
| Copper | 100 MHz | $1.0\times10^{10}$ |
| Seawater | 1 MHz | $8.9\times10^{2}$ |
| Seawater | 1 GHz | $0.89$ |
| RG-58 polyethylene | 100 MHz | $2\times10^{-4}$ |

In copper at 100 MHz,
conduction exceeds displacement by ten orders of magnitude, so copper is a
good conductor at every frequency this course uses. Seawater, with
$\sigma = 4$ S/m and $\epsilon_r = 81$, is a good conductor at 1 MHz and
nearer an equal mix at 1 GHz; the two currents are equal at
$f = \sigma/(2\pi\epsilon) = 0.89$ GHz. The polyethylene in RG-58 has the
effective conductivity $\omega\epsilon\tan\delta$ that Lesson 27 derived from
its loss, so its ratio is the loss tangent of Lesson 5, $2 \times 10^{-4}$, at
every frequency:
the polyethylene is a good insulator, and almost all of its current is
displacement current.
::::

::::{frame} Relaxation Time
:::{present}
<img src="../../viz/img/L33-relaxation.svg"
     alt="Free charge density inside a material against time, falling exponentially from one to 0.37 at one relaxation time and nearly zero by four relaxation times"
     style="max-width: 440px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} In a uniform material, Ohm's law $\mathbf{J} = \sigma\mathbf{E}$ and $\mathbf{D} = \epsilon\mathbf{E}$ tie the current to the charge through Gauss's law.
$$\nabla\cdot\mathbf{J} = \frac{\sigma}{\epsilon}\nabla\cdot\mathbf{D} = \frac{\sigma}{\epsilon}\rho_v$$
:::
:::{step} The continuity equation then says the charge density at each point falls at a rate proportional to itself.
$$\frac{\partial\rho_v}{\partial t} = -\frac{\sigma}{\epsilon}\rho_v$$
:::
:::{step} The solution is an exponential decay. Its time constant is the **relaxation time**.
:class: result
$$\rho_v(t) = \rho_0\ e^{-t/\tau_r}, \qquad \class{q1}{\tau_r = \frac{\epsilon}{\sigma}}$$
:::
:::{takeaway}
After one $\tau_r$, 37% of the charge remains. The current carries the rest to the surface, which is why Lesson 24 put a conductor's free charge there.
:::

The continuity equation also says what happens to free charge placed inside
a material. In a uniform material, $\sigma$ and $\epsilon$ are constants,
Ohm's law from Lesson 27 gives $\mathbf{J} = \sigma\mathbf{E}$, and
$\mathbf{D} = \epsilon\mathbf{E}$, so the divergence of $\mathbf{J}$ is
$\sigma/\epsilon$ times the divergence of $\mathbf{D}$, which Gauss's law
makes $\rho_v$. The continuity equation then says that the charge density at
each point decreases at a rate proportional to itself. The solution is an
exponential decay with time constant $\tau_r = \epsilon/\sigma$, the
**relaxation time**, marked in purple on the figure: after one $\tau_r$, 37% of the charge remains, and after
$4\tau_r$, 2%. The subscript keeps it apart from the transmission coefficient
$\tau$ of Lessons 6 and 38. The charge does not vanish; the current carries it to the
material's surface, where it stays. This is why Lesson 24 could put the free
charge of a conductor on its surface. The ratio of the previous frame is
$\sigma/(\omega\epsilon) = 1/(\omega\tau_r)$, so a material behaves as a good
conductor at frequencies whose period is much longer than its relaxation
time.
::::

::::{frame} Relaxation Times of Real Materials
:class: figure-first

:::{present}
<img src="../../viz/img/L33-relax-scale.svg"
     alt="A logarithmic time axis from attoseconds to years. Copper sits at 1.5 times ten to the minus 19 seconds, seawater at 0.18 nanoseconds, distilled water at 0.12 milliseconds, and polystyrene at 26 days. A separate mark shows the collision time in copper, about 24 femtoseconds."
     style="max-width: 1100px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Ohm's law gives copper $1.5\times10^{-19}$ s, but it cannot describe a change faster than one collision, $2.4\times10^{-14}$ s.
:::
:::{step} Seawater relaxes in 0.18 ns, and $1/(2\pi\tau_r) = 0.89$ GHz is its crossover frequency.
:::
:::{step} Distilled water has about a millionth of seawater's conductivity and takes 0.12 ms.
:::
:::{step} Polystyrene holds its charge for 26 days, which is why a charged insulator stays charged.
:class: result
:::
:::{takeaway}
The relaxation time spans 25 orders of magnitude. Since $\sigma/(\omega\epsilon) = 1/(\omega\tau_r)$, a material is a good conductor when the period is much longer than $\tau_r$.
:::

The figure places four materials on one logarithmic time axis, and the table
lists the values behind it.

| Material | $\sigma$ (S/m) | $\epsilon_r$ | $\tau_r = \epsilon/\sigma$ |
| :-- | :-- | :-- | :-- |
| Copper | $5.8\times10^{7}$ | 1 | $1.5\times10^{-19}$ s |
| Seawater | $4$ | 81 | $1.8\times10^{-10}$ s |
| Distilled water | $6\times10^{-6}$ | 80 | $1.2\times10^{-4}$ s |
| Polystyrene | $10^{-17}$ | 2.56 | $2.3\times10^{6}$ s |

The relaxation time spans 25 orders of magnitude across ordinary materials.
For copper, $\tau_r = 8.854\times10^{-12}/(5.8\times10^{7}) = 1.5\times10^{-19}$ s.
That number comes from Ohm's law, and Ohm's law is an average over many
collisions: Lesson 27 found that an electron in copper collides every
$2.4\times10^{-14}$ s, so Ohm's law cannot describe a change faster than one
collision. The true time for copper to move its charge to the surface is
therefore of the order of the collision time, the open circle on the figure. Either way the charge reaches
the surface far faster than the period of any signal in this course.
Seawater relaxes in 0.18 ns, and $1/(2\pi\tau_r) = 0.89$ GHz is the
crossover of the previous frame. A charge placed inside polystyrene, with
$\tau_r = 2.56 \times 8.854\times10^{-12}/10^{-17} = 2.3\times10^{6}$ s, stays
in place for about 26 days, which is why a charged insulator holds its
charge.
::::

::::{frame} Example Problem: Two Currents in a Lossy Dielectric
:::{present}
A material with $\epsilon_r = 6$ and $\sigma = 5\times10^{-3}$ S/m carries $E = 20\cos(2\pi\times10^7\ t)$ V/m.

Find the conduction and displacement current densities, the amplitude of their sum, and the relaxation time.
:::

:::{admonition} Example problem — solution
:class: tip
The field oscillates at 10 MHz, so the angular frequency and the permittivity
are

$$\begin{aligned} \omega &= 2\pi\times10^7 = 6.283\times10^7\ \text{rad/s} \\ \epsilon &= 6 \times 8.854\times10^{-12} = 5.312\times10^{-11}\ \text{F/m} \end{aligned}$$

Ohm's law from Lesson 27 gives the conduction current density, which follows
the field:

$$\begin{aligned} J_c &= \sigma E \\ &= 5\times10^{-3} \times 20\cos\omega t \\ &= 0.100\cos\omega t\ \ \text{A/m}^2 \end{aligned}$$

The displacement current density is the time derivative of $D = \epsilon E$:

$$\begin{aligned} J_d &= \epsilon\frac{\partial E}{\partial t} \\ &= -\omega\epsilon E_0\sin\omega t \\ &= -\left(6.283\times10^7 \times 5.312\times10^{-11} \times 20\right)\sin\omega t \\ &= -0.0668\sin\omega t\ \ \text{A/m}^2 \end{aligned}$$

The ratio of the two amplitudes is

$$\frac{\sigma}{\omega\epsilon} = \frac{0.100}{0.0668} = 1.50$$

so at 10 MHz this material is neither a good conductor nor a good insulator.

The two currents are a quarter period apart, so their amplitudes do not add
directly. A cosine and a sine of the same frequency combine as

$$A\cos\omega t - B\sin\omega t = \sqrt{A^2 + B^2}\ \cos\left(\omega t + \tan^{-1}\frac{B}{A}\right)$$

which gives

$$\begin{aligned} \sqrt{0.100^2 + 0.0668^2} &= 0.120\ \text{A/m}^2 \\ \tan^{-1}\frac{0.0668}{0.100} &= 33.7^\circ \end{aligned}$$

The total current density is $0.120\cos(\omega t + 33.7^\circ)$ A/m², and
this total is the right side of the Ampere–Maxwell law. The relaxation time
is

$$\tau_r = \frac{\epsilon}{\sigma} = \frac{5.312\times10^{-11}}{5\times10^{-3}} = 1.06\times10^{-8}\ \text{s}$$

or 10.6 ns. The Relaxation Time frame showed that the ratio of the two
currents is $1/(\omega\tau_r)$, and we check the two results against each
other:

$$\frac{1}{\omega\tau_r} = \frac{1}{6.283\times10^7 \times 1.06\times10^{-8}} = 1.50$$
:::
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| Lenz's law | The induced current opposes the change in flux | sets the sign |
| Faraday's law | EMF around $C$ is minus the rate of change of flux | $\oint_C \mathbf{E}\cdot d\mathbf{l} = -d\Phi/dt$ |
| Point form | Path and surface fixed | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ |
| Moving bar | Force $q\mathbf{v}\times\mathbf{B}$ on the charges | EMF $= vB\ell$ |
| Telegrapher's $L'$ | Faraday's law on a strip of coax | $-\partial v/\partial z = L'\ \partial i/\partial t$ |
| Continuity | Conservation of charge | $\nabla\cdot\mathbf{J} = -\partial\rho_v/\partial t$ |
| Ampere–Maxwell law | Displacement current, required by continuity and Gauss's law | $\nabla\times\mathbf{H} = \mathbf{J} + \partial\mathbf{D}/\partial t$ |
| Conduction vs. displacement | Ratio of amplitudes | $\sigma/(\omega\epsilon)$ |
| Relaxation time | Free charge decays to the surface | $\tau_r = \epsilon/\sigma$ |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L33_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L33_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 34**: the four laws with today's two changes are Maxwell's equations.
- **Lesson 35**: in a region with no charge or current, they combine into a wave equation.
:::

Today Faraday's law gave the electric field a curl wherever the magnetic
field changes, and the displacement current gave the magnetic field a curl
wherever the electric field changes. Lesson 34 collects Gauss's law, Gauss's
law for magnetism, Faraday's law, and Ampere's law with the displacement
current, the Ampere–Maxwell law, into Maxwell's equations, works examples with them, and explains the
transformer. With each changing field producing the other, Lesson 35 shows
that the two can sustain each other far from any source, as a wave.

Before Lesson 34, read sections 8.3, 8.8, and 8.9 of Ellingson,
*Electromagnetics*, Vol. 1.
::::
