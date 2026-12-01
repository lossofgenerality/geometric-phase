import re
core = open('spider_core.wl').read()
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
S("1. The animal and its gait")
T("Spiders walk on eight legs, numbered 1 to 4 from the front on each side, L for left and R for right. The gait described first, by Wilson in tarantulas (J. Exp. Biol. 47, 1967), and found in many spiders since, is the alternating tetrapod: L1, R2, L3 and R4 step together, then R1, L2, R3 and L4, so that the legs opposite each other and the legs next to each other on one side are half a cycle apart. Four feet are always on the ground. Slow walkers also use a wave gait, in which the steps run from the back legs to the front, and more feet are down at once.")
T("Legs make and break contact, and that is what made legged walking hard for geometric mechanics. Two recent papers settle it. Zhao, Bittner, Clifton, Gravish and Revzen (PNAS 119, 2022) showed with ants and with six- to twelve-legged robots that walking, with or without slipping, is principally kinematic: the body velocity is a connection times the rate of change of shape, as in slithering and in swimming at low Reynolds number. Hari Prasad, Hatton and Jayaram (IEEE RA-L, 2023) treated the contacts as a discrete part of the shape and showed how motion arises from switching between contact states.")
T("This notebook builds a spider on that basis, in the Lab's language. The shape is the phase τ of the gait; one stride is a closed loop of shapes; the motion it buys is the holonomy of a connection on SE(2). The force law is the one used for the sidewinder: the body moves so that the feet on the ground slip least. With four feet down, the feet cannot all stay still, because each sweeps an arc about its own hip, so the least slip is the natural rule. The spider itself, its leg layout and its numbers are ours.")

