<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# How the Lab's TA answers

*The Geometric Phase Lab · worked examples, with every line of code explained*

The **TA** (teaching assistant) of the Geometric Phase Lab is an **AI-model**: a conversational-construct that answers questions in ordinary language. It does not answer from memory alone. Each time you ask, it is given the Lab's **knowledge pack**: the eighteen sections and their Wolfram Language cells, the algebraic language the Lab uses for Kelly and Murray's paper, the paper itself section by section, a tutorial that explains the language call by call (the notebook `Geometric-Phase-Language-Tutorial.nb`), and a list of the results the Lab has checked. It is also given **house rules**:

- answer from the pack, and say where;
- compute rather than recall;
- use the corrected values where the paper or the literature has a misprint;
- say so when something is open or unknown.

When a question needs a number or a formula, the TA **writes Wolfram Language code and runs it** in the Lab's kernel in the CCN Cloud. It then answers from what the kernel returns. Under each such answer, **Code the TA ran** opens two boxes:

1. **What the TA computed:** the code it sent to the kernel, exactly as it wrote it.
2. **What the CCN Cloud answered:** what came back. A line beginning ✓ is a check that came out true; ✗ would be a check that failed; the last lines are the values the code asked for.

The boxes are the TA's working, shown so that you need not take its numbers on trust. This document reads five such computations line by line. All five are real answers of the TA, recorded on 30 November 2026, with the code it wrote and what the kernel returned. Every claim and every number in them was then checked independently, by running the TA's code again.

---

## The language in five pieces

Every example uses the same few pieces of the Lab's language. They are defined in `src/language/gp_language.txt`, and listed in the glossary on the Lab's start page.

| Written | Read as | What it does |
|---|---|---|
| `chart[{q1, q2}]` | "the shapes are described by q₁ and q₂" | names the coordinates of the base space M, the space of shapes. Every form after it is written in these coordinates. |
| `lie[G][c₁, c₂, …]` | "the element (c₁, c₂, …) of the Lie algebra of G" | a velocity of the group: for SE(2), `lie[gSE[2]][vx, vy, ω]` is a forward, sideways and turning velocity, in the body's own frame; for the line ℝ, `lie[gR[1]][v]` is just a speed v. |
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

## Example 2 · The two-wheeled robot: curvature, and the sign in the paper (Lab §9) · a recorded answer of the TA

**The question:** *"The two-wheeled robot's curvature, and why the paper's Example 8 has the wrong sign."*

**The TA's answer, in brief.**

