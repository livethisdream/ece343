---
frame_view: true
---

# L40 - Oblique Incidence II

::::{frame}
:class: title-frame title-art

<h1 class="frame-title">Oblique Incidence II</h1>

<div class="title-rule"></div>

Today we find the TM coefficients, the angle where TM reflection vanishes, and the angle past which every wave reflects.

Module 4: Dynamic Fields · Lesson 40

<div class="title-hero"><img src="../../viz/img/L40-hero.svg" alt=""></div>
::::

::::{frame} Learning Objectives

<ol class="lo-list" style="--module: '9'; counter-reset: lo 4">
  <li>I can determine the reflection and transmission of UPW at a boundary for Transverse Electric (TE) and Transverse Magnetic (TM) waves, using boundary conditions.</li>
</ol>

:::{depth}
Lesson 39 split a plane wave that meets a boundary at an angle into a TE part
and a TM part, found the directions of the reflected and transmitted waves
from phase matching, and derived the TE coefficients. Today we derive the TM
coefficients the same way. Two results follow that the TE wave does not have.
At one angle, the **Brewster angle**, the TM wave does not reflect at all. And
when a wave in a material with a larger refractive index meets the boundary
beyond the **critical angle**, Snell's law has no real answer, and all of
the incident power reflects. Both angles are measurable at the bench, which is what
Lesson 41's lab does.
:::
::::

::::{frame} Where We Were
:::{present}
| Lesson 39, at any angle | |
| :-- | :-- |
| Law of reflection | $\theta_r = \theta_i$ |
| Snell's law | $n_1\sin\theta_i = n_2\sin\theta_t$ |
| TE reflection | $\Gamma_\text{TE} = \dfrac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t}$ |
| TE transmission | $\tau_\text{TE} = 1 + \Gamma_\text{TE}$ |
:::

Lesson 39 put the boundary at $z = 0$, with medium 1 at $z < 0$ and the plane
of incidence in the $xz$ plane. Phase matching, the requirement that all three
waves vary at the same rate along the boundary, gave the law of reflection
and Snell's law, with the refractive index $n = \sqrt{\mu_r\epsilon_r}$. Both
hold for any polarization. The tangential boundary conditions of Lessons 24
and 31 then gave the TE reflection and transmission coefficients, which reduce
to Lesson 38's at normal incidence. For a wave in air striking acrylic,
$n_2 = 1.49$, at $45^\circ$, the TE coefficient was $\Gamma_\text{TE} = -0.299$.
::::

::::{frame} The Fields of a TM Wave
:class: big-figure

:::{present}
<img src="../../viz/img/L40-tm-incident.svg"
     alt="The plane of incidence: the boundary, the normal, and the incident, reflected, and transmitted wave vectors at their angles from the normal. The incident and transmitted magnetic fields point out of the page. Each electric field lies in the page, perpendicular to its wave vector, and the incident electric field makes the angle theta i with the boundary. The reflected wave appears in light gray."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} In a TM wave, $\class{q1}{\widetilde{\mathbf{H}}}$ is perpendicular to the plane of incidence. We take the incident one along $+\hat{\mathbf{y}}$, out of the page.
:::
:::{step} $\class{q2}{\widetilde{\mathbf{E}}_i}$ lies in the plane, perpendicular to $\hat{\mathbf{k}}_i$, so it makes the angle $\theta_i$ with the boundary.
$$\class{q2}{\widetilde{\mathbf{E}}_i} = E_0\left(\hat{\mathbf{x}}\cos\theta_i - \hat{\mathbf{z}}\sin\theta_i\right)e^{-j\psi_i}$$
:::
:::{step} The right-hand rule checks the pair: fingers along $\hat{\mathbf{k}}_i$ curl toward $\class{q2}{\widetilde{\mathbf{E}}_i}$, and the thumb points out of the page.
$$\class{q1}{\widetilde{\mathbf{H}}_i} = \frac{\hat{\mathbf{k}}_i\times\class{q2}{\widetilde{\mathbf{E}}_i}}{\eta_1} = \hat{\mathbf{y}}\ \frac{E_0}{\eta_1}\ e^{-j\psi_i}$$
:::
:::{step} The transmitted wave has the same form, with $\theta_t$, $\beta_2$, $\eta_2$, and the amplitude $\tau_\text{TM}E_0$.
:class: result
:::

The phases $\psi_i$, $\psi_r$, and $\psi_t$ are Lesson 39's; for example,
$\psi_i = \beta_1\left(x\sin\theta_i + z\cos\theta_i\right)$. In a TM wave the
magnetic field is perpendicular to the plane of incidence,
along $\pm\hat{\mathbf{y}}$, and the electric field lies in the plane. The
figure draws the plane of incidence with the three wave vectors in navy, each
electric field in teal, and each magnetic field in purple, as a dot where it
points out of the page. The incident electric field must be perpendicular to
$\hat{\mathbf{k}}_i = \hat{\mathbf{x}}\sin\theta_i + \hat{\mathbf{z}}\cos\theta_i$,
and $\hat{\mathbf{x}}\cos\theta_i - \hat{\mathbf{z}}\sin\theta_i$ is: their dot
product is $\sin\theta_i\cos\theta_i - \cos\theta_i\sin\theta_i = 0$. Because
$\hat{\mathbf{k}}_i$ makes the angle $\theta_i$ with the normal, the field
perpendicular to it makes the same angle with the boundary, which the figure
marks. The magnetic field again comes from Lesson 37's
$\widetilde{\mathbf{H}} = \hat{\mathbf{k}}\times\widetilde{\mathbf{E}}/\eta$:

