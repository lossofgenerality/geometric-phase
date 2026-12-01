import re
core = open('sidewind_core.wl').read()
blk = re.split(r'\n(?=\(\* ---- )', core.strip())
G = []
def T(s): G.append(["Text", s])
def S(s): G.append(["Section", s])
def SS(s): G.append(["Subsection", s])
def I(s): G.append(["Input", s])
def Item(s): G.append(["Item", s])

I('''(* the Lab's language, from the repository (or from the drive's copy), and the check function *)
Get["https://raw.githubusercontent.com/lossofgenerality/geometric-phase/main/src/language/gp_language.txt"];
check[label_String, test_] := Row[{Style[label, Bold], ":  ", TrueQ[test]}];''')
S("1. The animal and its template")
T("The sidewinder rattlesnake (Crotalus cerastes) crosses loose sand by lifting alternate sections of its body, moving them sideways through the air, and setting them down in static contact at a new place; it leaves a row of parallel tracks, and moves at a large angle to its own body axis. Astley, Gong, Dai, Travers, Serrano, Vela, Choset, Mendelson, Hu and Goldman (PNAS 112, 6200–6205, 2015) showed that the whole gait is described by two travelling waves of the same frequency: a horizontal wave of body bending and a vertical wave of lifting, a quarter-cycle apart (ϕ = ±90°). The vertical wave decides which parts of the body touch the sand; the horizontal wave moves the rest.")
T("They found that the snakes turn by changing one wave at a time, and confirmed it with a 16-joint snake robot (joints alternating between horizontal and vertical bending, 94 cm long):")
Item("differential turning: an amplitude gradient along the horizontal wave, so that one end travels farther than the other (snakes: 26° ± 18° per cycle);")
Item("reversal turning: a jump of 180° in the phase of the vertical wave, which swaps the parts that touch and the parts that lift (snakes: 89° ± 28° per cycle, up to 177°);")
Item("frequency turning, found with the robot and not seen in snakes: the vertical wave given 0.6 or 1.3 times the horizontal wave's spatial frequency, which turns the robot almost in place (up to 127° per cycle).")
T("This notebook makes the template a geometric-phase problem in the Lab's language. The shape is the phase τ of the two waves; one cycle of τ is a closed loop of shapes; the motion it buys is the holonomy of a connection on SE(2). The paper gives the template and the measurements, but no connection: the force law below is ours, the simplest that has the property the paper emphasises, that the segments in contact barely slip.")

S("2. The posture")
I(blk[0])
T("Call by call:")
Item("nJ, ell, sJ, yawQ: sixteen joints at s = 1/17, …, 16/17 along a body of length 1 (so all lengths are in body lengths); odd joints bend in the plane (yaw), even joints bend up and down (pitch), as on the robot.")
Item("waves[tau, p]: the two waves at phase τ, as joint angles: A_h (1 + g(s − 1/2)) sin(2πξ s − τ) for the horizontal wave and A_v sin(2πξ r s − τ + ϕ) for the vertical one. As τ increases the crests move toward the tail, as in the animal. p is an association of the template's constants: amplitudes Ah and Av, spatial frequency xi (waves per body length), the ratio r of the vertical to the horizontal spatial frequency (1 for straight sidewinding), the phase offset phi, and the amplitude gradient grad (0 for straight sidewinding).")
I(blk[1])
Item("backbone[tau, p]: the headings th of the 17 links, adding the yaw angles one by one from the head; the link midpoints in the plane (MovingAverage of the joint positions); and the height z of each link, the vertical wave sampled at the link's middle. The vertical wave is used for lifting only: its small effect on the shape seen from above is neglected.")
Item("bodyShape[tau, p]: the same posture in the body frame, centred on the mean of the midpoints and turned to the mean heading. A body frame must be chosen before velocities can be split into shape and motion; this one (centre of mass, mean orientation) is the usual choice for snakes.")
I('''p0 = <|"Ah" -> 0.7, "Av" -> 0.25, "xi" -> 1., "ratio" -> 1., "phi" -> -Pi/2, "grad" -> 0.|>;
snake3D[tau_, p_, zc_ : 0.] := Module[{q, a, z, ends},
   {q, a, z} = bodyShape[tau, p];
   ends = Table[{q[[k]] - ell/2 {Cos[a[[k]]], Sin[a[[k]]]}, q[[k]] + ell/2 {Cos[a[[k]]], Sin[a[[k]]]}}, {k, Length[q]}];
   Graphics3D[{CapForm["Round"], Table[If[z[[k]] < zc, {RGBColor[0.55, 0.3, 0.12], Tube[Append[#, 0.012] & /@ ends[[k]], 0.012]},
        {RGBColor[0.85, 0.7, 0.45], Tube[Append[#, 0.012 + 0.6 (z[[k]] - zc)] & /@ ends[[k]], 0.012]}], {k, Length[q]}],
     {GrayLevel[0.9], Polygon[{{-0.6, -0.4, 0}, {0.6, -0.4, 0}, {0.6, 0.4, 0}, {-0.6, 0.4, 0}}]}},
    Boxed -> False, Lighting -> "Neutral", ViewPoint -> {0.4, -2.6, 1.6}, ImageSize -> 180]];
Row[Table[snake3D[t, p0], {t, 0, 3 Pi/2, Pi/2}]]''')
T("Expected: four postures a quarter-cycle apart, the robot's “elliptical helix”. Dark links touch the sand; light links are lifted (heights exaggerated). The contact patches move toward the tail as τ grows, and about half the body is down at any moment (the snakes keep 44% static).")
I('''check["about half of the links touch the sand", Abs[Mean[Table[Count[bodyShape[t, p0][[3]], z_ /; z < 0], {t, 0., 2 Pi, 0.05}]]/17 - 1/2] < 0.02]
check["the posture repeats after one cycle", Max[Abs[bodyShape[0., p0][[1]] - bodyShape[2. Pi, p0][[1]]]] < 10^-9]''')