S("2. The legs")
I(blk[0])
T("Call by call:")
Item("legNames, hips: the eight legs and their hips on the prosoma, in the body frame, whose origin is the middle of the prosoma and whose x axis points forward. Lengths are in body lengths: prosoma and abdomen together are 1, and the legs reach farther than the body is long, as in most spiders.")
Item("beta, reach: the resting direction of each leg, measured from straight ahead (50° for leg 1, 135° for leg 4), and the distance from hip to foot. The two sides are mirror images; sides is +1 for the left legs and −1 for the right.")
Item("gaitPhases: the phase of each leg's step. \"tetrapod\" puts L1, R2, L3, R4 at 0 and the other four at π. \"wave\" lets each leg step a quarter-cycle after the one behind it, with the two sides half a cycle apart.")
I(blk[1])
Item("legPhase: where leg i is in its own step at gait phase τ, a number from 0 to 2π.")
Item("stanceQ: whether the foot is on the ground: for the first fraction D (the duty factor) of its step, unless the leg is lost. With the option \"lift\" -> False no foot ever leaves the ground; that is a control, used in section 4.")
Item("swingAngle: the leg's angle forward of its rest direction. During stance the foot sweeps back from +A to −A, by half a cosine; during swing it is carried forward again. legAmp is how the spider steers: k > 0 shortens the sweep of the right legs to A(1 − k), k < 0 that of the left legs to A(1 + k), and the other side keeps A. So k = 1 holds one side still and k = 2 reverses it, and no leg ever sweeps more than A.")
Item("footHeight: zero on the ground, a small arch in the air. It only draws the spider; the connection does not use it.")
Item("foot: the foot's position in the body frame, the hip plus the reach in the direction beta − swingAngle, mirrored for the right side.")
I('''p0 = <|"gait" -> "tetrapod", "A" -> 0.2, "k" -> 0., "duty" -> 0.5, "lost" -> {}|>;
spider3D[tau_, p_] := Module[{legs, knee},
   knee[i_] := With[{h = hips[[i]], f = foot[tau, i, p]}, Append[h + 0.45 (f - h), 0.3]];
   legs = Table[If[MemberQ[p["lost"], legNames[[i]]], Nothing,
      {If[stanceQ[tau, i, p], RGBColor[0.35, 0.2, 0.1], RGBColor[0.8, 0.62, 0.4]],
       Tube[{Append[hips[[i]], 0.08], knee[i], Append[foot[tau, i, p], footHeight[tau, i, p]]}, 0.012]}], {i, 8}];
   Graphics3D[{legs, {RGBColor[0.3, 0.18, 0.1], Ellipsoid[{0, 0, 0.08}, {0.2, 0.14, 0.07}], Ellipsoid[{-0.48, 0, 0.12}, {0.3, 0.2, 0.14}]},
     {GrayLevel[0.92], Polygon[{{-1.4, -1.3, 0}, {1.4, -1.3, 0}, {1.4, 1.3, 0}, {-1.4, 1.3, 0}}]}},
    Boxed -> False, Lighting -> "Neutral", ViewPoint -> {-1.4, -2.2, 2.0}, ImageSize -> 170]];
Row[Table[spider3D[t, p0], {t, 0, 3 Pi/2, Pi/2}]]''')
T("Expected: four postures a quarter-cycle apart. Dark legs are on the ground, light legs in the air. At τ = 0 and π/2 the feet of L1, R2, L3 and R4 are down; at π and 3π/2 the other four.")
T("Reading the colours. The light (yellow) legs are in the air: lifted off the floor and carried forward, pushing nothing. The dark legs are on the ground, pushing the body. The yellow legs are always one whole set, L1, R2, L3, R4 or R1, L2, R3, L4, and the sets swap every half stride: while one pushes, the other swings forward. Neighbouring legs are always in opposite sets, so the spider stands on a wide base of four feet at every moment. On the page Spider walking the colour is shaded by the foot's height, palest at the top of the arch. The connection of section 3 is built from the dark legs alone, and that is where the geometric phase comes from (section 4): the two halves of a stride move the legs the same way, but with different feet on the ground.")
I('''check["four feet are on the ground at every moment of the tetrapod gait", Union[Table[Count[Range[8], i_ /; stanceQ[t, i, p0]], {t, 0.01, 2 Pi, 0.05}]] == {4}]
check["the posture repeats after one stride", Max[Abs[Table[foot[0., i, p0] - foot[2. Pi, i, p0], {i, 8}]]] < 10^-9]''')
T("The sweep has a limit. Neighbouring legs on one side rest 25° to 30° apart (L2 and L3 are closest, 80° and 105°), and in the tetrapod gait they swing in antiphase, so their gap closes by 2A at the end of each sweep. Above A = 25°/2 = 0.218 rad the legs L2 and L3 would meet and cross. The Lab's spider sweeps A = 0.2 rad (11.5°), which keeps at least 2° between any two neighbours at every moment; steering (section 5) only ever shortens a sweep, never lengthens it.")
I('''legGap[p_] := Min[Table[With[{a = Table[ArcTan @@ (foot[t, i, p] - hips[[i]]), {i, 8}]},
     Min[Abs[Differences[a[[1 ;; 4]]]], Abs[Differences[a[[5 ;; 8]]]]]], {t, 0., 2 Pi, 2 Pi/360}]]/Degree;
{legGap[p0], legGap[Append[p0, "A" -> 0.25]]}''')
T("Expected: about 2.1° at A = 0.2, and 0° at A = 0.25, where neighbouring legs meet.")
I('''check["no two neighbouring legs meet: the smallest gap between them is more than 1 degree", legGap[p0] > 1]''')

S("3. The connection: least slip where the feet touch")
I(blk[2])
T("Call by call:")
Item("A foot on the ground at q in the body frame moves over the ground with the body's velocity (v_x, v_y, ω) carried to it, plus its own velocity in the body frame: u = (v_x − ω q_y, v_y + ω q_x) + dq/dτ · τ′. M is the first term.")
Item("Each foot on the ground resists with a force −u (viscous-like friction, the same in every direction). With no inertia the forces and torques add up to zero; that is three linear equations for (v_x, v_y, ω), and their solution is the least total slip Σ |u|². K and F are those equations, and LinearSolve solves them.")
Item("The answer is linear in τ′: the body velocity is −𝒜(τ) τ′, and connectionAt returns −𝒜(τ) as an element of \U0001D530\U0001D522(2). The connection jumps when a set of feet lifts and the other set lands: there is one connection for each set of feet on the ground, as Hari Prasad, Hatton and Jayaram describe.")
Item("Compared with the sidewinder: the body frame needs no averaging here, because the hips are fixed on the prosoma; and the contacts are points, so the friction has no direction along or across.")
I('''{connectionAt[0.5, p0], connectionAt[0.5 + Pi, p0]}''')
T("Expected: two elements of \U0001D530\U0001D522(2), (0.073, −0.024, 0.001) and (0.073, +0.024, −0.001): the same forward speed, and small sideways and turning speeds of opposite signs, because the two tetrapods are mirror images of each other and push the body slightly to opposite sides.")