$$\begin{aligned} &\left(\hat{\mathbf{x}}\sin\theta_i + \hat{\mathbf{z}}\cos\theta_i\right) \\ &\qquad\times\left(\hat{\mathbf{x}}\cos\theta_i - \hat{\mathbf{z}}\sin\theta_i\right) \\ &\qquad = \hat{\mathbf{y}}\sin^2\theta_i + \hat{\mathbf{y}}\cos^2\theta_i = \hat{\mathbf{y}} \end{aligned}$$

using $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$ and
$\hat{\mathbf{z}}\times\hat{\mathbf{x}} = \hat{\mathbf{y}}$. The right-hand
rule gives the same direction on the figure: with the fingers of the right
hand along $\hat{\mathbf{k}}_i$ and curling toward
$\widetilde{\mathbf{E}}_i$, the thumb points out of the page. The transmitted
wave has the same form with $\theta_t$, $\beta_2$, $\eta_2$, and amplitude
$\tau_\text{TM}E_0$.
::::

::::{frame} The TM Sign Convention
:class: big-figure

:::{present}
<img src="../../viz/img/L40-tm-fields.svg"
     alt="The plane of incidence with all three waves of a TM wave. The magnetic field of the incident and transmitted waves points out of the page and that of the reflected wave into the page. Each electric field lies in the page, perpendicular to its wave vector. Dashed arrows show that the parts of the incident and reflected electric fields along the boundary both point toward plus x."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} The reflected $\class{q2}{\widetilde{\mathbf{E}}_r}$ is perpendicular to $\hat{\mathbf{k}}_r$, which leaves two opposite directions to call positive.
:::
:::{step} We choose the one whose part along the boundary, dashed in the figure, points the same way as the incident field's.
$$\class{q2}{\widetilde{\mathbf{E}}_r} = \Gamma_\text{TM}E_0\left(\hat{\mathbf{x}}\cos\theta_i + \hat{\mathbf{z}}\sin\theta_i\right)e^{-j\psi_r}$$
:::
:::{step} By the right-hand rule, fingers along $\hat{\mathbf{k}}_r$ curl toward $\class{q2}{\widetilde{\mathbf{E}}_r}$ and the thumb points into the page, so $\class{q1}{\widetilde{\mathbf{H}}_r}$ is along $-\hat{\mathbf{y}}$.
:class: result
$$\class{q1}{\widetilde{\mathbf{H}}_r} = -\hat{\mathbf{y}}\ \frac{\Gamma_\text{TM}E_0}{\eta_1}\ e^{-j\psi_r}$$
:::
:::{takeaway}
A positive $\Gamma_\text{TM}$ means the tangential electric fields add at the boundary, and at normal incidence $\Gamma_\text{TM}$ becomes Lesson 38's $\Gamma$.
:::

For the TE wave, the reflected electric field could only point along
$\pm\hat{\mathbf{y}}$, and we took $+\hat{\mathbf{y}}$ as its reference
direction. For the TM wave, the reflected electric field lies in the plane of
incidence, perpendicular to $\hat{\mathbf{k}}_r = \hat{\mathbf{x}}\sin\theta_i - \hat{\mathbf{z}}\cos\theta_i$,
and there are two opposite directions to call positive. We choose the one
whose component along the boundary, $\hat{\mathbf{x}}\cos\theta_i$, points the
same way as the incident field's; the figure draws both components as dashed
arrows. With this choice, a positive
$\Gamma_\text{TM}$ means the reflected and incident tangential electric fields
add at the boundary, and at normal incidence $\Gamma_\text{TM}$ becomes Lesson
38's $\Gamma$. The magnetic field follows from

$$\hat{\mathbf{k}}_r\times\left(\hat{\mathbf{x}}\cos\theta_i + \hat{\mathbf{z}}\sin\theta_i\right) = -\hat{\mathbf{y}}$$

so the reflected $\widetilde{\mathbf{H}}$ points into the page, which the
figure draws as a cross. The figure shows every field for positive
$\Gamma_\text{TM}$ and $\tau_\text{TM}$; a negative coefficient reverses that
wave's two fields together. This is the convention of Ellingson's section 5.7. Some optics texts choose the other reference direction for the
reflected electric field, which reverses the sign of $\Gamma_\text{TM}$; the
magnitude, and every power fraction, is the same in both.
::::

::::{frame} The TM Boundary Conditions
:class: compare

:::{step} The tangential $\class{q2}{\widetilde{\mathbf{E}}}$ is the $x$ component. The incident and reflected parts in medium 1 equal the transmitted part in medium 2.
<img src="../../viz/img/L40-bc-e.svg"
     alt="Just above the boundary, two arrows along plus x: E zero cosine theta i from the incident wave and Gamma E zero cosine theta i from the reflected wave. Just below it, one arrow along plus x: tau E zero cosine theta t.">

$$\cos\theta_i\left(1 + \Gamma_\text{TM}\right) = \cos\theta_t\ \tau_\text{TM}$$
:::
:::{step} The tangential $\class{q1}{\widetilde{\mathbf{H}}}$ is the whole field, along $\hat{\mathbf{y}}$. The reflected field points into the page, so it subtracts.
:class: result
<img src="../../viz/img/L40-bc-h.svg"
     alt="Just above the boundary, the incident magnetic field E zero over eta 1 out of the page and the reflected one, Gamma E zero over eta 1, into the page. Just below it, the transmitted field tau E zero over eta 2 out of the page.">