S("3. The connection: least slip where the body touches")
I(blk[2])
T("Call by call:")
Item("A link in contact feels friction against its velocity over the ground. Its velocity, in the body frame, is the body's own velocity (v_x, v_y, ω) carried to the link, plus the link's velocity in the body frame from the change of shape: u = (v_x − ω q_y, v_y + ω q_x) + dq/dτ · τ′. The matrix M is that first term.")
Item("The force from each contact is −W u, with W = c_t t tᵀ + c_n n nᵀ for the link's tangent t and normal n: viscous-like friction along and across the link. With no inertia (the snake is slow and the sand dissipative), the forces and torques of all contacts must add up to zero. That is a set of three linear equations for (v_x, v_y, ω), which is the minimum of the total weighted slip Σ uᵀ W u: the snake moves so that the parts that touch slide as little as they can. K and F are the normal equations, and LinearSolve solves them.")
Item("The result is linear in the speed of the waves: the body velocity is −𝒜(τ) τ′, and connectionAt returns −𝒜(τ) as an element of \U0001D530\U0001D522(2), lie[gSE[2]][v_x, v_y, ω]. This is Kelly and Murray's connection, eq. (29), here found from a force law instead of from a constraint. Its value jumps whenever a link touches down or lifts off: the connection is piecewise smooth.")
Item("Options: \"ct\" and \"cn\" set the friction along and across a link (equal for static contact on sand, the default), and \"zc\" the height below which a link is in contact. τ_?NumericQ: the connection is computed numerically, at numbers only. d = 10⁻⁴ is the step of the central difference for dq/dτ.")
I('''{connectionAt[0.3, p0], connectionAt[0.3, p0, "cn" -> 3.]}''')