S("4. The geometric phase of one stride")
I(blk[3])
Item("stride[p, n]: the holonomy of the loop τ = 0 → 2π, by n small steps, each g ← g ∘ exp(h 𝒜), in the language's operators: the path-ordered exponential of Kelly and Murray's reconstruction equation.")
Item("perStride[g]: forward and sideways displacement in body lengths, and the turn in degrees.")
I('''straight = stride[p0];
perStride[straight]''')
T("Expected: about 0.61 body lengths forward per stride, a sideways drift of 0.0015 and no turn at all (10⁻¹² degrees).")
I('''check["it walks straight ahead", coords[straight][[1]] > 0.5 && Abs[coords[straight][[2]]] < 0.01 coords[straight][[1]] && Abs[coords[straight][[3]]] < 10^-6]
check["the result has converged: 720 and 1440 steps agree to 10^-4", Max[Abs[coords[straight] - coords[stride[p0, 1440]]]] < 10^-4]
check["it is geometric: a stride at an uneven speed buys the same motion", Module[{g = identityElem[gSE[2]], w = # + 0.4 Sin[#] &, n = 1440, t0, t1},
   Do[t0 = w[2. Pi (k - 1)/n]; t1 = w[2. Pi k/n]; g = g \\[SmallCircle] Exp[(t1 - t0) connectionAt[(t0 + t1)/2, p0]], {k, n}];
   Max[Abs[coords[g] - coords[straight]]] < 10^-4]]
check["with every foot on the ground, the same leg movements buy nothing", Max[Abs[coords[stride[Append[p0, "lift" -> False]]]]] < 10^-9]''')
T("The last check is the heart of legged walking. With all eight feet down, the legs of the tetrapod gait only go back and forth along one line in shape space: tetrapod A at +a while tetrapod B is at −a, and back. A loop that goes back over its own path encloses nothing, and the holonomy is the identity, to rounding. The spider walks because the stroke out and the stroke back are made with different feet on the ground: two connections, one for each tetrapod, on the two halves of the same line. That is the sense in which contact switching makes a geometric phase.")