- **The curvature** is 𝒟𝒜 = (0, ab, 0) ⅆφ₁∧ⅆφ₂, where the connection is 𝒜 = (−a, 0, 0) ⅆφ₁ + (0, 0, −b) ⅆφ₂, with a = ρ and b = ρ/w (the paper's eq. 22).
- **The paper prints (0, −ab, 0)** in Example 8 (§4.3). That is a knock-on error: the paper's bracket on 𝔰𝔢(2), equation (10), is printed with the opposite sign to its own definition (6), the matrix commutator.
- **The curvature is 𝒟𝒜 = ⅆ𝒜 − [𝒜, 𝒜]** (eq. 38). Here ⅆ𝒜 = 0, because the coefficients are constant, so the curvature comes entirely from the bracket.
  - **With the commutator (6):** [(−a, 0, 0), (0, 0, −b)] = (0, −ab, 0), so 𝒟𝒜 = (0, ab, 0).
  - **With (10) as printed:** the bracket's sign flips, and so does the curvature, giving Example 8's (0, −ab, 0).
- **Settling the sign without either formula.** A small loop of area ε² has phase ≈ exp(−ε² 𝒟𝒜). Integrating smaller and smaller square loops, with a = b = 1, gives phase/ε² approaching (0, −1, 0), which is −(0, ab, 0). So the commutator is right.
- **What the sign does not change.** The brackets span the same directions with either sign. So the paper's conclusions stand: the robot's loops move it sideways but never turn it, and it is weakly but not strongly controllable (Lab §9; the paper's Proposition 5).

### What the TA computed

```
chart[{p1, p2}];
𝒜1 = lie[gSE[2]][-a, 0, 0] ⅆp1 + lie[gSE[2]][0, 0, -b] ⅆp2;
A1 = lie[gSE[2]][-a, 0, 0]; A2 = lie[gSE[2]][0, 0, -b];
Print["DA = ", 𝒟[𝒜1]];
Print["dA = ", ⅆ𝒜1];
Print["[A1, A2] by the commutator (6): ", A1 ⨯ A2];
printed10[{v1x_, v1y_, w1_}, {v2x_, v2y_, w2_}] := {w1 v2y - w2 v1y, w2 v1x - w1 v2x, 0};
Print["[A1, A2] by (10) as printed: ", printed10[{-a, 0, 0}, {0, 0, -b}]];
check["DA = (0, a b, 0) dp1∧dp2", 𝒟[𝒜1] == lie[gSE[2]][0, a b, 0] (ⅆp1 ∧ ⅆp2)]
check["(10) as printed is minus the commutator",
  Simplify[printed10[{v1x, v1y, w1}, {v2x, v2y, w2}] ==
    -components[lie[gSE[2]][v1x, v1y, w1] ⨯ lie[gSE[2]][v2x, v2y, w2]]]]
phasePerArea[e_] := components[vee[gSE[2]][MatrixLog[matrixOf[
     geometricPhase[𝒜1 /. {a -> 1, b -> 1}, polygon[{{0, 0}, {e, 0}, {e, e}, {0, e}}]]]]]]/e^2;
Print[Table[{e, phasePerArea[e]}, {e, {0.1, 0.02, 0.01}}]];
check["small loops: phase/e^2 -> -DA = (0, -1, 0) at a = b = 1", Norm[phasePerArea[0.01] - {0, -1, 0}] < 0.02]
```

### Line by line

**1. `chart[{p1, p2}]`: the shape space.** The robot's shape is described by the paper's two variables φ₁ and φ₂, here `p1` and `p2`, which say how its two wheels have been rolled.

**2. `𝒜1 = lie[gSE[2]][-a, 0, 0] ⅆp1 + lie[gSE[2]][0, 0, -b] ⅆp2`: the connection.**

- **The group** is SE(2), the rigid motions of the plane. A velocity of it, an element of 𝔰𝔢(2), has three components: forward, sideways and turning.
- **`lie[gSE[2]][-a, 0, 0] ⅆp1`:** changing φ₁ drives the body forward, by a per unit of φ₁.
- **`lie[gSE[2]][0, 0, -b] ⅆp2`:** changing φ₂ turns it, by b per unit.
- **The minus signs** are the paper's convention: the body's velocity is ξ = −𝒜(φ′) (eq. 29), so it is (a φ₁′, 0, b φ₂′).
- **The name:** the TA called it `𝒜1` so as not to overwrite anything else named `𝒜`.

**3. `A1 = …; A2 = …`: the two coefficients**, the 𝔰𝔢(2) elements multiplying ⅆp1 and ⅆp2, named so that their bracket can be computed.

**4. The three `Print` lines: the pieces of the curvature, shown before they are tested.**

- **`𝒟[𝒜1]`:** the curvature itself, computed by the language as ⅆ𝒜 − [𝒜, 𝒜].
- **`ⅆ𝒜1`:** the exterior derivative alone. It is zero, because `a` and `b` are constants.
- **`A1 ⨯ A2`:** the Lie bracket of *drive* and *turn*. In the language, `⨯` on 𝔰𝔢(2) is the matrix commutator of the paper's definition (6): the 3 × 3 matrices of the two twists, multiplied in both orders and subtracted.

**5. `printed10[…] := {w1 v2y - w2 v1y, w2 v1x - w1 v2x, 0}`: the paper's formula (10), as printed.** The TA typed in equation (10) exactly as the paper prints it, as a function of two twists (v₁ₓ, v₁ᵧ, ω₁) and (v₂ₓ, v₂ᵧ, ω₂), so that it can be compared with the commutator. The underscores (`v1x_`) make the names placeholders, so the function applies to any two twists.

**6. `Print[…, printed10[{-a, 0, 0}, {0, 0, -b}]]`:** formula (10) applied to the robot's two coefficients.

**7. The first `check`: the curvature.** It compares `𝒟[𝒜1]` with the two-form (0, ab, 0) ⅆp1∧ⅆp2. Here `lie[gSE[2]][0, a b, 0]` is the 𝔰𝔢(2) element pointing sideways, and `(ⅆp1 ∧ ⅆp2)` is the area form of the shape space.

**8. The second `check`: formula (10) against the commutator, in general.**

- **Symbolic twists:** both sides are computed for two arbitrary twists, with symbols v1x, v1y, w1, v2x, v2y, w2 in place of numbers.
- **`components[…]`:** turns the commutator's result into a plain list, for comparison with `printed10`'s list.
- **`Simplify[… == -…]`:** asks whether formula (10) equals *minus* the commutator for every pair of twists, not just the robot's.

**9. `phasePerArea[e_] := …`: the small-loop law, as a function of the loop's size.** Read from the inside out:

1. **`𝒜1 /. {a -> 1, b -> 1}`:** fixes a = b = 1, so the answer is a number.
2. **`polygon[{{0, 0}, {e, 0}, {e, e}, {0, e}}]`:** the gait, a square of side e in shape space: drive, turn, drive back, turn back.
3. **`geometricPhase[…]`:** integrates the motion round the square exactly. It returns the group element reached, a rigid motion of the plane.
4. **`matrixOf[…]`:** that motion as its 3 × 3 matrix.
5. **`MatrixLog[…]`:** the matrix logarithm, the twist whose exponential is that motion. This is the honest "phase per area": exp(−ε² 𝒟𝒜) is a statement about logarithms.
6. **`vee[gSE[2]][…]`, `components[…]`:** turn the twist matrix back into its three components.
7. **`/e^2`:** divides by the area.

**10. `Print[Table[{e, phasePerArea[e]}, {e, {0.1, 0.02, 0.01}}]]`:** the law, for three shrinking squares.

**11. The last `check`:** at e = 0.01, phase/ε² lies within 0.02 of (0, −1, 0), which is −𝒟𝒜 at a = b = 1.

### What the CCN Cloud answered

    DA = gpForm[2, <|{p1, p2} -> lieAlg[gSE[2], {0, a b, 0}]|>]
    dA = 0
    [A1, A2] by the commutator (6): lieAlg[gSE[2], {0, -(a b), 0}]
    [A1, A2] by (10) as printed: {0, a b, 0}
    ✓ DA = (0, a b, 0) dp1⋀dp2
    ✓ (10) as printed is minus the commutator
    {{0.1, {0.0499583, -0.998334, 0.}}, {0.02, {0.00999967, -0.999933, 0.}}, {0.01, {0.00499996, -0.999983, 0.}}}
    ✓ small loops: phase/e^2 -> -DA = (0, -1, 0) at a = b = 1

### Reading it

- **The first line** is the language's internal form of (0, ab, 0) ⅆp1∧ⅆp2. A two-form (`gpForm[2, …]`) has, on the pair (p1, p2), the 𝔰𝔢(2) value (0, ab, 0). When this answer was recorded, lines printed with `Print` showed this inner form, while the check lines showed the usual notation. Since the kernel's release of 30 November 2026, 05:58, `Print` lines show the usual notation too.
- **The derivative and the bracket.** ⅆ𝒜 = 0, and the commutator of drive and turn is (0, −ab, 0). So 𝒟𝒜 = 0 − (0, −ab, 0) = (0, ab, 0).
- **Formula (10) as printed** gives (0, ab, 0) for the same bracket: the opposite sign. The second check shows that this is no accident of these two twists. Formula (10) is minus the commutator for every pair, so it flips the sign of every curvature computed from it.
- **The table is the decisive evidence**, because it uses neither formula. For squares of side 0.1, 0.02 and 0.01, the sideways phase per area is −0.9983, −0.99993 and −0.99998: it settles at −1 = −ab, as phase ≈ exp(−ε² 𝒟𝒜) requires when 𝒟𝒜 = (0, ab, 0).
  - **The forward entry,** 0.050, 0.010 and 0.005, is ε/2. It goes to zero as the loop shrinks: a higher-order remainder.
  - **The turning entry** is zero throughout: the loops never turn the robot.

So the curvature is (0, ab, 0), and the paper's (0, −ab, 0) inherits the misprint in (10).

**Checked independently.** The same code was run again separately and gave the same values to every digit shown.

---

## Example 3 · Turning without pushing: the space robot (Lab §14; the paper's §3.2, Example 4) · a recorded answer of the TA

**The question:** *"The space robot, which turns −4.97° per arm cycle with zero angular momentum."*

**The TA's answer, in brief.** Yes, −4.97° is right, but only for one particular gait and one set of parameters that the Lab chose. The turn is not a fixed property of the robot.

- **The connection.** With zero angular momentum, Noether's law becomes a connection, 𝒜 = I⁻¹⟨J, ·⟩. For the Lab's values m = l = J = 1 and ρ = 1/2, it reads θ′ = −(a₁ψ₁′ + a₂ψ₂′), with aᵢ = (1 + cos ψᵢ/2)/(7/2 + cos ψ₁ + cos ψ₂).
- **The gait:** the arms trace the square (0, −1.2) → (1.2, −1.2) → (1.2, 0) → (0, 0) in (ψ₁, ψ₂).
- **The turn:** −0.0867166 rad, which is −4.97°.
- **The parameters:** the paper gives no numerical values, and the Lab marks these as illustrative.
- **A correction to the paper.** The momentum (23) as printed has m ρ cos ψᵢ off the diagonal; the correct coefficient is m ρ l cos ψᵢ. The two agree only when l = 1, as in the Lab's values.
- **To turn further, enclose more curvature:** Lab §16, *Choosing a gait*, maps ⅆ𝒜 and finds the best place for a circular gait.

### What the TA computed

```
chart[{q1, q2}];
massSpace = {{1, 0, 1 + Cos[q1]/2}, {0, 1, 1 + Cos[q2]/2},
             {1 + Cos[q1]/2, 1 + Cos[q2]/2, 7/2 + Cos[q1] + Cos[q2]}};
cat = lie[gR[1]][massSpace[[3, 1]]/massSpace[[3, 3]]] ⅆq1 + lie[gR[1]][massSpace[[3, 2]]/massSpace[[3, 3]]] ⅆq2;
turn = coords[geometricPhase[cat, polygon[{{0, -6/5}, {6/5, -6/5}, {6/5, 0}, {0, 0}}]]][[1]];
areaRule = -NIntegrate[components[(ⅆcat)[{1, 0}, {0, 1}]][[1]], {q1, 0, 1.2}, {q2, -1.2, 0}];
sym = coords[geometricPhase[cat, polygon[{{-1/2, -1/2}, {1/2, -1/2}, {1/2, 1/2}, {-1/2, 1/2}}]]][[1]];
{N[turn], N[turn/Degree], areaRule, areaRule/Degree, sym}
```

### Line by line

**1. `chart[{q1, q2}]`: the shape space.** The robot's shapes are its two arm angles, ψ₁ and ψ₂, written `q1` and `q2`.

**2. `massSpace = {…}`: the robot's inertia.** A body floats in space with an arm on each side. Its configuration is the two arm angles and the body's orientation θ. Its kinetic energy is ½ v·M v, with v = (ψ₁′, ψ₂′, θ′) and M this 3 × 3 matrix, for the Lab's values (the paper's m = l = J = 1 and ρ = 1/2).

- **The first two diagonal entries, 1:** the inertia of each arm turning on its own.
- **The last row (and column), 1 + cos ψᵢ/2:** how strongly each arm's motion is coupled to the body's rotation. This is the momentum of eq. (23), with its corrected coefficient m ρ l, equal to 1/2 here.
- **The last entry, 7/2 + cos ψ₁ + cos ψ₂:** the moment of inertia of the whole robot about its centre, the *locked* inertia I. It depends on the arms' angles.

**3. `cat = …`: the mechanical connection.**

- **Zero angular momentum.** The robot starts at rest and nothing outside acts on it, so its angular momentum, the last row of M times v, stays zero. That is one linear equation:

      θ′ = −(M₃₁ ψ₁′ + M₃₂ ψ₂′) / M₃₃

- **As a connection:** 𝒜 = (M₃₁/M₃₃) ⅆψ₁ + (M₃₂/M₃₃) ⅆψ₂, which is the paper's I⁻¹⟨J, ·⟩.
- **`massSpace[[3, 1]]/massSpace[[3, 3]]`:** entry (3, 1) of the matrix over entry (3, 3), that is, a₁.
- **`lie[gR[1]][…]`:** the body's orientation is one angle, so the group is one-dimensional and commutative. Orientations add.
- **The name `cat`** is the Lab's: the same law lets a falling cat turn over with no angular momentum.

**4. `turn = coords[geometricPhase[cat, polygon[…]]][[1]]`: one cycle of the arms.**

- **The gait** is the square with corners (0, −6/5), (6/5, −6/5), (6/5, 0), (0, 0), in that order:
  1. arm 1 swings from 0 to 1.2 rad while arm 2 is held at −1.2;
  2. arm 2 swings up to 0;
  3. arm 1 swings back;
  4. arm 2 swings back.
- **Exact fractions:** the TA wrote the corners as 6/5, so that the integration starts from exact numbers.
- **`geometricPhase`:** integrates θ′ round the square. `coords[…][[1]]` takes the one coordinate of the result, the angle turned.

**5. `areaRule = -NIntegrate[…]`: the same turn, from the curvature.**

- **`(ⅆcat)[{1, 0}, {0, 1}]`:** the curvature ⅆ𝒜 evaluated on the two unit directions of the shape space, its coefficient. The kernel gives it as

      2 (2 sin ψ₁ + sin(ψ₁ − ψ₂) − 2 sin ψ₂) / (7 + 2 cos ψ₁ + 2 cos ψ₂)²

- **`NIntegrate[…, {q1, 0, 1.2}, {q2, -1.2, 0}]`:** integrates that over the square the gait encloses.
- **The minus sign** is the paper's convention, phase = exp(−∮𝒜) = exp(−∬ ⅆ𝒜).
- **Why the two must agree.** Because the group is commutative, Stokes's theorem makes the turn round the loop equal to the curvature integrated over its inside: the area rule, exactly, not only for small loops.

**6. `sym = …`: a gait placed on the diagonal.** The same kind of square, now centred on ψ₁ = ψ₂ (from −1/2 to 1/2 in each angle). The curvature's formula changes sign when ψ₁ and ψ₂ are exchanged. So a square symmetric about the diagonal encloses as much positive curvature as negative, and should turn the body by exactly nothing.

**7. The last line:** the turn in radians and in degrees, the area rule in radians and in degrees, and the symmetric gait's turn.

### What the CCN Cloud answered

    {-0.08671664303237603, -4.968497659297683, -0.08671664315826323, -4.968497666510489, 0}

### Reading it

- **The turn:** −0.0867166 rad, which is −4.9685°. The body has rotated by about five degrees, although no torque ever acted on it and its angular momentum was zero throughout.
- **The area rule:** −0.0867166 rad again. The two methods differ only in the tenth decimal place, the accuracy of the numerical integration: the line integral round the gait and the curvature integrated over its inside are the same number.
- **The symmetric gait:** exactly 0, as the symmetry requires. That is why the Lab places its gait off the diagonal.
- **The turn depends on the gait and on the parameters.** −4.97° is one gait, for one illustrative robot; a gait enclosing more curvature turns further (Lab §16).

**Checked independently.** The same code was run again separately and gave the same values to every digit shown; the paper's notebook (§3.2) confirms that the parameters are illustrative and that (23) needs m ρ l.

---

## Example 4 · Foucault's pendulum in Dublin (Lab §11) · a recorded answer of the TA

**The question:** *"At what rate does a Foucault pendulum turn in Dublin?"*

**The TA's answer, in brief.** In Dublin a Foucault pendulum's swing plane turns about **12.0° an hour**, clockwise as seen from above: about 289° per sidereal day, so one full turn takes roughly 29.8 hours.

- **From the Lab:** §11 treats the pendulum as parallel transport on the sphere. The connection is 𝒜 = −cos θ ⅆφ, with θ the colatitude. Carrying the pendulum once round its circle of latitude, which takes one sidereal day, turns the swing plane by 360° × sin λ, where λ is the latitude.
- **From general knowledge, said so:** Dublin's latitude, which it took as λ ≈ 53.35° N, and the clockwise direction in the northern hemisphere. The pack works only Paris (about 11.3° an hour), the North Pole and the Equator. The house rules ask the TA to say when it goes beyond the pack, and it did.
- **The hours:** 12.03° if the sidereal day is divided into 24 sidereal hours, as the Lab does; 12.07° per ordinary clock hour, the pack's 15.04° × sin λ.
- **One full turn** takes 1/sin λ ≈ 1.246 sidereal days, about 29.8 hours. The rate is high because Dublin is far north, where sin λ is large.

### What the TA computed

It used the Lab's §11 cell unchanged, with the latitude set to Dublin's, and printed three further numbers:

```
chart[{th, ph}];
𝒜S = lie[gR[1]][-Cos[th]] ⅆph;
latitudeLoop[t0_] := curve[Function[s, {t0, s}], {0, 2 Pi}];
foucault[latitudeDeg_] := With[{turn = Mod[-coords[geometricPhase[𝒜S, latitudeLoop[(90 - latitudeDeg) Degree]]][[1]], 2 Pi]},
   <|"latitude" -> latitudeDeg, "turn per day (deg)" -> N[(2 Pi - turn)/Degree], "degrees per hour" -> N[(2 Pi - turn)/Degree/24]|>];
d = foucault[53.35];
Print[d];
Print["per solar hour: ", N[d["turn per day (deg)"]/(23 + 56/60 + 4.0905/3600)]];
Print["hours per full turn (sidereal days): ", N[1/Sin[53.35 Degree]]];
check["Dublin: 360 sin(53.35 deg) per sidereal day", Abs[d["turn per day (deg)"] - 360 Sin[53.35 Degree]] < 10^-6]
```

### Line by line

**1. `chart[{th, ph}]`: the sphere.** A point of the Earth's surface is given by its colatitude θ, the angle from the North Pole, and its longitude φ.

**2. `𝒜S = lie[gR[1]][-Cos[th]] ⅆph`: the sphere's connection.**

- **Parallel transport.** A pendulum's swing plane is carried round by the Earth, but nothing twists it about the vertical: it is *parallel transported* along the circle of latitude.
- **Measured against the local frame.** Against the local north and east, a direction carried east turns at −cos θ per unit of longitude. That is the sphere's own (Levi-Civita) connection.
- **`lie[gR[1]][…]`:** the group is the circle of directions, a single angle, and commutative.

**3. `latitudeLoop[t0_] := curve[Function[s, {t0, s}], {0, 2 Pi}]`: one day.** The circle of colatitude t₀, traced once in longitude, from 0 to 2π, as the Earth turns once.

**4. `foucault[latitudeDeg_] := With[{turn = …}, <|…|>]`: the turn, for any latitude.** Read from the inside out:

1. **`(90 - latitudeDeg) Degree`:** latitude to colatitude, in radians.
2. **`geometricPhase[𝒜S, latitudeLoop[…]]`:** the holonomy round that circle, the angle by which a direction carried once round comes back turned against the local frame. For colatitude t₀ it is 2π cos t₀.
3. **`Mod[-…, 2 Pi]`:** minus that angle, taken modulo a full turn. Angles that differ by full turns describe the same direction.
4. **`2 Pi - turn`:** the swing plane's turn relative to the ground. In the course of the day the local frame itself turns once with the Earth, and the pendulum's plane falls behind it by this much.
5. **`/Degree`, and `/Degree/24`:** that turn in degrees per day, and per sidereal hour.
6. **`<|"latitude" -> …, … |>`:** an association, a small labelled table of the three numbers.

**5. `d = foucault[53.35]; Print[d]`:** Dublin, at latitude 53.35° N (from general knowledge, as the TA said), and its table printed.

**6. `Print["per solar hour: ", N[d["turn per day (deg)"]/(23 + 56/60 + 4.0905/3600)]]`: per clock hour.** The Earth turns once relative to the stars in a sidereal day of 23 h 56 min 4.0905 s. That length, written in hours, is 23 + 56/60 + 4.0905/3600. Dividing the day's turn by it gives the rate per ordinary hour.

**7. `Print["hours per full turn (sidereal days): ", N[1/Sin[53.35 Degree]]]`: how long one full turn of the plane takes.** The plane turns 360° × sin λ per sidereal day, so a full 360° takes 1/sin λ sidereal days. The label's first word is a slip: the number printed is in **sidereal days**, not hours. The TA's answer gives it correctly, 1.246 days, about 29.8 hours.

**8. The `check`:** the turn per day must equal 360° × sin 53.35°, the classical Foucault law, to within 10⁻⁶ of a degree.

### What the CCN Cloud answered

    <|latitude -> 53.35, turn per day (deg) -> 288.827, degrees per hour -> 12.0345|>
    per solar hour: 12.0674
    hours per full turn (sidereal days): 1.24642
    ✓ Dublin: 360 sin(53.35 deg) per sidereal day

### Reading it

- **Per day:** the swing plane turns **288.83°** relative to the ground in one turn of the Earth, which is 360° × sin 53.35°. The check passed.
- **Per hour:** 288.83° / 24 = **12.03°** per sidereal hour, and 288.83° / 23.93 = **12.07°** per ordinary clock hour.
- **One full turn of the plane:** 1.246 sidereal days, which is 1.246 × 23.93 = about **29.8 hours**.
- **The general law** behind the cell is the phase 2π cos t₀ round the circle of colatitude t₀. Modulo a full turn, that is minus the solid angle the circle encloses: the curvature of the sphere times the area of the cap. Foucault's pendulum is the area rule on the sphere.

**Checked independently.** The same computation was run again separately and gave the same values: 288.827°, 12.0345° and 12.0674° an hour, 1.24642 days, which is 29.83 hours.

---

## Example 5 · Berry's phase (Lab §12) · a recorded answer of the TA

**The question:** *"A spin-½ is turned slowly round a cone of half-angle 60°. What is its Berry phase?"*

**The TA's answer, in brief.** The Berry phase is **−π/2**, about −1.5708 rad, for the cone's axis along the field and one turn in the positive φ direction.

- **The rule** (Lab §12): a spin-½ turned slowly round a cone comes back with phase −½ Ω, where Ω = 2π(1 − cos θ₀) is the cone's solid angle. For θ₀ = 60°, cos θ₀ = ½, so Ω = π, and the phase is −π/2.
- **In the Lab's terms:** the Berry connection is 𝒜 = −sin²(θ/2) ⅆφ. Its derivative is ⅆ𝒜 = −½ sin θ ⅆθ∧ⅆφ, minus half the sphere's area element, so "curvature × area" gives −½ times the area of the cap. This is the sphere's connection from §11 (Foucault's pendulum) at half strength.
- **What changes the sign:**
  - turning the other way gives +π/2;
  - the spin-down state picks up the opposite sign, +π/2.