$$\frac{1}{\eta_1}\left(1 - \Gamma_\text{TM}\right) = \frac{1}{\eta_2}\ \tau_\text{TM}$$
:::
:::{takeaway}
Phase matching makes every exponential on the boundary the same, so it divides out with $E_0$, and both conditions hold at every $x$.
:::

Phase matching cancels the common exponential factor in each condition. The
tangential electric field is now the $x$ component. In medium 1 it is
$E_0\cos\theta_i$ from the incident wave plus $\Gamma_\text{TM}E_0\cos\theta_i$
from the reflected wave; in medium 2 it is $\tau_\text{TM}E_0\cos\theta_t$.
Dividing by $E_0$ gives the first condition. The tangential magnetic field is
the whole magnetic field, along $\hat{\mathbf{y}}$: $E_0/\eta_1$ from the
incident wave and $-\Gamma_\text{TM}E_0/\eta_1$ from the reflected wave in
medium 1, and $\tau_\text{TM}E_0/\eta_2$ in medium 2. Dividing by $E_0$ gives
the second. Each panel draws the three terms of its condition on the two
sides of the boundary. As in Lesson 39, phase matching makes every exponential
on the boundary the same, so both conditions hold at every $x$.
::::

::::{frame} The TM Coefficients
:class: chain

:::{step} The magnetic condition gives $\tau_\text{TM}$ in terms of $\Gamma_\text{TM}$.
$$\tau_\text{TM} = \frac{\eta_2}{\eta_1}\left(1 - \Gamma_\text{TM}\right)$$
:::
:::{step} We substitute it into the electric condition and multiply by $\eta_1$, which leaves one unknown.
$$\eta_1\cos\theta_i\left(1 + \Gamma_\text{TM}\right) = \eta_2\cos\theta_t\left(1 - \Gamma_\text{TM}\right)$$
:::
:::{step} Collecting the $\Gamma_\text{TM}$ terms gives the reflection coefficient.
$$\Gamma_\text{TM} = \frac{\eta_2\cos\theta_t - \eta_1\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}$$
:::
:::{step} Then $1 - \Gamma_\text{TM}$, multiplied by $\eta_2/\eta_1$, gives the transmission coefficient.
:class: result
$$\tau_\text{TM} = \frac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}$$
:::
:::{takeaway}
At normal incidence both reduce to Lesson 38's. Here $\tau_\text{TM}$ is not $1 + \Gamma_\text{TM}$, because only the tangential part of each electric field has to match.
:::

The second condition gives $\tau_\text{TM} = (\eta_2/\eta_1)(1 - \Gamma_\text{TM})$.
Substituting it into the first and multiplying by $\eta_1$ leaves one
equation with one unknown. Expanding gives

$$\begin{aligned} &\eta_1\cos\theta_i + \eta_1\cos\theta_i\ \Gamma_\text{TM} \\ &\qquad = \eta_2\cos\theta_t - \eta_2\cos\theta_t\ \Gamma_\text{TM} \end{aligned}$$

and collecting the $\Gamma_\text{TM}$ terms gives the reflection coefficient.
Then

$$1 - \Gamma_\text{TM} = \frac{2\eta_1\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}$$

and multiplying by $\eta_2/\eta_1$ gives the transmission coefficient. Unlike
the TE case, $\tau_\text{TM}$ is not $1 + \Gamma_\text{TM}$: the first condition
gives $\tau_\text{TM} = (1 + \Gamma_\text{TM})\cos\theta_i/\cos\theta_t$, because
only the tangential part of each electric field has to match. At normal
incidence both cosines are one and the TM coefficients reduce to Lesson 38's,
as the TE coefficients did. For air into acrylic at $45^\circ$, with
$\theta_t = 28.33^\circ$, $\eta_1 = 376.7\ \Omega$, and $\eta_2 = 252.8\ \Omega$,
$\Gamma_\text{TM} = -0.090$ and $\tau_\text{TM} = 0.731$. The TM wave reflects
$0.8\%$ of its power, against the TE wave's $9.0\%$.
::::

::::{frame} The Brewster Angle
:class: chain

:::{step} The numerator of $\Gamma_\text{TM}$ is a difference, so it can vanish.
$$\eta_2\cos\theta_t = \eta_1\cos\theta_i$$
:::
:::{step} For nonmagnetic materials $\eta = \eta_0/n$, and the condition becomes one between the indices.
$$n_1\cos\theta_t = n_2\cos\theta_i$$
:::
:::{step} We square it and use Snell's law for $\cos^2\theta_t$, writing $r = n_2/n_1$ and $s = \sin^2\theta_i$.
$$1 - \frac{s}{r^2} = r^2\left(1 - s\right)$$
:::
:::{step} Solving for $s$ gives the sine of the angle, and $1 - s$ gives its cosine.
$$\sin^2\theta_i = \frac{r^2}{1 + r^2}, \qquad \cos^2\theta_i = \frac{1}{1 + r^2}$$
:::
:::{step} Their ratio is $r^2$. The angle that satisfies it is the **Brewster angle** $\theta_B$.
:class: result
$$\tan\theta_B = \frac{n_2}{n_1}$$
:::
:::{takeaway}
At $\theta_B$, Snell's law gives $\sin\theta_t = \cos\theta_B$, so $\theta_B + \theta_t = 90^\circ$.
:::