S("4. The geometric phase of one cycle")
I(blk[3])
Item("cycle[p, n]: the holonomy of the loop τ = 0 → 2π, by n small steps: each multiplies the group element by Exp of the connection times the step, g ← g ∘ exp(h 𝒜), in the language's own operators. This is the path-ordered exponential of Kelly and Murray's reconstruction equation g′ = g ξ̂; no average is taken, so the result is exact as n grows, not only for small loops.")
Item("perCycle[g]: the coordinates of the holonomy: the displacement along and across the body axis, in body lengths, and the turn in degrees.")
I('''straight = cycle[p0];
perCycle[straight]''')
T("Expected: about 0.52 body lengths sideways per cycle, a small drift along the body (0.03) and a turn of about a hundredth of a degree, nothing: the snake moves almost at right angles to its own axis, which is sidewinding.")
I('''check["it moves sideways, at right angles to its body", Abs[coords[straight][[2]]] > 10 Abs[coords[straight][[1]]] && Abs[coords[straight][[3]]] < 10^-3]
check["the result has converged: 720 and 1440 steps agree to 10^-3", Max[Abs[coords[straight] - coords[cycle[p0, 1440]]]] < 10^-3]
check["it is geometric: a cycle run at an uneven speed buys the same motion", Module[{g = identityElem[gSE[2]], w = # + 0.4 Sin[#] &, n = 1440, t0, t1},
   Do[t0 = w[2. Pi (k - 1)/n]; t1 = w[2. Pi k/n]; g = g \\[SmallCircle] Exp[(t1 - t0) connectionAt[(t0 + t1)/2, p0]], {k, n}];
   Max[Abs[coords[g] - coords[straight]]] < 10^-3]]
check["friction across a link three times that along it changes the speed by about a tenth", 0.85 < coords[cycle[p0, 720, "cn" -> 3.]][[2]]/coords[straight][[2]] < 0.95]''')
T("The third check is the defining property of a geometric phase: the motion depends on the loop of shapes, not on how fast it is run (Kelly and Murray, §2). The fourth shows that the answer depends only mildly on the friction law: anisotropy is not what drives sidewinding.")
SS("The cycle in M, and its lift in the bundle (Kelly and Murray, Figure 2)")
T("Draw the shape space M through the horizontal wave's two modal amplitudes, w\u2081 = A_h cos \u03c4 and w\u2082 = A_h sin \u03c4: one cycle of the waves is a circle c(t) in M. Over each shape stands its fibre of positions; the lift c*(t) climbs the fibre by the position the snake has reached. It does not close: the gap on the starting fibre is the geometric phase of one cycle. Here the height is y, the motion across the body, for three cycles.")
I('''liftPath[p_, cycles_, n_ : 360] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n, out = {{0., 0., 0.}}},
   Do[g = g \\[SmallCircle] Exp[h connectionAt[(k - 1/2) h, p]]; AppendTo[out, coords[g]], {k, cycles n}]; out];
bundlePicture[p_, fibre_ : 2, cycles_ : 3, n_ : 360] := Module[{P = liftPath[p, cycles, n], w, base, lift, hs},
   w[k_] := p["Ah"] {Cos[2 Pi k/n], Sin[2 Pi k/n]};
   hs = 1.2/Max[Abs[P[[All, fibre]]]];
   base = Table[Append[w[k], 0], {k, 0, n}];
   lift = Table[Append[w[k], 0.2 + 1.2 + hs P[[k + 1, fibre]]], {k, 0, cycles n}];
   Graphics3D[{{Opacity[0.25], GrayLevel[0.7], Polygon[Table[1.3 p["Ah"] {Cos[a], Sin[a], 0}, {a, 0, 2 Pi, Pi/24}]]},
     {RGBColor[0.17, 0.43, 0.69], Thick, Line[base]}, {RGBColor[0.78, 0.22, 0.12], Thick, Line[lift[[1 ;; n + 1]]]},
     {RGBColor[0.78, 0.22, 0.12], Opacity[0.35], Line[lift[[n + 1 ;;]]]}, {GrayLevel[0.2], Line[{Append[w[0], 0], Append[w[0], 2.9]}]},
     {RGBColor[0.08, 0.5, 0.24], PointSize[0.025], Point[{lift[[1]], lift[[n + 1]]}]}},
    Boxed -> False, ViewPoint -> {2.4, -1.8, 1.1}, ImageSize -> 240, Lighting -> "Neutral"]];
Row[{bundlePicture[p0], bundlePicture[Append[p0, "grad" -> 0.8], 3]}, "   "]''')
T("Left, straight sidewinding with height y: the lift descends by the same 0.52 at every cycle, a regular staircase whose steps are the moments links touch down or lift off. Right, differential turning with height \u03b8: the lift climbs by the turn of each cycle. The same picture is drawn live, for every gait and setting, at the bottom of the page.")
I('''check["the lift's gap after one cycle is the holonomy", Module[{P = liftPath[p0, 1, 720]}, Max[Abs[Last[P] - coords[straight]]] < 10^-9]]''')