- **The source.** Both of these are correct (checked below), though the second goes beyond the pack, which treats only the spin-up state. The house rules ask the TA to say so, and here it did not.

### What the TA computed

```
spinUp[t_, p_] := {Cos[t/2], E^(I p) Sin[t/2]};
chart[{th, ph}];
𝒜B = lie[gR[1]][Simplify[I Conjugate[spinUp[th, ph]] . D[spinUp[th, ph], ph], {th, ph} ∈ Reals]] ⅆph;
berry = lineIntegral[𝒜B, curve[Function[s, {Pi/3, s}], {0, 2 Pi}]]
check["Berry phase at 60 deg is -Pi/2 = -(1/2) solid angle", components[berry][[1]] == -Pi/2 && 2 Pi (1 - Cos[Pi/3]) == Pi]
N[components[berry][[1]]]
```

### Line by line

**1. `spinUp[t_, p_] := {Cos[t/2], E^(I p) Sin[t/2]}`: the quantum state.**

- **What it is:** the state of a spin-½ pointing along the direction with colatitude θ and longitude φ, written as two complex amplitudes, the parts "up" and "down" along the axis: cos(θ/2) and e^(iφ) sin(θ/2).
- **The half-angles:** characteristic of spin-½. Turning the direction by 360° changes the state only by a sign.
- **`E^(I p)`:** the complex phase e^(iφ). `I` is the imaginary unit.