SS("Why: one line in shape space, two connections")
T("In the tetrapod gait every leg follows the same cosine, and the two sets are half a cycle apart: the legs of set A (L1, R2, L3, R4) are at +cos τ times their amplitude, those of set B (R1, L2, R3, L4) at −cos τ. So all eight angles are fixed by one number, u = cos τ. In one stride u falls from 1 to −1 (τ from 0 to π) and rises back from −1 to 1 (τ from π to 2π): the shape goes along a segment and comes back along the same segment.")
T("With every foot on the ground the connection depends on the shape alone, ξ = −𝒜(r) ṙ. At the phase 2π − τ the shape is the one it had at τ, moving the other way, so the small motion there is the inverse of the small motion at τ. The product of the stride's small motions is e₁ e₂ … eₙ eₙ⁻¹ … e₂⁻¹ e₁⁻¹, which collapses to the identity: exactly, in SE(2), however large the sweep and although SE(2) does not commute. This is Purcell's scallop theorem on dry ground: a stroke that retraces itself buys nothing.")
I('''n = 720; h = 2. Pi/n; down = Append[p0, "lift" -> False];
steps = Table[Exp[h connectionAt[(k - 1/2) h, down]], {k, n}];
Max[Table[Max[Abs[coords[steps[[k]] \\[SmallCircle] steps[[n + 1 - k]]]]], {k, n}]]''')
T("Expected: about 10⁻¹³. Each small motion e_k of the stroke out is undone by its partner e_{n+1−k} on the stroke back.")
I('''check["with every foot down, each small motion of the stroke back is the inverse of its partner on the stroke out", Max[Table[Max[Abs[coords[steps[[k]] \\[SmallCircle] steps[[n + 1 - k]]]]], {k, n}]] < 10^-10]''')
T("Lifting the feet changes the connection, not the shape: the spider has one connection for each set of feet on the ground. connOnly[set] is the connection with only that set down, whatever the phase; half[c, τ₀] is the motion bought over half a stride from τ₀ with the connection c.")
I('''setA = {"L1", "R2", "L3", "R4"}; setB = {"R1", "L2", "R3", "L4"};
connOnly[set_][tau_] := connectionAt[tau, Append[p0, {"lift" -> False, "lost" -> Complement[legNames, set]}]];
half[c_, from_] := Module[{g = identityElem[gSE[2]]}, Do[g = g \\[SmallCircle] Exp[h c[from + (k - 1/2) h]], {k, n/2}]; g];
outA = half[connOnly[setA], 0.]; backB = half[connOnly[setB], Pi];
outB = half[connOnly[setB], 0.]; backA = half[connOnly[setA], Pi];
{perStride[outA], perStride[backB], perStride[outA \\[SmallCircle] backB], perStride[outB \\[SmallCircle] backA]}''')
T("Expected:")
Item("the stroke out with set A down: 0.306 forward, 0.098 to the right, and a turn of +0.28°. On the ground the A feet sweep from +A to −A, backwards relative to the body, and push it forward;")
Item("the stroke back with set B down: 0.306 forward, 0.098 to the left, −0.28°. It runs along the same segment the other way, but with the other feet down, so it does not undo the stroke out: the B feet too sweep backwards while they are down. The two halves add, and their sideways parts nearly cancel, which is why the path of the prosoma zigzags (section 7);")
Item("their product is the stride, 0.6125 forward;")
Item("the other assignment, set B down on the stroke out and set A on the stroke back, walks backward by exactly the same amount: in each half the feet on the ground now sweep forwards.")
I('''check["the stroke out with A down, then the stroke back with B down, is the stride", Max[Abs[coords[outA \\[SmallCircle] backB] - coords[straight]]] < 10^-9]
check["the other assignment of feet to strokes walks backward by the same amount", Max[Abs[coords[outB \\[SmallCircle] backA] + coords[straight] {1, 1, 0}]] < 10^-9]''')
T("The stride's small sideways drift, 0.0015, comes from the order of the two halves. The stroke out ends with the body turned by θ = 0.0049 rad, so the stroke back's 0.306 forward is made along a heading tilted by θ: 0.306 × 0.0049 = 0.0015 to the left. It is a second-order effect, the kind a bracket measures.")
I('''check["the sideways drift of a stride is the turn of the stroke out times the advance of the stroke back", Abs[coords[straight][[2]] - coords[outA][[3]] coords[backB][[1]]] < 10^-4]''')
T("Hari Prasad, Hatton and Jayaram make the contact state part of the shape. Picture two sheets, one where set A is down and one where set B is down, each holding a copy of the segment. The stride goes out along the segment on sheet A, jumps to sheet B, comes back along the segment on sheet B, and jumps back. That loop encloses the strip between the two copies of the segment, which they call a stratified panel. To first order the stride buys the difference of the two connections integrated along the segment, ∫ (𝒜_B − 𝒜_A) dr. With u as the coordinate on the segment, it is the area between two curves: dx/du on the stroke out (A down) and on the stroke back (B down).")
I('''comps[x_] := Last[List @@ x];   (* the three components of an element of se(2) *)
taus = Table[(k - 1/2) h, {k, n/2}];
panel = h Total[Table[comps[connOnly[setA][t]] + comps[connOnly[setB][2 Pi - t]], {t, taus}]];
curves = Table[{Cos[t], -comps[connOnly[setA][t]][[1]]/Sin[t], comps[connOnly[setB][2 Pi - t]][[1]]/Sin[t]}, {t, taus}];
twoSheets = Graphics3D[{{Opacity[0.15], RGBColor[0.17, 0.43, 0.69], Polygon[{{-1.3, -0.5, 0}, {1.3, -0.5, 0}, {1.3, 0.5, 0}, {-1.3, 0.5, 0}}]},
    {Opacity[0.15], RGBColor[0.78, 0.22, 0.12], Polygon[{{-1.3, -0.5, 1}, {1.3, -0.5, 1}, {1.3, 0.5, 1}, {-1.3, 0.5, 1}}]},
    {Opacity[0.35], RGBColor[0.08, 0.5, 0.24], Polygon[{{-1, 0, 0}, {1, 0, 0}, {1, 0, 1}, {-1, 0, 1}}]},
    {Thick, RGBColor[0.17, 0.43, 0.69], Arrow[{{1, 0, 0}, {-1, 0, 0}}]}, {Thick, RGBColor[0.78, 0.22, 0.12], Arrow[{{-1, 0, 1}, {1, 0, 1}}]},
    {Dashed, GrayLevel[0.3], Line[{{-1, 0, 0}, {-1, 0, 1}}], Line[{{1, 0, 1}, {1, 0, 0}}]},
    Text["A down", {0.9, 0.42, 0}], Text["B down", {0.9, 0.42, 1}], Text["u", {1.3, 0, 0}]},
   Boxed -> False, ViewPoint -> {1.2, -2.6, 1.0}, ImageSize -> 220, Lighting -> "Neutral"];
panelPlot = ListLinePlot[{curves[[All, {1, 2}]], curves[[All, {1, 3}]]},
   Prolog -> {Opacity[0.3], RGBColor[0.08, 0.5, 0.24], Polygon[Join[curves[[All, {1, 2}]], Reverse[curves[[All, {1, 3}]]]]]},
   PlotRange -> {All, {-0.35, 0.35}}, AxesLabel -> {"u", "dx/du"}, PlotStyle -> {RGBColor[0.17, 0.43, 0.69], RGBColor[0.78, 0.22, 0.12]}, ImageSize -> 240, AspectRatio -> 0.6];
Print[Row[{twoSheets, panelPlot}, "   "]];
panel''')
T("Left, the two sheets: the stroke out along the segment with A down (blue), the jump, the stroke back with B down (red), and the panel between them (green). Right, the forward motion per unit of u on each stroke: about −0.15 on the stroke out (u falls, and the body goes forward) and +0.15 on the stroke back (u rises, and the body goes forward again). The green area between the curves is the panel, 0.61249 body lengths, against the stride's 0.61248; it gives no sideways motion and no turn, because those come only at second order. With every foot down the two curves are one curve, and the area between them is zero.")
I('''check["the panel, the first-order sum of the two connections along the segment, gives the stride's advance to 10^-4", Abs[panel[[1]] - coords[straight][[1]]] < 10^-4 && Abs[panel[[2]]] < 10^-9 && Abs[panel[[3]]] < 10^-9]''')

