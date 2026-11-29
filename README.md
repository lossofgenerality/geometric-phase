# Geometric phase

*Updated 29 November 2026, 23:05 UTC. By Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory, Computational Classnotes.*

1. **What it is.** A section-by-section computation, in Wolfram Language, of S. D. Kelly and R. M. Murray, *Geometric Phases and Robotic Locomotion*, CDS Technical Report 94-014, California Institute of Technology, 1994 (http://www.cds.caltech.edu/~murray/preprints/cds94-014.pdf, linked, not reproduced). Its emphasis is the geometric phase itself: the net motion produced by a closed loop of shapes, computed as the holonomy of a connection.

2. **What is here.**
   2.1. `Geometric-Phases-Locomotion.nb`: the notebook, 21 numbered input cells, each with its identifier, under text cells that mark what was read from the paper (👁️‍🗨️) and what is a comment (🗣). Open it in a fresh kernel and evaluate it in order; it carries no outputs.
   2.2. `src/cells/*.txt` and `src/notebook.json`: the same cells as plain text, and the notebook's layout, from which the notebook is built. Text, so that changes can be read in a diff.
   2.3. `Geometric-Phase-Language.nb`: the algebraic language of the paper in Wolfram symbols and operators. Its formulas are typed as printed: g₁ ∘ g₂, g⁻¹, ξ₁ ⨯ ξ₂ (the Lie bracket), Ad_g ξ, Exp[ξ], ⟨J, ξ⟩, h ⊙ (x, g), ⅆφ, ∧, ⅆ (the exterior derivative), 𝒜 = ξ₁ ⅆφ₁ + ξ₂ ⅆφ₂, 𝒟[𝒜] (the curvature), geometricPhase[𝒜, loop]. Three cells: the language, a glossary, and the paper written in it (26 checks, all True). Its sources are in `src/language/`.
   2.4. `Geometric-Phase-Lab.nb`: the **Geometric Phase Lab**, sixteen sections in four parts (foundations: vectors and frames, vector calculus as forms, curves and surfaces; manifolds: charts, vector fields and flows, forms, Lie groups; bundles: connections, curvature and holonomy, nonholonomic constraints; the geometric phase: Foucault's pendulum, Berry's phase, locomotion, the mechanical connection, low-Reynolds swimming, choosing a gait), every one written in the language of 2.3; 55 checks, all True, run from the notebook's own cells. Sources in `lab/`.
   2.5. `docs/index.html`: *Geometric phases in motion*, a three.js page that animates eight of the examples in 3D and integrates each connection live, comparing the phase of every cycle with the notebook.

3. **What the notebook computes.** The library (Lie groups, horizontal lifts, reconstruction, the geometric phase of a loop, curvature, the area rule, the subspaces h₁, h₂, … and Proposition 5); §1 parallel parking; §2 the two-wheeled robot, rigid motions, bundles and connections, and the geometric phase on the sphere; §3 connections from constraints and from conservation laws, and the inchworm; §4 the steering algorithm, area rules, controllability and gaits (Figures 9 and 10); §5 the car, sidewinding (with Appendix B) and the tripod gait; Appendix A by vector fields on M × SE(2); a summary table; and what each reference contributes.

4. **Checked against the paper.** 76 checks, run from the notebook's own cells on 29 November 2026: 66 print True; the 10 that print False are deliberate tests of the printed formulas. Together they confirm the paper's results and locate its misprints: equations (2), (7), (10), (11), (16), (17), the SE(3) exponential, the sign of (36), Example 8's curvature, and the sign of y(1) in §5.2. Appendix B, as transcribed, does not yet give a θ-independent connection; this is reported, not forced.

5. **Conventions.** Body velocity of a horizontal motion ξ = −A(x)·ẋ; bracket = matrix commutator; curvature DA = dA − [A, A]; for a small loop of signed area ε², the phase is exp(−ε² DA).

---
© Computational Classnotes · CC BY-NC-SA 4.0