**2. `chart[{th, ph}]`:** the sphere of directions, by colatitude θ and longitude φ.

**3. `𝒜B = lie[gR[1]][…] ⅆph`: Berry's connection.** As the direction is turned slowly, the state follows it, and picks up a phase. Read from the inside out:

1. **`D[spinUp[th, ph], ph]`:** how the state changes as φ changes, ∂ψ/∂φ.
2. **`Conjugate[spinUp[th, ph]] . …`:** the overlap ⟨ψ|∂ψ/∂φ⟩: the part of that change that lies along the state itself.
3. **`I …`:** times i. The rate at which the state's phase turns per unit of φ is i⟨ψ|∂ψ/∂φ⟩.
4. **`Simplify[…, {th, ph} ∈ Reals]`:** simplifies it for real angles, to −sin²(θ/2).
5. **`lie[gR[1]][…] ⅆph`:** makes it a connection on the sphere with the circle of phases as its group, so the language can integrate it and differentiate it like every other connection in the Lab.

**4. `berry = lineIntegral[𝒜B, curve[Function[s, {Pi/3, s}], {0, 2 Pi}]]`: once round the cone.**

- **The loop:** the circle of colatitude π/3 (that is, 60°), traced once as φ runs from 0 to 2π. This is the spin's direction going round the cone.
- **`lineIntegral`:** integrates the connection round it. For a commutative group the phase is this integral, read as an angle.
- **No semicolon:** the line ends without one, so its value is computed, but the kernel returns only the value of the cell's last line.