The numerator of $\Gamma_\text{TM}$ is a difference, so it can vanish:
$\Gamma_\text{TM} = 0$ when $\eta_2\cos\theta_t = \eta_1\cos\theta_i$. For
nonmagnetic materials, $\mu_1 = \mu_2 = \mu_0$, $\eta = \eta_0/n$, and the
condition becomes
$n_1\cos\theta_t = n_2\cos\theta_i$. Snell's law gives
$\sin\theta_t = (n_1/n_2)\sin\theta_i$, so
$\cos^2\theta_t = 1 - (n_1/n_2)^2\sin^2\theta_i$. Squaring the condition and
substituting, with $r = n_2/n_1$ and $s = \sin^2\theta_i$,

$$\begin{aligned} 1 - \frac{s}{r^2} &= r^2\left(1 - s\right) \\ s\left(\frac{1}{r^2} - r^2\right) &= 1 - r^2 \\ s &= \frac{r^2}{1 + r^2} \end{aligned}$$

using $1/r^2 - r^2 = (1 - r^2)(1 + r^2)/r^2$. Then
$\cos^2\theta_i = 1/(1 + r^2)$, and the ratio gives $\tan^2\theta_i = r^2$:
the **Brewster angle** is $\theta_B = \tan^{-1}(n_2/n_1)$. At that angle
$\sin\theta_B = r\cos\theta_B$, so Snell's law gives
$\sin\theta_t = \sin\theta_B/r = \cos\theta_B$, which means
$\theta_t = 90^\circ - \theta_B$. For air into acrylic,
$\theta_B = \tan^{-1}1.49 = 56.1^\circ$ and $\theta_t = 33.9^\circ$.
::::

::::{frame} At the Brewster Angle
:class: big-figure

:::{present}
<img src="../../viz/img/L40-brewster.svg"
     alt="A wave containing TE and TM parts strikes acrylic at the Brewster angle, 56.1 degrees. The transmitted ray is at 33.9 degrees, and a right-angle mark shows the reflected and transmitted rays 90 degrees apart. On the incident and transmitted rays a dot marks the TE electric field, out of the page, and a short arrow marks the TM electric field, in the page. The reflected ray carries only the dot."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} For air into acrylic, $\theta_B = \tan^{-1}1.49 = 56.1^\circ$, and the transmitted ray travels at $\theta_t = 33.9^\circ$.
:::
:::{step} The reflected and transmitted rays are $\class{q1}{90^\circ}$ apart.
:::
:::{step} The TM part, whose $\class{q2}{\widetilde{\mathbf{E}}}$ lies in the page, does not reflect. The reflected wave is purely TE, with $\class{q2}{\widetilde{\mathbf{E}}}$ out of the page.
:::
:::{step} The TE part still reflects: $\Gamma_\text{TE} = -0.379$ at this angle, so $14.4\%$ of the TE power reflects.
:class: result
:::
:::{takeaway}
The TE wave has no such angle: $\Gamma_\text{TE} = 0$ would require $n_1 = n_2$.
:::

At the Brewster angle the reflected and transmitted rays are perpendicular,
which the figure marks in purple. The figure marks each ray's electric field
in teal: a dot for the TE part, which points out of the page, and a short
arrow for the TM part, which lies in the page.
A wave that contains both polarizations, such as sunlight or the light from a
lamp, reflects only its TE part, so the electric field of the reflected light
lies perpendicular to the plane of incidence. The TE wave has no
such angle. Setting $\Gamma_\text{TE} = 0$ for nonmagnetic materials requires
$n_1\cos\theta_i = n_2\cos\theta_t$; squaring Snell's law,
$n_1^2\sin^2\theta_i = n_2^2\sin^2\theta_t$, and adding the square of this
condition gives $n_1^2 = n_2^2$, which holds only when the two materials are
the same. A wave leaving acrylic for air has its own Brewster angle,
$\tan^{-1}(1/1.49) = 33.9^\circ$, which is the transmitted angle above: the TM
wave passes through the boundary without reflection in both directions.
::::

::::{frame} Reflection of Both Polarizations
:class: viz-frame

:::{present}
<iframe src="../../viz/fresnel.html"
        width="100%" height="511"
        style="border: 1px solid #cddce9; border-radius: 6px;"
        loading="lazy"
        title="A ray diagram and the magnitudes or phases of the TE and TM reflection coefficients against the angle of incidence, for relative permittivities set by sliders, with the Brewster and critical angles marked"
        data-autosize>
</iframe>
:::

The widget computes both reflection coefficients from today's formulas for two
nonmagnetic materials. The plot shows $\vert\Gamma_\text{TE}\vert$ and
$\vert\Gamma_\text{TM}\vert$ against the angle of incidence, with the Brewster
angle marked; **Show phase** plots their angles instead, and the
vertical axis label changes to match. In the ray diagram, tags name the TE
and TM reflected rays, and the width of each grows with the power it
carries. The default
is air over acrylic, $\epsilon_{r2} = 2.22$, at $45^\circ$, where the readouts
match the example: $\Gamma_\text{TE} = 0.299\angle 180^\circ$ and
$\Gamma_\text{TM} = 0.090\angle 180^\circ$. Drag $\theta_i$ through
$56.1^\circ$ and watch the TM ray thin to a hairline and the phase of $\Gamma_\text{TM}$ jump
from $180^\circ$ to $0^\circ$ as the coefficient passes through zero. Then turn
on **Swap media**, so the wave starts in the acrylic. Past $42.2^\circ$ the
transmitted ray disappears and both magnitudes reach one.
::::

