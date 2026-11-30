<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# How the Lab's TA answers

*The Geometric Phase Lab · worked examples, with every line of code explained*

The **TA** (teaching assistant) of the Geometric Phase Lab is an **AI-model**: a large language model that answers questions in ordinary language. It does not answer from memory alone. Each time you ask, it is given the Lab's **knowledge pack**: the sixteen sections and their Wolfram Language cells, the algebraic language the Lab uses for Kelly and Murray's paper, the paper itself section by section, and a list of the results the Lab has checked. It is also given **house rules**:

- answer from the pack, and say where;
- compute rather than recall;
- use the corrected values where the paper or the literature has a misprint;
- say so when something is open or unknown.

When a question needs a number or a formula, the TA **writes Wolfram Language code and runs it** in the Lab's kernel in the CCN Cloud. It then answers from what the kernel returns. Under each such answer, **Code the TA ran** opens two boxes:

1. **What the TA computed:** the code it sent to the kernel, exactly as it wrote it.
2. **What the CCN Cloud answered:** what came back. A line beginning ✓ is a check that came out true; ✗ would be a check that failed; the last lines are the values the code asked for.

The boxes are the TA's working, shown so that you need not take its numbers on trust. This document reads five such computations line by line. The first is a real answer of the TA, recorded on 30 November 2026. The other four are the computations behind four of the Lab's sections, run in the same kernel, of the kind the TA runs for those questions; their outputs are quoted exactly as the kernel returned them.

---

## The language in five pieces

Every example uses the same few pieces of the Lab's language. They are defined in `src/language/gp_language.txt`, and listed in the glossary on the Lab's start page.