SS("The stride in M, and its lift in the bundle (Kelly and Murray, Figure 2)")
T("Draw the shape space M through two of the leg angles, those of the front legs L1 and R1; over each shape stands its fibre of positions, and the lift climbs it by the position reached. In the tetrapod gait the two front legs are half a cycle apart, so the curve in M is a segment, traced out and back; the lift climbs on both strokes, because each stroke is made by the other tetrapod. In the wave gait the two front legs are still half a cycle apart, but each step is lopsided, three quarters on the ground and one quarter in the air, so the curve in M opens into a figure eight.")
I('''liftPath[p_, strides_, n_ : 360] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n, out = {{0., 0., 0.}}},
   Do[g = g \\[SmallCircle] Exp[h connectionAt[(k - 1/2) h, p]]; AppendTo[out, coords[g]], {k, strides n}]; out];
bundlePicture[p_, fibre_ : 1, strides_ : 2, n_ : 360] := Module[{P = liftPath[p, strides, n], w, base, lift, hs},
   w[k_] := {swingAngle[2. Pi k/n, 1, p], swingAngle[2. Pi k/n, 5, p]};
   hs = 1.2/Max[Abs[P[[All, fibre]]]];
   base = Table[Append[w[k], 0], {k, 0, n}];
   lift = Table[Append[w[k], 0.2 + hs P[[k + 1, fibre]]], {k, 0, strides n}];
   Graphics3D[{{Opacity[0.25], GrayLevel[0.7], Polygon[{{-0.5, -0.5, 0}, {0.5, -0.5, 0}, {0.5, 0.5, 0}, {-0.5, 0.5, 0}}]},
     {RGBColor[0.17, 0.43, 0.69], Thick, Line[base]}, {RGBColor[0.78, 0.22, 0.12], Thick, Line[lift[[1 ;; n + 1]]]},
     {RGBColor[0.78, 0.22, 0.12], Opacity[0.35], Line[lift[[n + 1 ;;]]]}, {GrayLevel[0.2], Line[{Append[w[0], 0], Append[w[0], 1.6]}]},
     {RGBColor[0.08, 0.5, 0.24], PointSize[0.025], Point[{lift[[1]], lift[[n + 1]]}]}},
    Boxed -> False, ViewPoint -> {2.4, -1.8, 1.1}, ImageSize -> 240, BoxRatios -> {1, 1, 1.4}, Lighting -> "Neutral"]];
pWave = <|"gait" -> "wave", "A" -> 0.2, "k" -> 0., "duty" -> 0.75, "lost" -> {}|>;
Row[{bundlePicture[p0], bundlePicture[pWave]}, "   "]''')
T("Left, the tetrapod gait: the base curve is a segment and the lift rises by 0.61 at every stride, on the stroke out and on the stroke back. Right, the wave gait: the base curve is a figure eight and the lift rises by 0.41 a stride. The height is x, the distance walked. The page draws the same picture live.")
I('''check["the lift's gap after one stride is the holonomy", Module[{P = liftPath[p0, 1, 720]}, Max[Abs[Last[P] - coords[straight]]] < 10^-9]]
check["in the tetrapod gait the front legs trace a segment in M: one angle is minus the other", Max[Table[Abs[swingAngle[t, 1, p0] + swingAngle[t, 5, p0]], {t, 0., 2 Pi, 0.1}]] < 10^-12]''')