::::{frame} The Critical Angle
:class: math-under

:::{present}
<img src="../../viz/img/L40-critical.svg"
     alt="Three rays in acrylic striking air at 30 degrees, at the critical angle, and at 50 degrees. The 30 degree ray bends away from the normal to 48.2 degrees in the air, the ray at the critical angle leaves along the boundary, and the 50 degree ray reflects at 50 degrees with no transmitted ray."
     style="max-width: 560px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} When $n_1 > n_2$, Snell's law bends the transmitted ray away from the normal: the $30^\circ$ ray leaves at $48.2^\circ$.
$$\sin\theta_t = \frac{n_1}{n_2}\sin\theta_i$$
:::
:::{step} At the **critical angle** $\class{q1}{\theta_c}$, $\sin\theta_t = 1$, and the transmitted ray travels along the boundary.
$$\class{q1}{\theta_c} = \sin^{-1}\frac{n_2}{n_1}$$
:::
:::{step} For acrylic into air, $\theta_c = \sin^{-1}(1/1.49) = 42.2^\circ$.
:::
:::{step} Past $\theta_c$, $\sin\theta_t > 1$, and no real angle satisfies Snell's law. The $50^\circ$ ray has no transmitted ray.
:class: result
:::

When the wave starts in the material with the larger refractive index,
$n_1 > n_2$, Snell's law,

$$\sin\theta_t = \frac{n_1}{n_2}\sin\theta_i$$

bends the transmitted wave away from the normal, as the $30^\circ$ ray in the
figure shows: it leaves the acrylic at $48.2^\circ$. As
$\theta_i$ grows, $\theta_t$ reaches $90^\circ$, and the transmitted wave
travels along the boundary. That happens at the **critical angle**, where
$\sin\theta_t = 1$: $n_1\sin\theta_c = n_2$. The figure draws that ray in
purple. For acrylic into air,
$\theta_c = \sin^{-1}(1/1.49) = 42.2^\circ$. For nonmagnetic materials,
$n_2/n_1 = \sqrt{\epsilon_{r2}/\epsilon_{r1}}$. Beyond the critical angle,
$\sin\theta_t > 1$ and no real angle satisfies Snell's law; the $50^\circ$ ray
in the figure has no transmitted ray. Phase matching still holds, because it came
from the boundary conditions and not from geometry, so we keep the transmitted
field's phase along the boundary, $\beta_2\sin\theta_t = \beta_1\sin\theta_i$,
and ask what $\cos\theta_t$ must be. A wave entering a material with a smaller
index, $n_1 < n_2$, always has $\sin\theta_t < \sin\theta_i \le 1$, so it has
no critical angle.
::::

::::{frame} Total Internal Reflection
:class: chain

:::{step} Past the critical angle Snell's law makes $\sin^2\theta_t > 1$, so $\cos^2\theta_t$ is negative. We write it as $-q^2$, with $q > 0$.
$$\cos^2\theta_t = 1 - \left(\frac{n_1}{n_2}\right)^2\sin^2\theta_i = -q^2$$
:::
:::{step} Of the two roots $\pm jq$, we keep the one whose field decays away from the boundary, as the next frame shows.
$$\cos\theta_t = -jq$$
:::
:::{step} The boundary conditions have not changed, so we substitute this root into $\Gamma_\text{TE}$.
$$\Gamma_\text{TE} = \frac{\eta_2\cos\theta_i + j\eta_1 q}{\eta_2\cos\theta_i - j\eta_1 q}$$
:::
:::{step} The numerator and denominator are complex conjugates, so they have the same magnitude. The same holds for $\Gamma_\text{TM}$.
:class: result
$$\vert\Gamma_\text{TE}\vert = \vert\Gamma_\text{TM}\vert = 1$$
:::
:::{takeaway}
All of the incident power reflects, which is **total internal reflection**. Only the phase of each coefficient depends on the angle.
:::

Beyond the critical angle, $\sin^2\theta_t > 1$, so $1 - \sin^2\theta_t$ is
negative and $\cos\theta_t$ is imaginary. We write $\cos^2\theta_t = -q^2$
with $q > 0$, and Snell's law gives $q$ from the angle of incidence:

$$q = \sqrt{\left(\frac{n_1}{n_2}\right)^2\sin^2\theta_i - 1}$$

The number $-q^2$ has the two square roots $+jq$ and $-jq$. We keep $-jq$
for the reason on the next frame: it is the root that makes the transmitted
field decay away from the boundary, where $+jq$ would make it grow. The
coefficients still follow from the same boundary conditions, so we substitute
$\cos\theta_t = -jq$. The numerator and denominator of $\Gamma_\text{TE}$ are
complex conjugates, so they have the same magnitude, and
$\vert\Gamma_\text{TE}\vert = 1$. The same is true of $\Gamma_\text{TM}$, whose
numerator is $-\eta_2 jq - \eta_1\cos\theta_i$ and whose denominator is
$-\eta_2 jq + \eta_1\cos\theta_i$. All of the incident power reflects:
this is **total internal reflection**. Only the phase of each coefficient
depends on the angle, and the two phases differ. For acrylic into air at
$50^\circ$, $q = 0.550$, $\Gamma_\text{TE} = 1\angle 59.8^\circ$, and
$\Gamma_\text{TM} = 1\angle{-76.2^\circ}$. An optical fiber guides light by
total internal reflection at the boundary between its core and the cladding
around it, which has a slightly smaller index.
::::

