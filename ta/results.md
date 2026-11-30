Results of the Lab, each computed and checked in its notebooks (GitHub geometric-phase), and the references behind them.

- The curvature is the phase per unit area: for a small loop of area ε², phase ≈ exp(−ε² 𝒟𝒜) (Lab §9). For an abelian group the phase is exactly the area integral of ⅆ𝒜 (the area rule).
- Two-wheeled robot: 𝒟𝒜 = (0, ab, 0) ⅆφ₁∧ⅆφ₂, so its loops move it sideways but never turn it; weakly, not strongly, controllable. The paper prints (0, −ab, 0) in Example 8, from its bracket (10), printed with the opposite sign.
- Kinematic car (§5.1): parallel parking, drive once and steer twice, gives the pure sideways step (0, 0.649, 0) for steering amplitude b = 0.4; ranks of h₂ + … + hₖ are 1, 2, 3: strongly controllable.
- Robot with fixed orientation (§4.4, Figure 10, ρ = 1): gait 1–1 gives (0, 2.76); the alternate phase (2.33, −1.49); gait 1–2 (0.72, 0).
- Planar space robot (§3.2, Lab §14): zero angular momentum gives the connection θ′ = −(a₁ψ₁′ + a₂ψ₂′), with a₁ = (1 + cos ψ₁/2)/(7/2 + cos ψ₁ + cos ψ₂) and a₂ = (1 + cos ψ₂/2)/(7/2 + cos ψ₁ + cos ψ₂) for the Lab's parameters. The square gait (0, −1.2) → (1.2, −1.2) → (1.2, 0) → (0, 0) turns the body by −0.0867166 rad. A gait symmetric about ψ₁ = ψ₂ turns it by nothing. The paper's (23) needs m ρ l, not m ρ, off the diagonal.
- Inchworm (§4.2): the caterpillar gait moves it 1/6 of its length per cycle, by line integral, area rule and reconstruction.
- Sidewinder (§5.2): x(1) = 1/3, y(1) = −1/6 for the loop as drawn (the paper prints y(1) = 1/6). Appendix B, the full sidewinder connection, is open: as transcribed it depends on θ.
- Tripod gait (§5.3): curvatures and bracket span 𝔰𝔢(2); 0.632 per stride for the Lab's illustrative leg length.
- Three-sphere swimmer (Lab §15; Najafi and Golestanian, Phys. Rev. E 69, 062901, 2004; corrected by Earl, Pooley, Ryder, Bredberg and Yeomans, J. Chem. Phys. 126, 064703, 2007, eq. 22): curvature −7a/(12L²); a square stroke of side ε moves it (7/12) a (ε/L)². With a → 0 the connection is exact and no stroke moves it: Purcell's scallop theorem. With a = 0.1, ε = 1, L = 10 a stroke moves it about 5.8 × 10⁻⁴ by the small-stroke law (5.3 × 10⁻⁴ integrated exactly).
- Foucault's pendulum (Lab §11): the swing plane turns 360° × sin(latitude) per sidereal day, 15.04° × sin λ per hour (about 11.3° an hour in Paris, where Foucault showed it in 1851).
- Berry's phase (Lab §12): a spin-½ turned slowly round a cone returns with phase −Ω/2, Ω the cone's solid angle 2π(1 − cos θ₀).
- Gauss–Bonnet (Lab §3): the torus's total curvature is 0; a surface's frame connection has the Gauss curvature times area as its derivative.
- Charts (Lab §4): the north stereographic chart reverses orientation; the pullback of the sphere's area form is −4/(1 + u² + v²)² ⅆu∧ⅆv.
- Vector fields (Lab §5): the brackets of the rotation vector fields on the sphere have the sign opposite to those of 𝔰𝔬(3): [X, Y] is minus the rotation about the third axis. On 𝔰𝔬(3) itself the bracket is the cross product.
- BCH (Lab §7): exp(εξ) exp(εη) = exp(ε(ξ + η) + ε²/2 [ξ, η] + O(ε³)).
- The paper's other misprints, found and corrected: (2) J₂ for J_w and the (2,2) entry; (7) the SE(2) matrix with a 1 in its corner; (11) and the SE(3) exponential, |ω| where |ω|² is needed; (16) u − ωx for u − ωy; (17) the inner vector's second entry; (36) the signs of the clockwise loop; (52) a sign that belongs to right-invariant fields.