S("5. Steering")
I('''backward = stride[Append[p0, "A" -> -0.2]];
turns = Table[k -> perStride[stride[Append[p0, "k" -> k]]], {k, {-0.3, -0.1, 0.1, 0.3}}];
sharpTurns = Table[k -> perStride[stride[Append[p0, "k" -> k]]], {k, {1., 2.}}];
wave = stride[pWave];
{perStride[backward], turns, sharpTurns, perStride[wave]}''')
T("Expected, with the model's numbers:")
Item("backward (A → −A, so that each foot lands at the back of its sweep and pushes forward): −0.61 body lengths per stride, the same gait run in mirror.")
Item("differential (the right legs sweep 1 − k times as far as the left ones): a steady turn away from the side that sweeps more, about 6° per stride for k = 0.3, and exactly mirrored for −k.")
Item("sharp turns: with k = 1 the right legs do not sweep at all and the spider pivots, 20° per stride, its centre moving 0.31; with k = 2 they sweep the other way as far as the left legs sweep forward, and it turns 40° per stride in place, its centre moving only 0.003.")
Item("the wave gait, with duty factor 0.75: 0.41 body lengths per stride, straight. Six feet are on the ground at a time, so each stroke is shared among more feet and pushes less far.")
I('''check["backward: the same displacement with the sign reversed", Abs[coords[backward][[1]] + coords[straight][[1]]] < 10^-9]
check["differential: the turn changes sign with k, by the same amount", Abs[(-0.3 /. turns)["turn (deg)"] + (0.3 /. turns)["turn (deg)"]] < 10^-6 && (0.3 /. turns)["turn (deg)"] < (0.1 /. turns)["turn (deg)"] < 0]
check["k = 2 turns the spider in place: more than 30 degrees a stride, its centre moving less than 0.01", Abs[(2. /. sharpTurns)["turn (deg)"]] > 30 && Norm[{(2. /. sharpTurns)["forward"], (2. /. sharpTurns)["sideways"]}] < 0.01]
check["the wave gait walks straight, and slower than the tetrapod", 0.3 < coords[wave][[1]] < coords[straight][[1]] && Abs[coords[wave][[3]]] < 10^-6]''')