::::{frame} The Evanescent Field
:class: big-figure

:::{present}
<img src="../../viz/img/L40-tir.svg"
     alt="Left: a map of the electric field at one instant for a wave in acrylic striking air at 50 degrees. In the acrylic the incident and reflected waves form a pattern of alternating cells, and in the air the field fades within about a third of a wavelength; an arrow along the boundary shows that it travels along x. Right: the field against depth along one vertical line, with a dashed envelope e to the minus alpha z in the air and the decay length one over alpha marked."
     style="max-width: 600px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Phase matching still sets the rate along $x$, so the transmitted $\class{q2}{\text{field}}$ travels along the boundary.
$$\beta_2\sin\theta_t = \beta_1\sin\theta_i$$
:::
:::{step} With $\cos\theta_t = -jq$, the $z$ factor $e^{-j\beta_2 z\cos\theta_t}$ becomes a $\class{q1}{\text{decay}}$.
$$\class{q2}{\widetilde{\mathbf{E}}_t} = \hat{\mathbf{y}}\ \tau_\text{TE}E_0\ e^{-j\beta_1 x\sin\theta_i}\ \class{q1}{e^{-\alpha z}}$$
:::
:::{step} This **evanescent** field falls to $1/e$ of its boundary value at the depth $\class{q1}{1/\alpha}$, here $0.289\lambda_0$.
:class: result
$$\alpha = \beta_2 q$$
:::
:::{takeaway}
The evanescent field carries power along the boundary and none away from it, so all of the incident power returns in the reflected wave.
:::

The transmitted field of the TE wave was
$\tau_\text{TE}E_0\ e^{-j\beta_2\left(x\sin\theta_t + z\cos\theta_t\right)}$.
Phase matching makes $\beta_2\sin\theta_t = \beta_1\sin\theta_i$, so the field
still travels along the boundary at the incident wave's rate. With
$\cos\theta_t = -jq$, the $z$ factor becomes
$e^{-j\beta_2 z(-jq)} = e^{-\beta_2 q z}$, which decays into medium 2; the other
root would grow without bound as $z$ increases, which no finite source can
produce. The field in medium 2 is an **evanescent** field. It travels along
the boundary and falls to $1/e$ of its value at the boundary in a distance
$1/\alpha$. For acrylic into air at $50^\circ$, with $\beta_2 = 2\pi/\lambda_0$,
$1/\alpha = \lambda_0/(2\pi\times 0.550) = 0.289\lambda_0$, which is
$188$ nm for red light at $650$ nm. The left panel maps the TE field at one
instant, in teal where it points out of the page and in gray where it points
into it: the incident and reflected waves form a pattern in the acrylic, and
the field in the air fades within about a third of a wavelength. The arrow
along the boundary marks the direction the evanescent field travels. The
right panel plots the same field against $z$ along one vertical line, with
its envelope $e^{-\alpha z}$ and the distance $1/\alpha$ in purple, as Lesson
36 drew the skin depth of a conductor. The decay here has a different cause:
the air has no loss, and the field decays because no wave in the air can
match the phase along the boundary.

The evanescent field carries power along the boundary but none away from it.
Faraday's law in phasor form, $\nabla\times\widetilde{\mathbf{E}} = -j\omega\mu\widetilde{\mathbf{H}}$
(Lesson 35), gives the magnetic field of $\widetilde{\mathbf{E}}_t = \hat{\mathbf{y}}\widetilde{E}_y$:

$$\begin{aligned} \widetilde{H}_x &= \frac{1}{j\omega\mu}\frac{\partial\widetilde{E}_y}{\partial z} = \frac{j\alpha}{\omega\mu}\widetilde{E}_y \\ \widetilde{H}_z &= -\frac{1}{j\omega\mu}\frac{\partial\widetilde{E}_y}{\partial x} = \frac{\beta_1\sin\theta_i}{\omega\mu}\widetilde{E}_y \end{aligned}$$

The $z$ component of Lesson 38's time-average Poynting vector,
$\tfrac{1}{2}\text{Re}\left[\widetilde{\mathbf{E}}\times\widetilde{\mathbf{H}}^*\right]$,
is the power that flows away from the boundary:

$$\begin{aligned} S_z &= -\frac{1}{2}\text{Re}\left[\widetilde{E}_y\widetilde{H}_x^*\right] \\ &= -\frac{1}{2}\text{Re}\left[\frac{-j\alpha}{\omega\mu}\vert\widetilde{E}_y\vert^2\right] = 0 \end{aligned}$$

because $\widetilde{H}_x$ is a quarter cycle out of phase with $\widetilde{E}_y$.
The $x$ component, $\tfrac{1}{2}\text{Re}\left[\widetilde{E}_y\widetilde{H}_z^*\right] = \beta_1\sin\theta_i\vert\widetilde{E}_y\vert^2/(2\omega\mu)$,
is positive: the field carries power along the boundary. With no power
entering medium 2, all of it returns in the reflected wave, which is why
$\vert\Gamma\vert = 1$.
::::