S("5. Turning, three ways")
I('''reversal = cycle[Append[p0, "phi" -> Pi/2]];
differential = Table[gr -> perCycle[cycle[Append[p0, "grad" -> gr]]], {gr, {-0.8, -0.4, 0.4, 0.8}}];
frequency = Table[r -> perCycle[cycle[Append[p0, "ratio" -> r]]], {r, {0.6, 0.8, 1.3}}];
{perCycle[reversal], differential, frequency}''')
T("Expected, with the model's numbers:")
Item("reversal (ϕ from −90° to +90°): the sideways motion changes sign, −0.52 to +0.52 body lengths per cycle, with no rotation of the body. The direction of travel turns by 180° within one cycle while the body keeps its orientation, which is the reversal turn of the snakes and the robot. The snakes' measured turns (89° ± 28°) are less than 180° because they pause and resume in between; the model gives the turn of the template itself.")
Item("differential (an amplitude gradient g): a steady turn whose sign follows the gradient's, about 6° per cycle for g = 0.4 and 13° for g = 0.8, with the speed almost unchanged. The snakes reached 26° ± 18°; the robot, limited by its joints, less.")
Item("frequency (the vertical wave 0.6 times as dense): the body turns by about 139° per cycle, which is almost a turn in place; at 0.8 by about 97° the other way, and at 1.3 by about 30°. The paper reports turns of up to 127° per cycle at a ratio of 0.6 on the robot: the model, which knows nothing of the robot's motors or of sand, finds the same effect at the same ratio, and of the same size.")
I('''check["reversal: the sideways motion changes sign, and the body does not turn", coords[reversal][[2]] coords[straight][[2]] < 0 && Abs[Abs[coords[reversal][[2]]/coords[straight][[2]]] - 1] < 0.01 && Abs[coords[reversal][[3]]] < 10^-3]
check["differential: the turn follows the sign of the gradient and grows with it", Module[{d = Values[differential][[All, "turn (deg)"]]}, d[[1]] < d[[2]] < 0 < d[[3]] < d[[4]]]]
check["frequency turning at a ratio of 0.6 turns the body by more than 100 degrees per cycle", Abs[(0.6 /. frequency)["turn (deg)"]] > 100]''')

S("6. The tracks")
I('''tracks[p_, cycles_, n_ : 240] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n, marks = {}, path = {}, q, a, z, R, x},
   Do[With[{tau = Mod[(k - 1/2) h, 2 Pi]},
      {q, a, z} = bodyShape[tau, p]; x = coords[g]; R = RotationMatrix[x[[3]]];
      AppendTo[path, x[[1 ;; 2]]];
      If[Mod[k, 6] == 0, Do[If[z[[j]] < 0, AppendTo[marks, x[[1 ;; 2]] + R . q[[j]]]], {j, Length[q]}]];
      g = g \\[SmallCircle] Exp[h connectionAt[tau, p]]], {k, cycles n}];
   Graphics[{{RGBColor[0.55, 0.3, 0.12], PointSize[0.006], Point[marks]}, {RGBColor[0.8, 0.2, 0.1], Thick, Line[path]}}, ImageSize -> 220, PlotRange -> All]];
Row[{tracks[p0, 3], tracks[Append[p0, "grad" -> 0.8], 6], tracks[Append[p0, "ratio" -> 0.6], 3]}, "   "]''')
T("Where the body touched the sand (brown) and the path of its centre (red), for three cycles of straight sidewinding, six of differential turning and three of frequency turning. The straight tracks are the snake's: short parallel strokes, set at an angle to the direction of travel, each made by a different part of the body in turn. Each mark is a link in contact; since the contacts barely slip, the marks of one patch pile up into a stroke.")

S("7. What is the paper's and what is ours")
Item("The paper's: the two-wave template, its three modulations, and the measurements quoted above (snakes and robot). The robot's layout (16 joints, alternating yaw and pitch).")
Item("Ours: the amplitudes and frequency (A_h = 0.7, A_v = 0.25, one wave per body length), chosen to look like the robot's elliptical helix; the contact rule (a link touches where the vertical wave is below its mean); and the force law (viscous-like friction on the links in contact, no inertia), whose solution is the least slip. Published geometric-mechanics models of sidewinding use resistive-force laws for granular media, measured for the substrate; the effects found here (sideways travel, reversal without rotation, differential turns, frequency turning near 0.6) do not need them, but their sizes would change.")
Item("The phase is computed as the holonomy of the loop, path-ordered, in the Lab's language: lie[gSE[2]], Exp, ∘ and coords are the language's (src/language/gp_language.txt).")
S("8. Sources")
Item("H. C. Astley, C. Gong, J. Dai, M. Travers, M. M. Serrano, P. A. Vela, H. Choset, J. R. Mendelson III, D. L. Hu and D. I. Goldman, Modulation of orthogonal body waves enables high maneuverability in sidewinding locomotion, PNAS 112 (2015) 6200–6205.")
Item("H. Marvi et al., Sidewinding with minimal slip: snake and robot ascent of sandy slopes, Science 346 (2014) 224–229 (ref. 9 of Astley et al.).")
Item("J. M. Rieser et al., Geometric phase predicts locomotion performance in undulating living systems across scales, PNAS (2024).")
Item("S. D. Kelly and R. M. Murray, Geometric phases and robotic locomotion, CDS 94-014, 1994: the connection, eq. (29), and the reconstruction equation.")
Item("J. P. Ostrowski, The mechanics and control of undulatory robotic locomotion, PhD thesis, Caltech, 1996.")