S("6. Losing two legs")
T("Spiders shed legs to escape (autotomy). Wilshin, Shamble, Hovey, Harris, Spence and Hsieh (J. Exp. Biol. 221, 2018) removed the left front leg and the right hind leg of wolf spiders, L1 and R4, both from the same tetrapod, and found no detectable change in running speed; the spiders changed the timing of their steps, spending more of each stride with four feet down than with two (they call it limping). The model can at least ask what the unchanged gait would do.")
I('''lost = stride[Append[p0, "lost" -> {"L1", "R4"}]];
perStride[lost]''')
T("Expected: 0.62 body lengths forward per stride, as fast as before (2% faster), but drifting 0.17 sideways, to the left, with a turn of about a third of a degree. With only R2 and L3 on the ground for half the stride, the body is pushed off its axis by about 16°. The model has no way to keep its balance and no reason to limp; the living spiders, which do both, keep their speed too.")
I('''check["without L1 and R4, the speed changes by less than 5%", Abs[Norm[coords[lost][[1 ;; 2]]]/coords[straight][[1]] - 1] < 0.1 && Abs[coords[lost][[1]]/coords[straight][[1]] - 1] < 0.05]
check["but the spider drifts sideways, more than 10 degrees off its axis", ArcTan[coords[lost][[1]], coords[lost][[2]]]/Degree > 10]''')

S("7. The footprints")
I('''prints[p_, strides_, n_ : 240] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n, marks = {}, path = {}, x, R},
   Do[With[{tau = Mod[(k - 1/2) h, 2 Pi]}, x = coords[g]; R = RotationMatrix[x[[3]]];
      AppendTo[path, x[[1 ;; 2]]];
      If[Mod[k, 8] == 0, Do[If[stanceQ[tau, i, p], AppendTo[marks, x[[1 ;; 2]] + R . foot[tau, i, p]]], {i, 8}]];
      g = g \\[SmallCircle] Exp[h connectionAt[tau, p]]], {k, strides n}];
   Graphics[{{RGBColor[0.35, 0.2, 0.1], PointSize[0.008], Point[marks]}, {RGBColor[0.8, 0.2, 0.1], Thick, Line[path]}}, ImageSize -> 220, PlotRange -> All]];
Row[{prints[p0, 3], prints[Append[p0, "k" -> 0.3], 8], prints[Append[p0, "lost" -> {"L1", "R4"}], 3]}, "   "]''')
T("Where the feet were on the ground (brown) and the path of the centre of the prosoma (red): three strides straight ahead, eight of a differential turn, three without L1 and R4. Each foot leaves a short stroke, because the feet slip a little: four feet on four arcs cannot all stand still.")

S("8. What is from the papers and what is ours")
Item("From the papers: the alternating tetrapod (Wilson 1967) and the wave gait; walking as principally kinematic, like slithering (Zhao et al. 2022); motion from contact switching, one connection per set of feet on the ground (Hari Prasad et al. 2023); the leg-loss experiment and its result (Wilshin et al. 2018).")
Item("Ours: the spider's layout (hips, rest directions, reach), the sweep amplitude (0.2 rad, 11.5°, the largest at which neighbouring legs cannot meet) and the step profile (half cosines); the force law (viscous-like friction on the feet on the ground, no inertia), whose solution is the least slip; the steering by a left–right ratio of sweeps. Published models of legged robots measure the connection or use resistive-force laws for the substrate; the effects found here (a straight walk from contact switching alone, the mirror backward walk, differential turns, a drift after losing two legs) do not need them, but their sizes would change.")
Item("The phase is the holonomy of the loop, path-ordered, in the Lab's language: lie[gSE[2]], Exp, ∘ and coords are the language's (src/language/gp_language.txt). The sidewinder (Sidewinding.nb) uses the same force law and the same code for the stride.")
S("9. Sources")
Item("D. M. Wilson, Stepping patterns in tarantula spiders, J. Exp. Biol. 47 (1967) 133–151.")
Item("B. Zhao, B. Bittner, G. Clifton, N. Gravish and S. Revzen, Walking is like slithering: a unifying, data-driven view of locomotion, PNAS 119 (2022) e2113222119.")
Item("H. K. Hari Prasad, R. L. Hatton and K. Jayaram, Geometric mechanics of contact-switching systems, IEEE Robotics and Automation Letters (2023), arXiv:2306.10276.")
Item("S. Wilshin, P. S. Shamble, K. J. Hovey, R. Harris, A. J. Spence and S. T. Hsieh, Limping following limb loss increases locomotor stability, J. Exp. Biol. 221 (2018) jeb174268.")
Item("B. Chong et al., A general locomotion control framework for multi-legged locomotors, Bioinspiration & Biomimetics (2022), arXiv:2112.00662.")
Item("S. D. Kelly and R. M. Murray, Geometric phases and robotic locomotion, CDS 94-014, 1994: the connection and the reconstruction equation.")