::::{frame} Worked Example: Acrylic Both Ways
:class: compare

:::{step} A beam in air strikes acrylic, $n = 1.49$, at $45^\circ$. Here $\eta_1 = 376.7\ \Omega$, $\eta_2 = 252.8\ \Omega$, and $\theta_t = 28.33^\circ$.
<img src="../../viz/img/L40-ex-front.svg"
     alt="A ray in air strikes acrylic at 45 degrees from the normal. One ray reflects, and the transmitted ray travels at 28.3 degrees from the normal.">

$$\begin{aligned} \Gamma_\text{TM} &= \frac{222.5 - 266.4}{222.5 + 266.4} = -0.090 \\ \theta_B &= \tan^{-1}1.49 = 56.1^\circ \end{aligned}$$
:::
:::{step} Inside, the beam meets the far face at $30^\circ$, and the two impedances exchange roles. Snell's law gives $\theta_t = 48.16^\circ$.
:class: result
<img src="../../viz/img/L40-ex-back.svg"
     alt="A ray in acrylic strikes air at 30 degrees from the normal. One ray reflects, and the transmitted ray travels at 48.2 degrees from the normal.">

$$\begin{aligned} \Gamma_\text{TE} &= \frac{326.2 - 168.6}{326.2 + 168.6} = 0.318 \\ \theta_B &= 33.9^\circ, \qquad \theta_c = 42.2^\circ \end{aligned}$$
:::
:::{takeaway}
From air at $45^\circ$, the TM beam reflects $0.8\%$ of its power. Past $42.2^\circ$ inside, the far face reflects the whole beam.
:::

:::{admonition} Worked example — the four numbers the Incidence Lab measures
:class: tip
Acrylic is nonmagnetic with $n = 1.49$ at visible wavelengths. A beam in air
strikes a flat face of an acrylic block.

At $45^\circ$, Lesson 39 found $\theta_t = 28.33^\circ$ and
$\Gamma_\text{TE} = -0.299$. For the TM wave, the numerator of $\Gamma_\text{TM}$
is $252.8\times0.8802 - 376.7\times0.7071 = 222.5 - 266.4 = -43.9$ and the
denominator is $222.5 + 266.4 = 488.9$, so $\Gamma_\text{TM} = -0.090$.

The Brewster angle from air is $\tan^{-1}1.49 = 56.1^\circ$. At that angle the
TM beam passes into the block without reflection, and the transmitted beam
travels at $33.9^\circ$ from the normal.

Inside the block, the beam reaches the far face. Going from acrylic into air,
the Brewster angle is $\tan^{-1}(1/1.49) = 33.9^\circ$, and the critical angle
is $\sin^{-1}(1/1.49) = 42.2^\circ$. At $30^\circ$, below both, Snell's law gives
$\sin\theta_t = 1.49\sin 30^\circ = 0.745$, so $\theta_t = 48.16^\circ$. With
$\eta_1 = 252.8\ \Omega$ and $\eta_2 = 376.7\ \Omega$,

$$\begin{aligned} \Gamma_\text{TE} &= \frac{376.7\cos30^\circ - 252.8\cos48.16^\circ}{376.7\cos30^\circ + 252.8\cos48.16^\circ} \\ &= \frac{326.2 - 168.6}{326.2 + 168.6} = 0.318 \end{aligned}$$

and the same steps give $\Gamma_\text{TM} = 0.069$. Both are positive at
$30^\circ$. $\Gamma_\text{TE}$ is positive at every angle below the critical
angle, because medium 2 has the larger intrinsic impedance and the reflected
electric field adds to the incident one, as for a load larger than $Z_0$ in
Lesson 6. $\Gamma_\text{TM}$ is positive only below the Brewster angle,
$33.9^\circ$: it passes through zero there and is negative from $33.9^\circ$
to the critical angle, with $\Gamma_\text{TM} = -0.283$ at $40^\circ$. Past
$42.2^\circ$ the far face reflects the whole beam.
:::
::::

::::{frame} Example Problem: Identify the Material
:::{present}
A TM beam in air stops reflecting from a flat, nonmagnetic slab at $\theta_i = 60^\circ$.

Find $n_2$, $\epsilon_{r2}$, and $\theta_t$. Find $\Gamma_\text{TE}$ at the same angle, and the critical angle for a beam inside the slab.
:::

:::{admonition} Example problem — solution
:class: tip
The TM reflection vanishes at the Brewster angle, so $\theta_B = 60^\circ$.
The Brewster condition gives the index of the slab, and the index gives the
permittivity of a nonmagnetic material:

$$\begin{aligned} n_2 &= n_1\tan\theta_B = \tan 60^\circ = 1.732 \\ \epsilon_{r2} &= n_2^2 = 3.00 \end{aligned}$$

At the Brewster angle $\theta_B + \theta_t = 90^\circ$, so
$\theta_t = 30^\circ$. Snell's law gives the same angle:

$$\sin\theta_t = \frac{\sin 60^\circ}{1.732} = 0.500$$

A TE wave at the same angle still reflects. With $\eta_1 = 376.7\ \Omega$ and
$\eta_2 = 376.7/1.732 = 217.5\ \Omega$, Lesson 39's TE reflection coefficient
is

$$\begin{aligned} \Gamma_\text{TE} &= \frac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t} \\ &= \frac{217.5\cos 60^\circ - 376.7\cos 30^\circ}{217.5\cos 60^\circ + 376.7\cos 30^\circ} \\ &= \frac{108.8 - 326.2}{108.8 + 326.2} = -0.500 \end{aligned}$$