**5. The `check`:** two claims at once, joined by `&&` ("and"):

- the phase is exactly −π/2;
- the cone's solid angle, 2π(1 − cos 60°), is exactly π.

Together they say that the phase is minus half the solid angle.

**6. `N[components[berry][[1]]]`:** the phase as a decimal number.

### What the CCN Cloud answered

    ✓ Berry phase at 60 deg is -Pi/2 = -(1/2) solid angle
    -1.5707963267948966

### Reading it

- **The phase:** exactly −π/2, which is −1.5707963… The check passed. The phase is minus half the cone's solid angle.
- **Why half.** The connection's derivative is ⅆ𝒜 = −½ sin θ ⅆθ∧ⅆφ, and the sphere's area element is sin θ ⅆθ∧ⅆφ. So the curvature is minus one half per unit area, and by the area rule the phase round any loop is minus half the solid angle it encloses.
- **The same geometry as Foucault's pendulum.** The pendulum's frame comes back turned by minus the solid angle (modulo a full turn), the spin-½ by minus half of it. In the physicists' picture, the spin's Berry connection is the field of a magnetic monopole of strength ½ at the centre of the sphere.

**Checked independently.** The same code was run again separately, and gave −π/2. Going round the other way gives +π/2. The spin-down state, (−e^(−iφ) sin(θ/2), cos(θ/2)), has connection +sin²(θ/2) ⅆφ and phase +π/2. The TA's two further statements are therefore correct.

---

## Notes

- **Where the code comes from.** All five are the TA's own, as it wrote them on 30 November 2026. It adapted the Lab's cells (§9, §11, §12, §14, §15) for each question. Every output above is quoted as the kernel returned it.
- **What the TA can be trusted for.** Its explanations are its own words, and can be wrong; its computations are what the kernel returned. Where the two disagree, believe the kernel, and ask again. The TA is examined on fifteen questions, with a reference answer beside each (`ta/exam.json`), and its record will be published here.
- **The paper.** S. D. Kelly and R. M. Murray, "Geometric phases and robotic locomotion", Caltech CDS Technical Report 94-014 (1994); *J. Robotic Systems* 12(6), 417–431 (1995).
- **The swimmer.** A. Najafi and R. Golestanian, *Phys. Rev. E* 69, 062901 (2004); D. J. Earl, C. M. Pooley, J. F. Ryder, I. Bredberg and J. M. Yeomans, *J. Chem. Phys.* 126, 064703 (2007).

---

© Computational Classnotes · CC BY-NC-SA 4.0