| Written | Read as | What it does |
|---|---|---|
| `chart[{q1, q2}]` | "the shapes are described by q₁ and q₂" | names the coordinates of the base space M, the space of shapes. Every form after it is written in these coordinates. |
| `lie[G][c₁, c₂, …]` | "the element (c₁, c₂, …) of the Lie algebra of G" | a velocity of the group: for SE(2), `lie[gSE[2]][vx, vy, ω]` is a sideways, forward and turning velocity; for the line ℝ, `lie[gR[1]][v]` is just a speed v. |
| `ξ ⅆq1 + η ⅆq2` | "ξ per unit change of q₁, plus η per unit change of q₂" | a **connection** 𝒜: the rule that turns a change of shape (q₁′, q₂′) into a motion of the body, ξ_body = −𝒜(q′) (the paper's eq. 29). |
| `ⅆ`, `∧`, `𝒟` | "exterior derivative", "wedge", "curvature" | `ⅆ𝒜` differentiates the connection; `𝒟[𝒜] = ⅆ𝒜 − [𝒜, 𝒜]` is its curvature (the paper's eq. 38). A two-form such as `ⅆq1∧ⅆq2` measures signed area. |
| `geometricPhase[𝒜, loop]` | "the net motion after this closed gait" | integrates the motion along a closed loop of shapes, `polygon[{…}]` or `curve[f, {t0, t1}]`, and returns the group element reached: the **geometric phase**, or holonomy. `coords[…]` gives its coordinates; `components[…]` the components of a Lie algebra element. |

One identity runs through all of them: **the curvature is the phase per unit area.** For a small loop of area ε², the phase is approximately exp(−ε² 𝒟𝒜); when the group is commutative (ℝ, or the circle of turns), the phase is exactly the integral of ⅆ𝒜 over the enclosed area. That is the **area rule** (Lab §9).

`check["what is claimed", test]` prints ✓ or ✗ with the claim: the Lab's way of writing a statement and testing it at once.

---

## Example 1 · The slow swimmer (Lab §15) · a recorded answer of the TA

**The question:** *"What is the slow swimmer?"*

**The TA's answer, in brief.** It is the three-sphere swimmer of Najafi and Golestanian: three small spheres in a line, in a very viscous fluid such as syrup, which moves only by changing its two arm lengths L₁ and L₂.

- **No inertia.** At low Reynolds number the total force on the swimmer is zero at every instant, so its velocity is a linear function of the arm velocities. That linear rule is a connection on the shape space (L₁, L₂), with the line ℝ as its group.
- **No interaction, no motion.** If the spheres do not push on one another through the fluid, the connection is exact and no stroke moves the swimmer: Purcell's scallop theorem.
- **With interaction, a small step.** The curvature at L₁ = L₂ = L is −7a/(12L²), so a small square stroke of side ε moves the swimmer about (7/12) a (ε/L)² per cycle.

It cited the corrected coefficient (Earl, Pooley, Ryder, Bredberg and Yeomans, *J. Chem. Phys.* 126, 064703, 2007, correcting the 2004 paper), and noted that the swimmer is not in Kelly and Murray's paper, its nearest relative there being the inchworm. Then it checked its claims in the kernel.

### What the TA computed

```
mob[L1_, L2_] := {{1/(6 Pi a), 1/(4 Pi L1), 1/(4 Pi (L1 + L2))},
                  {1/(4 Pi L1), 1/(6 Pi a), 1/(4 Pi L2)},
                  {1/(4 Pi (L1 + L2)), 1/(4 Pi L2), 1/(6 Pi a)}};
vels = {xd, xd + L1d, xd + L1d + L2d};
xdot = xd /. First@Solve[Total[Inverse[mob[L1, L2]] . vels] == 0, xd];
xdot1 = Normal@Series[xdot, {a, 0, 1}] // Simplify;
chart[{L1, L2}];
swim = lie[gR[1]][-D[xdot1, L1d]] ⅆL1 + lie[gR[1]][-D[xdot1, L2d]] ⅆL2;
check["scallop theorem: a -> 0 gives dA = 0", With[{w0 = swim /. a -> 0}, (ⅆw0) === 0]]
curvSwim = Simplify[components[(ⅆswim)[{1, 0}, {0, 1}]][[1]]];
check["curvature at L1 = L2 = L is -7a/(12 L^2)",
  Simplify[(curvSwim /. {L1 -> L, L2 -> L}) == -7 a/(12 L^2)]]
{curvSwim /. {L1 -> L, L2 -> L},
 N[coords[geometricPhase[swim /. a -> 1/10, polygon[{{10, 10}, {11, 10}, {11, 11}, {10, 11}}]]]],
 N[7/12 (1/10) (1/10)^2]}
```

### Line by line

**1. `mob[L1_, L2_] := {…}`: how the spheres move when pushed.** In syrup, a force on a sphere sets a velocity directly, with no acceleration. For three spheres on a line, the velocities are a matrix times the forces, **v = M f**, where M is the **mobility matrix**. This line defines M for arm lengths L₁ and L₂ (the viscosity is set to 1):

- **On the diagonal, 1/(6π a):** Stokes's law. A sphere of radius a pushed with force f moves at f/(6π a).
- **Off the diagonal, 1/(4π r):** the Oseen interaction. A force on one sphere stirs the fluid, and the stirred fluid carries a sphere at distance r along the line at f/(4π r). The spheres are L₁ apart (first and second), L₂ apart (second and third) and L₁ + L₂ apart (first and third).
- **The pattern** `L1_`: makes `mob` a function of any two lengths.

**2. `vels = {xd, xd + L1d, xd + L1d + L2d}`: the three velocities.** Let x be the position of the first sphere and xd its velocity, the unknown. The second sphere sits at x + L₁, so it moves at xd + L₁′ (written `L1d`). The third sits at x + L₁ + L₂, so it moves at xd + L₁′ + L₂′.

**3. `xdot = xd /. First@Solve[Total[Inverse[mob[L1, L2]] . vels] == 0, xd]`: no force, no inertia.**

- **`Inverse[mob[L1, L2]] . vels`:** the forces needed to give those velocities, **f = M⁻¹ v**.
- **`Total[…] == 0`:** the swimmer has no engine pushing on the outside world, and no inertia to carry it, so the three forces add up to zero at every instant. This is the whole physics of swimming at low Reynolds number.
- **`Solve[…, xd]`:** this one equation is linear in xd, so it fixes the swimmer's speed in terms of the arm speeds L₁′ and L₂′.
- **`First@` and `/.`:** take that solution and substitute it, so `xdot` is the swimmer's velocity.

**4. `xdot1 = Normal@Series[xdot, {a, 0, 1}] // Simplify`: small spheres.** The exact expression is long. The spheres are small compared with the arms, so it is expanded to first order in the radius a and simplified. The kernel returns

    xdot1 = ( a L₁² (2L₁′ + L₂′) − 2 L₁ L₂ (L₁ + L₂)(2L₁′ + L₂′) − a L₂² (L₁′ + 2L₂′) ) / ( 6 L₁ L₂ (L₁ + L₂) )

This is linear in the arm speeds L₁′ and L₂′, as it must be: double the speed of the stroke and the swimmer moves twice as fast, but no farther per stroke.

**5. `chart[{L1, L2}]`: the shape space.** The shapes of the swimmer are its two arm lengths: from here on, forms are written in L₁ and L₂.

**6. `swim = lie[gR[1]][-D[xdot1, L1d]] ⅆL1 + lie[gR[1]][-D[xdot1, L2d]] ⅆL2`: the connection.** The velocity is x′ = −(A₁ L₁′ + A₂ L₂′), with A₁ = −∂x′/∂L₁′ and A₂ = −∂x′/∂L₂′. `D[xdot1, L1d]` is that partial derivative. `lie[gR[1]][…]` says each coefficient is a velocity of the line ℝ, the swimmer's group of positions. Written in the language, the connection is

    𝒜 = ((4 + a(−2L₁² + L₂²)/(L₁L₂(L₁ + L₂)))/6) ⅆL₁ + ((2 − a(L₁² − 2L₂²)/(L₁L₂(L₁ + L₂)))/6) ⅆL₂

**7. The first `check`: the scallop theorem.**

- **`swim /. a -> 0`:** sets the radius to zero, which switches off the interaction between the spheres: the 1/(6π a) terms dominate every Oseen term.
- **`ⅆw0`:** the exterior derivative of the connection that is left.
- **`=== 0`:** asks whether it is exactly zero. It is: without interaction the connection is exact, ⅆ𝒜 = 0, every closed stroke encloses zero curvature, and no stroke of any shape moves the swimmer.

That is Purcell's scallop theorem, written as a statement about curvature. The kernel answered ✓.

**8. `curvSwim = Simplify[components[(ⅆswim)[{1, 0}, {0, 1}]][[1]]]`: the curvature.**

- **`ⅆswim`:** a two-form, a coefficient times ⅆL₁∧ⅆL₂.
- **`(ⅆswim)[{1, 0}, {0, 1}]`:** feeds it the two unit directions of the shape space, which picks out that coefficient, the curvature per unit area of stroke.
- **`components[…][[1]]`:** takes its one component, since ℝ is one-dimensional.

The group ℝ is commutative, so 𝒟𝒜 = ⅆ𝒜, and the area rule holds exactly.

**9. The second `check`: the value.** At equal arms, L₁ = L₂ = L, the curvature simplifies to exactly −7a/(12L²). The kernel answered ✓.

**10. The last line: three numbers, to compare the law with the exact motion.**

- **`curvSwim /. {L1 -> L, L2 -> L}`:** the curvature at equal arms, (−7a)/(12L²).
- **`geometricPhase[swim /. a -> 1/10, polygon[{{10, 10}, {11, 10}, {11, 11}, {10, 11}}]]`:** the actual motion after one stroke, with spheres of radius 1/10. The stroke is a square in shape space:
  1. lengthen arm 1 from 10 to 11;
  2. lengthen arm 2 from 10 to 11;
  3. shorten arm 1 back;
  4. shorten arm 2 back.

  The function integrates the connection exactly round this loop; `coords` gives the distance moved, and `N` gives it as a decimal: **0.000530**.
- **`N[7/12 (1/10) (1/10)^2]`:** the small-stroke law (7/12) a (ε/L)² with a = 1/10, ε = 1, L = 10: **0.000583**.

### What the CCN Cloud answered

    ✓ scallop theorem: a → 0 gives dA = 0
    ✓ curvature at L1 = L2 = L is -7a/(12 L^2)
    {(-7*a)/(12*L^2), {0.0005303889882426313}, 0.0005833333333333334}

**Reading it.** Both claims are true. One stroke of side 1 at arm length 10 moves the swimmer **0.00053**, about one twentieth of a percent of its length: hence *slow*. The small-stroke law gives 0.00058. The two differ by about 9 %. The law keeps only the leading term, of order (ε/L)², and the next term is smaller by a further factor of order ε/L, which is 0.1 here. Halve the stroke and the two numbers draw closer.

---

## Example 2 · The two-wheeled robot: curvature (Lab §9; the paper's Example 8)

**A question of this kind:** *"Compute the curvature of the two-wheeled robot and compare it with Example 8."*

```
chart[{p1, p2}];
A2 = lie[gSE[2]][-a, 0, 0] ⅆp1 + lie[gSE[2]][0, 0, -b] ⅆp2;
xi = lie[gSE[2]][-a, 0, 0]; eta = lie[gSE[2]][0, 0, -b];
{ⅆA2, xi ⨯ eta, 𝒟[A2],
 N[coords[geometricPhase[A2 /. {a -> 1, b -> 1}, polygon[{{0, 0}, {1/10, 0}, {1/10, 1/10}, {0, 1/10}}]]]]}
```

**Line by line.**

**1. `chart[{p1, p2}]`: the shape space.** The paper's two shape variables φ₁ and φ₂ describe how the two wheels are rolled: as the connection on the next line shows, φ₁ drives the robot forward and φ₂ turns it.

**2. `A2 = …`: the connection.**

- **`lie[gSE[2]][-a, 0, 0] ⅆp1`:** rolling both wheels together by dφ₁ drives the body forward at a per unit roll.
- **`lie[gSE[2]][0, 0, -b] ⅆp2`:** rolling them oppositely turns it at b per unit.

The group is SE(2), the rigid motions of the plane, and its Lie algebra 𝔰𝔢(2) has three components (forward, sideways, turn). The minus signs follow the paper's convention ξ = −𝒜 x′ (eq. 29), so the body velocity is (a φ₁′, 0, b φ₂′).

**3. `xi`, `eta`:** the two coefficients, named so that their bracket can be shown.

**4. The four outputs.**

- **`ⅆA2`:** the coefficients are constants, so their derivative is **0**. All the curvature must come from the second part of 𝒟𝒜 = ⅆ𝒜 − [𝒜, 𝒜].
- **`xi ⨯ eta`:** the Lie bracket of *drive* and *turn*, the matrix commutator in 𝔰𝔢(2). It is **(0, −ab, 0)**: driving and turning in alternation produces a *sideways* velocity, the one direction the wheels cannot go directly.
- **`𝒟[A2]`:** the curvature, **(0, ab, 0) ⅆp1∧ⅆp2**. Per unit area of a gait, the robot is pushed sideways by ab.
- **`geometricPhase[…]`:** a check of the small-loop law. With a = b = 1, a square gait of side ε = 0.1 (drive, turn, drive back, turn back) moves the robot by (x, y, θ) = **(0.000500, −0.00998, 0)**. That is sideways by −0.00998 ≈ −ε² · ab, as phase ≈ exp(−ε² 𝒟𝒜) predicts, with a small forward remainder of higher order and no net turn.

**Against the paper.** Kelly and Murray print the curvature as (0, −ab, 0). The difference is their bracket (eq. 10), which is printed with the opposite sign to the commutator of their own matrices (eq. 6). The Lab's language computes the bracket from the matrices, and the motion it predicts agrees with direct integration.

---

## Example 3 · Turning without pushing: the space robot (Lab §14)

**A question of this kind:** *"By how much does the space robot's body turn in one cycle of the square arm gait?"*

```
massSpace = {{1, 0, 1 + Cos[q1]/2}, {0, 1, 1 + Cos[q2]/2},
             {1 + Cos[q1]/2, 1 + Cos[q2]/2, 7/2 + Cos[q1] + Cos[q2]}};
chart[{q1, q2}];
lockedI = massSpace[[3, 3]];
cat = lie[gR[1]][massSpace[[3, 1]]/lockedI] ⅆq1 + lie[gR[1]][massSpace[[3, 2]]/lockedI] ⅆq2;
turn = geometricPhase[cat, polygon[{{0, -1.2}, {1.2, -1.2}, {1.2, 0}, {0, 0}}]]
```

**Line by line.**

**1. `massSpace = {…}`: the robot's inertia.** A body floats in space with two arms; q₁ and q₂ are the arm angles, and θ is the body's orientation. The 3 × 3 matrix gives the kinetic energy in the velocities (q₁′, q₂′, θ′), for the Lab's parameters (the paper's m = l = J = 1 and ρ = 1/2).

- **The last row:** how strongly each arm's motion couples to the body's rotation.
- **Its last entry:** the total moment of inertia, `lockedI`.

**2. `chart[{q1, q2}]`:** the shapes are the two arm angles.

**3. `cat = …`: the mechanical connection.** The robot starts at rest and nothing outside pushes it, so its angular momentum stays **zero**. Zero angular momentum is one linear equation in the velocities:

    θ′ = −(I₃₁ q₁′ + I₃₂ q₂′) / I₃₃

That is a connection, with the circle of turns as its group (written `gR[1]`: one angle). The kernel writes it as

    ((2 + cos q₁)/(7 + 2 cos q₁ + 2 cos q₂)) ⅆq₁ + ((2 + cos q₂)/(7 + 2 cos q₁ + 2 cos q₂)) ⅆq₂

The same law lets a falling cat land on its feet.

**4. `turn = geometricPhase[…]`: one cycle of the arms.** The gait is a square in arm angles:

1. move arm 1 from 0 to 1.2 radians, with arm 2 held at −1.2;
2. move arm 2 up to 0;
3. move arm 1 back to 0;
4. move arm 2 back down to −1.2.

**What the CCN Cloud answered:** `(-0.08671664303237597)ℝ`. The body has turned by **−0.0867 rad, about −4.97°**, although no torque ever acted on it. The turn is the curvature of this connection integrated over the square. A gait symmetric about the diagonal q₁ = q₂ encloses curvature of both signs equally, and gives no turn at all.

---

## Example 4 · Foucault's pendulum in Dublin (Lab §11)

**A question of this kind:** *"At what rate does a Foucault pendulum turn in Dublin?"*

```
chart[{th, ph}];
AS = lie[gR[1]][-Cos[th]] ⅆph;
latitudeLoop[t0_] := curve[Function[s, {t0, s}], {0, 2 Pi}];
coords[geometricPhase[AS, latitudeLoop[t0]]]
d = (90 - 53.35) Degree;  ph4 = coords[geometricPhase[AS, latitudeLoop[d]]][[1]];
{N[ph4], N[(2 Pi - Mod[-ph4, 2 Pi])/Degree], N[(2 Pi - Mod[-ph4, 2 Pi])/Degree/24]}
```

**Line by line.**

**1. `chart[{th, ph}]`:** points of the sphere by colatitude θ (the angle from the North Pole) and longitude φ.

**2. `AS = lie[gR[1]][-Cos[th]] ⅆph`: the sphere's connection.** A pendulum's swing plane is carried by the Earth without being twisted: it is **parallel transported**. Measured against the local north–east frame, a direction carried east along a circle of latitude turns at −cos θ per unit of longitude. That is the sphere's own (Levi-Civita) connection, with the circle of directions as its group.

**3. `latitudeLoop[t0_] := curve[Function[s, {t0, s}], {0, 2 Pi}]`: one day.** The circle of colatitude t₀, traced once in longitude as the Earth turns.

**4. `coords[geometricPhase[AS, latitudeLoop[t0]]]`: the general law.** The kernel answers **2π cos t₀**. Modulo a full turn, this is the solid angle 2π(1 − cos t₀) enclosed by the circle: the curvature of the sphere (1 per unit area) times the area of the cap.

**5. The last two lines: Dublin.**

- **The colatitude** is 90° − 53.35° = 36.65°.
- **`ph4`:** the phase round that circle, **5.041 rad**.
- **The swing plane** therefore turns, relative to the ground, by 360° − (that phase in degrees, modulo 360°) = **288.83° a day**, which is 360° × sin 53.35°.
- **Divided by 24:** **12.03° an hour**.

**Reading it.** At the North Pole the plane turns once a day; at the Equator not at all; in Dublin about 12° an hour. Strictly, the Earth turns once a *sidereal* day (23.93 hours), which gives 12.07° an hour; the Lab's cell divides by 24.

---

## Example 5 · Berry's phase (Lab §12)

**A question of this kind:** *"A spin-½ is turned slowly round a cone of half-angle 60°. What is its Berry phase?"*

```
spinUp[t_, p_] := {Cos[t/2], E^(I p) Sin[t/2]};
chart[{th, ph}];
AB = lie[gR[1]][Simplify[I Conjugate[spinUp[th, ph]] . D[spinUp[th, ph], ph], {th, ph} ∈ Reals]] ⅆph;
bp = lineIntegral[AB, curve[Function[s, {Pi/3, s}], {0, 2 Pi}]];
{AB, bp, N[components[bp][[1]]], ⅆAB}
```

**Line by line.**

**1. `spinUp[t_, p_]`: the state.** The quantum state of a spin-½ pointing along the direction with colatitude θ and longitude φ: two complex amplitudes, cos(θ/2) and e^(iφ) sin(θ/2).

**2. `chart[{th, ph}]`:** again the sphere of directions.

**3. `AB = …`: Berry's connection.** As the direction changes slowly, the state picks up a phase.

- **`I Conjugate[ψ] . D[ψ, ph]`:** the rate of that phase per unit of longitude, i⟨ψ|∂ψ/∂φ⟩.
- **`Simplify[…, … ∈ Reals]`:** simplifies it for real angles, to −sin²(θ/2).
- **`lie[gR[1]][…] ⅆph`:** makes it a connection with the circle of phases as its group.

The kernel writes it as `(-Sin[th/2]^2)ℝ ⅆph`.

**4. `bp = lineIntegral[…]`: once round the cone.** The circle of colatitude π/3 (60°), traced once. The kernel answers **−π/2**, which is −1.5708.

**5. `ⅆAB`: the curvature.** It is **−(1/2) sin θ ⅆθ∧ⅆφ**: minus half the sphere's area element. By the area rule, the phase round any loop is minus half the solid angle it encloses. Here the solid angle is 2π(1 − cos 60°) = π, so the phase is −π/2.

**Reading it.** This is the geometry of Foucault's pendulum at half strength: the pendulum's frame comes back turned by minus the solid angle (modulo a full turn), the spin-½ by minus half of it. In the physicists' picture, the spin's Berry connection is the field of a magnetic monopole of strength ½ at the centre of the sphere.

---

## Notes

- **Where the code comes from.** Example 1 is the TA's own, as it wrote it on 30 November 2026. Examples 2 to 5 are the Lab's own cells (§9, §14, §11, §12), shortened. Every output above is quoted as the kernel returned it.
- **What the TA can be trusted for.** Its explanations are its own words, and can be wrong; its computations are what the kernel returned. Where the two disagree, believe the kernel, and ask again. The TA is examined on fifteen questions, with a reference answer beside each (`ta/exam.json`), and its record will be published here.
- **The paper.** S. D. Kelly and R. M. Murray, "Geometric phases and robotic locomotion", Caltech CDS Technical Report 94-014 (1994); *J. Robotic Systems* 12(6), 417–431 (1995).
- **The swimmer.** A. Najafi and R. Golestanian, *Phys. Rev. E* 69, 062901 (2004); D. J. Earl, C. M. Pooley, J. F. Ryder, I. Bredberg and J. M. Yeomans, *J. Chem. Phys.* 126, 064703 (2007).

---

© Computational Classnotes · CC BY-NC-SA 4.0