so $25.0\%$ of the TE power reflects and none of the TM power does. A beam
that contains both polarizations reflects from this slab at $60^\circ$ as a
TE beam.

A beam inside the slab that travels toward the air has $n_1 = 1.732$ for the
slab and $n_2 = 1$ for the air, so its critical angle is

$$\theta_c = \sin^{-1}\frac{n_2}{n_1} = \sin^{-1}\frac{1}{1.732} = 35.3^\circ$$

A beam that strikes the inside of the face at more than $35.3^\circ$ from the
normal reflects completely. The beam that entered at the Brewster angle
travels at $30^\circ$ in the slab, which is below the critical angle, so it
leaves through a parallel far face.
:::
::::

::::{frame} Why Polarized Sunglasses Work
:::{present}
<img src="../../viz/img/L40-water.svg"
     alt="Plot of the reflected power fraction of TE and TM light in air striking water against the angle of incidence. The TM curve reaches zero at the Brewster angle, 53.1 degrees, where the TE curve is at 7.7 percent."
     style="max-width: 540px; width: 100%; display: block; margin: 0 auto;">
:::
:::{step} Sunlight contains both polarizations equally. Over a horizontal surface the plane of incidence is vertical, so the TE electric field is horizontal.
:::
:::{step} Water, with $n = 1.33$, has $\theta_B = 53.1^\circ$. There the $\class{q1}{\text{TE}}$ part reflects $7.7\%$ of its power and the $\class{q2}{\text{TM}}$ part reflects none.
:::
:::{step} Over a wide range of angles around $\theta_B$, the glare from water or a road is mostly TE.
:::
:::{step} Polarized sunglasses pass a vertical electric field and block a horizontal one, so they block most of the glare.
:class: result
:::

Sunlight contains both polarizations equally. For light striking a horizontal
surface, the plane of incidence is vertical, because it contains the vertical
normal, so the TE electric field is horizontal. Water has $n = 1.33$, and its
Brewster angle is $\tan^{-1}1.33 = 53.1^\circ$. The figure plots the fraction
of the power each part reflects, $\vert\Gamma\vert^2$, with the TE curve in
purple and the TM curve in teal, as in the widget. At the Brewster angle the TE part
reflects $7.7\%$ of its power and the TM part reflects none, and over a wide
range of angles around it the reflection is mostly TE. Polarized sunglasses
contain a filter that passes a vertical electric field and blocks a horizontal
one, so they block most of the glare and pass most of the light from the rest
of the scene. Tilting your head 90° turns the filter and brings the glare
back, which is a quick way to check a pair of lenses.
::::

::::{frame} Summary
:class: read-only

| Symbol / idea | What it is | Result |
| :-- | :-- | :-- |
| TM convention | Reflected $\widetilde{\mathbf{E}}$ tangential part along the incident one | $\Gamma_\text{TM} \to \Gamma$ of Lesson 38 at $\theta_i = 0$ |
| $\Gamma_\text{TM}$ | Reflected over incident electric field | $\frac{\eta_2\cos\theta_t - \eta_1\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}$ |
| $\tau_\text{TM}$ | Transmitted over incident electric field | $\frac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}$ |
| Brewster angle | $\Gamma_\text{TM} = 0$, nonmagnetic materials | $\tan\theta_B = n_2/n_1$, $\theta_B + \theta_t = 90^\circ$ |
| TE | No Brewster angle | |
| Critical angle | $n_1 > n_2$ and $\theta_t = 90^\circ$ | $\sin\theta_c = n_2/n_1$ |
| Total internal reflection | $\theta_i > \theta_c$ | $\vert\Gamma_\text{TE}\vert = \vert\Gamma_\text{TM}\vert = 1$ |
| Evanescent field | Transmitted field past $\theta_c$ | Decays as $e^{-\alpha z}$, $\alpha = \beta_2\sqrt{(n_1/n_2)^2\sin^2\theta_i - 1}$ |
| Acrylic, $n = 1.49$ | | $\theta_B = 56.1^\circ$ from air, $\theta_c = 42.2^\circ$ into air |
::::

::::{frame} Practice
:class: read-only doc-links

- <a class="doc-link" href="../../practice/ECE343_L40_Practice_blank.pdf" target="_blank" rel="noopener">Problem set (PDF)</a>
- <a class="doc-link doc-key" href="../../practice/ECE343_L40_Practice_SOLUTIONS.pdf" target="_blank" rel="noopener">Solutions (PDF)</a>
::::

::::{frame} What's Next
:::{present}
- **Lesson 41**: the Incidence Lab, which measures reflection against angle for both polarizations.
- **The final exam**: all four modules, from transmission lines to plane waves.
:::

With today's lesson the course has followed a wave from a transmission line in
Module 1 to a plane wave in free space and across a boundary at any angle. The
coefficients at oblique incidence have the form of Lesson 6's line
reflection coefficient, with an intrinsic impedance and a cosine in place of
each line impedance. Lesson 41 is the Incidence Lab, where we measure how much
of each polarization reflects as the angle changes and find the Brewster
angle at the bench. The final exam follows it and covers all four modules.

Before Lesson 41, review sections 5.6 and 5.7 of Ellingson,
*Electromagnetics*, Vol. 2.
::::
