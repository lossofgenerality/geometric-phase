G = []
def T(s): G.append(["Text", s])
def S(s): G.append(["Section", s])
def I(s): G.append(["Input", s])
def Item(s): G.append(["Item", s])

T("A light first look at the geometric phase, mostly pictures and animations. Evaluate the whole notebook (Evaluation › Evaluate Notebook); each animation has a play button. The code is short and you need not read it: the Lab (Geometric-Phase-Lab.nb) explains it all, step by step.")
I('''(* the Lab's language, and a few small helpers for the pictures *)
Get["https://raw.githubusercontent.com/lossofgenerality/geometric-phase/main/src/language/gp_language.txt"];
check[label_String, test_] := Row[{Style[label, Bold], ":  ", TrueQ[test]}];
brick = RGBColor[0.78, 0.22, 0.12]; blue = RGBColor[0.17, 0.43, 0.69]; green = RGBColor[0.08, 0.5, 0.24]; ink = GrayLevel[0.15];
(* walk: carry a body round a loop of shapes; xi gives its velocity in its own frame, and the small motions are multiplied in order *)
walk[xi_, loop_, n_ : 240] := FoldList[#1 \\[SmallCircle] Exp[lie[gSE[2]] @@ xi[loop[#2 + 1/(2 n)], loop[#2 + 1/n] - loop[#2]]] &, identityElem[gSE[2]], Range[0, 1 - 1/n, 1/n]];
place[{x_, y_, th_}, pts_] := ({x, y} + RotationMatrix[th] . #) & /@ pts;''')

S("1. A turn for nothing")
T("Hold your arm straight down, raise it in front of you to horizontal, swing it out to the side, and lower it again. Your arm has gone round a closed loop and is back by your side, yet your palm now faces another way: it turned by a quarter, though you never twisted it. That missing turn is a geometric phase. It depends only on the loop, not on how fast you went round it.")
T("The same thing happens to a satellite turning without fuel, a falling cat landing on its feet, a car parallel parking, a snake on sand and a spider on the floor: each changes its shape round a loop, and comes back moved. The rest of this notebook shows it, one picture at a time.")

S("2. An arrow carried round a sphere")
T("Carry an arrow round a circle of latitude on a globe, keeping it as straight as you can: never turning it about the vertical at your feet. When you come back, the arrow has turned, by 2π(1 − cos θ₀) for a circle at colatitude θ₀: the solid angle the circle encloses. Move the slider to change the circle; play to walk round it.")
I('''sphereArrow[th0_, phi_] := Module[{c, eth, eph, al = -phi Cos[th0]},
   c = {Sin[th0] Cos[phi], Sin[th0] Sin[phi], Cos[th0]};
   eth = {Cos[th0] Cos[phi], Cos[th0] Sin[phi], -Sin[th0]}; eph = {-Sin[phi], Cos[phi], 0};
   Graphics3D[{{Opacity[0.35], RGBColor[0.75, 0.85, 0.95], Sphere[]},
     {brick, Thick, Line[Table[{Sin[th0] Cos[t], Sin[th0] Sin[t], Cos[th0]}, {t, 0, 2 Pi, Pi/60}]]},
     {ink, Sphere[c, 0.04]},
     {GrayLevel[0.55], Arrowheads[0.04], Arrow[Tube[{c, c + 0.45 eth}, 0.02]]},
     {brick, Arrowheads[0.05], Arrow[Tube[{c, c + 0.55 (Cos[al] eth + Sin[al] eph)}, 0.028]]}},
    Boxed -> False, ViewPoint -> {1.6, -2.2, 1.6}, ImageSize -> 340, Lighting -> "Neutral", PlotRange -> 1.2]];
Animate[sphereArrow[th0, phi], {{phi, 0, "walk round"}, 0, 2 Pi, AnimationRate -> 0.6}, {{th0, Pi/3, "colatitude θ₀"}, 0.2, Pi/2 - 0.05},
 AnimationRunning -> False, SaveDefinitions -> True]''')
T("The red arrow is carried; the grey one points due south, the way a map would point. At the end of the walk they no longer agree. On the equator (θ₀ = 90°) the arrow comes back unturned; near the pole it turns almost a full circle.")
I('''check["after one loop the carried arrow has turned by the solid angle, 2π(1 − cos θ₀)", Mod[-2 Pi Cos[Pi/3], 2 Pi] == Mod[2 Pi (1 - Cos[Pi/3]), 2 Pi]]''')

S("3. Foucault's pendulum")
T("The Earth carries a pendulum round its circle of latitude once a day, and its swing plane turns, as the arrow did: by 360° × sin(latitude) a day. In Paris, where Foucault showed it in 1851, about 11.3° an hour; in Dublin 12.1°; at the pole a full turn a day; at the equator not at all.")
I('''Plot[15.04 Sin[l Degree], {l, 0, 90}, Frame -> True, FrameLabel -> {"latitude (degrees)", "turn per hour (degrees)"}, ImageSize -> 400, BaseStyle -> {FontSize -> 13}, PlotStyle -> Directive[blue, Thick],
 Epilog -> {brick, PointSize[0.02], Point[{{48.85, 15.04 Sin[48.85 Degree]}, {53.35, 15.04 Sin[53.35 Degree]}}],
   Text["Paris", {48.85, 15.04 Sin[48.85 Degree]}, {1.3, 1.2}], Text["Dublin", {53.35, 15.04 Sin[53.35 Degree]}, {-1.3, -1.2}]}]''')

S("4. A robot that steps sideways")
T("Kelly and Murray's first robot drives forward with one wheel angle and turns with the other. Wiggle the two together round a small circle, and the robot comes back facing the way it started, but moved sideways: a step it could never make directly. The red trail is its path; the faint outline is where it began.")
I('''twoXi[{p1_, p2_}, {d1_, d2_}] := {d1, 0, d2};
twoLoop[s_] := 0.5 {Cos[2 Pi s] - 1, Sin[2 Pi s]};
twoPath = walk[twoXi, twoLoop, 240]; twoXY = coords /@ twoPath;
robot = {{-0.18, -0.12}, {0.18, -0.12}, {0.26, 0}, {0.18, 0.12}, {-0.18, 0.12}};
twoFrames = Table[Graphics[{{GrayLevel[0.85], Polygon[place[{0, 0, 0}, robot]]}, {brick, Thick, Line[twoXY[[1 ;; k, 1 ;; 2]]]},
     {ink, Polygon[place[twoXY[[k]], robot]]}}, PlotRange -> {{-1.3, 0.45}, {-1.05, 0.35}}, ImageSize -> 320, Frame -> True, FrameTicks -> None],
   {k, 1, 241, 6}];
ListAnimate[twoFrames, AnimationRunning -> False]''')
I('''check["after one loop of the wheels the robot faces the same way, 0.76 to the side", Norm[coords[Last[twoPath]] - {0, -0.7611, 0}] < 10^-3]''')

S("5. Parallel parking")
T("A car cannot drive sideways, yet it parks: steer, drive, straighten, back up. The steering angle and the distance driven go round a closed loop, and the car ends up a step to the side of where it began. The shape of the loop decides the size of the step.")
I('''carXi[{phi_, psi_}, {dphi_, dpsi_}] := {dpsi, 0, Tan[phi] dpsi};
carLoop[s_] := {0.4 Sin[4 Pi s], 1 - Cos[2 Pi s]};
carPath = walk[carXi, carLoop, 240]; carXY = coords /@ carPath;
car = {{-0.35, -0.16}, {0.35, -0.16}, {0.35, 0.16}, {-0.35, 0.16}};
carFrames = Table[With[{g = carXY[[k]], st = carLoop[(k - 1)/240][[1]]},
    Graphics[{{GrayLevel[0.85], Polygon[place[{0, 0, 0}, car]]}, {brick, Thick, Line[carXY[[1 ;; k, 1 ;; 2]]]}, {ink, Polygon[place[g, car]]},
      {brick, Thickness[0.012], Line[place[g, {{0.35, 0}, {0.35, 0} + 0.18 {Cos[st], Sin[st]}}]]}},
     PlotRange -> {{-0.6, 2.8}, {-0.55, 1.15}}, ImageSize -> 360, Frame -> True, FrameTicks -> None]], {k, 1, 241, 6}];
ListAnimate[carFrames, AnimationRunning -> False]''')
T("The short red stroke at the front shows the steering. The car drives forward and back the same distance, yet steps 0.65 to the side.")
I('''check["the parking loop puts the car 0.65 to the side, facing the same way", Norm[coords[Last[carPath]] - {0, 0.6494, 0}] < 10^-3]''')

S("6. Turning without pushing: the falling cat")
T("Floating in space with nothing to push against, a robot with two arms can still turn round: swing the arms round a loop and its body turns, though its angular momentum stays zero throughout. A falling cat does the same with its front and back halves, and lands on its feet.")
I('''a1[p1_, p2_] := (1 + Cos[p1]/2)/(7/2 + Cos[p1] + Cos[p2]); a2[p1_, p2_] := (1 + Cos[p2]/2)/(7/2 + Cos[p1] + Cos[p2]);
armLoop[s_] := 1.2 Piecewise[{{{0, -4 s}, s < 1/4}, {{4 s - 1, -1}, s < 1/2}, {{1, 4 s - 3}, s < 3/4}}, {4 - 4 s, 0}];
catTheta = FoldList[#1 - (a1 @@ armLoop[#2 + 1/960]) (armLoop[#2 + 1/480][[1]] - armLoop[#2][[1]]) - (a2 @@ armLoop[#2 + 1/960]) (armLoop[#2 + 1/480][[2]] - armLoop[#2][[2]]) &, 0., Range[0, 1 - 1/480, 1/480]];
spaceRobot[k_] := With[{th = catTheta[[k]], q = armLoop[(k - 1)/480]},
   Graphics[{{GrayLevel[0.85], Rotate[Rectangle[{-0.5, -0.3}, {0.5, 0.3}], 0, {0, 0}]},
     Rotate[{ink, Rectangle[{-0.5, -0.3}, {0.5, 0.3}], brick, Thick, Line[{{0.5, 0}, {0.5, 0} + {Cos[q[[1]]], Sin[q[[1]]]}}], Disk[{0.5, 0} + {Cos[q[[1]]], Sin[q[[1]]]}, 0.1],
       Line[{{-0.5, 0}, {-0.5, 0} - {Cos[q[[2]]], Sin[q[[2]]]}}], Disk[{-0.5, 0} - {Cos[q[[2]]], Sin[q[[2]]]}, 0.1]}, th, {0, 0}]},
    PlotRange -> 1.8, ImageSize -> 260]];
armFrames = Table[spaceRobot[k], {k, 1, 481, 12}];
ListAnimate[armFrames, AnimationRunning -> False]''')
T("The grey box is where the body started. After one loop of the arms the body has turned by about 5° (−0.087 radian), and repeating the loop turns it further, every time by the same amount.")
I('''check["one loop of the arms turns the body by -0.0867 radian", Abs[Last[catTheta] + 0.0867] < 10^-3]''')

S("7. A snake on sand")
T("The sidewinder rattlesnake crosses loose sand by lifting parts of its body and setting them down further along, with two waves a quarter-cycle apart. Each cycle of the waves is one loop of shapes, and the snake moves sideways by half a body length. Below: where its body touched the sand, going straight, and turning by changing the vertical wave's spacing.")
I('''(* the snake's model, with its connection renamed so it never meets the spider's *)
ToExpression[StringReplace[Import["https://raw.githubusercontent.com/lossofgenerality/geometric-phase/main/sidewinding/sidewind_core.wl", "Text"], {"connectionAt" -> "snakeConnection", "cycle[" -> "snakeCycle["}]];
sw = <|"Ah" -> 0.7, "Av" -> 0.25, "xi" -> 1., "ratio" -> 1., "phi" -> -Pi/2, "grad" -> 0.|>;
swTracks[p_, cycles_, n_ : 120] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n, marks = {}, path = {}, x},
   Do[With[{tau = Mod[(k - 1/2) h, 2 Pi]}, x = coords[g]; AppendTo[path, x[[1 ;; 2]]];
      If[Mod[k, 6] == 0, With[{b = bodyShape[tau, p]}, marks = Join[marks, ({x[[1]], x[[2]]} + RotationMatrix[x[[3]]] . #) & /@ Pick[b[[1]], Thread[b[[3]] < 0]]]]];
      g = g \\[SmallCircle] Exp[h snakeConnection[tau, p]]], {k, cycles n}];
   Graphics[{{RGBColor[0.55, 0.4, 0.25], PointSize[0.01], Point[marks]}, {brick, Thick, Line[path]}}, ImageSize -> 260, PlotRange -> All]];
Row[{swTracks[sw, 3], swTracks[Append[sw, "ratio" -> 0.6], 3]}, "    "]''')
T("Left, straight sidewinding: parallel tracks, each a place the body touched down. Right, frequency turning: the same body, the vertical wave a little longer, and the snake wheels round. The Sidewinding page shows the snake itself moving, in three dimensions.")

S("8. A spider on the floor")
T("A spider walks on two sets of four legs. While one set pushes on the ground (dark), the other swings forward in the air (light), and every half stride they swap. Play the animation: the red line on the floor is the path of its body.")
I('''Get["https://raw.githubusercontent.com/lossofgenerality/geometric-phase/main/spider/spider_core.wl"];
p0 = <|"gait" -> "tetrapod", "A" -> 0.2, "k" -> 0., "duty" -> 0.5, "lost" -> {}|>;
spiderAt[g_, tau_, p_, trail_ : {}] := Module[{R = RotationMatrix[g[[3]]], w, knee},
   w[q_] := g[[1 ;; 2]] + R . q;
   Graphics3D[{
     Table[If[MemberQ[p["lost"], legNames[[i]]], Nothing, With[{h = hips[[i]], f = foot[tau, i, p]},
        {If[stanceQ[tau, i, p], RGBColor[0.35, 0.2, 0.1], RGBColor[0.85, 0.68, 0.42]],
         Tube[{Append[w[h], 0.08], Append[w[h + 0.45 (f - h)], 0.3], Append[w[f], footHeight[tau, i, p]]}, 0.014]}]], {i, 8}],
     {RGBColor[0.3, 0.18, 0.1], Ellipsoid[Append[w[{0, 0}], 0.08], {0.2, 0.14, 0.07}], Ellipsoid[Append[w[{-0.48, 0}], 0.12], {0.3, 0.2, 0.14}]},
     {RGBColor[0.93, 0.89, 0.8], EdgeForm[None], Polygon[{{-1.4, -1.3, 0}, {2.4, -1.3, 0}, {2.4, 1.3, 0}, {-1.4, 1.3, 0}}]},
     {GrayLevel[0.75], Table[Line[{{x, -1.3, 0.001}, {x, 1.3, 0.001}}], {x, -1, 2, 0.5}], Table[Line[{{-1.4, y, 0.001}, {2.4, y, 0.001}}], {y, -1, 1, 0.5}]},
     If[Length[trail] > 1, {brick, Thick, Line[Append[#, 0.003] & /@ trail]}, {}]},
    Boxed -> False, Lighting -> "Neutral", ViewPoint -> {-1.2, -2.4, 1.6}, ImageSize -> 360, PlotRange -> {{-1.4, 2.4}, {-1.3, 1.3}, {0, 0.6}}]];
spiderFrames[p_, strides_, n_ : 48] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n, out = {}, trail = {}},
   Do[With[{tau = Mod[(k - 1/2) h, 2 Pi]}, AppendTo[trail, coords[g][[1 ;; 2]]]; AppendTo[out, Rasterize[spiderAt[coords[g], tau, p, trail], ImageSize -> 360]]; g = g \\[SmallCircle] Exp[h connectionAt[tau, p]]], {k, strides n}]; out];
spiderFilm = spiderFrames[p0, 2, 36];
ListAnimate[spiderFilm, AnimationRunning -> False]''')
T("The surprise is in the legs' angles. In this gait every leg simply swings back and forth, so the stride goes out along one line of shapes and comes back along the same line. If all eight feet stayed on the ground, the second half would undo the first exactly, and the spider would go nowhere. It walks because the two halves are made with different feet on the ground. That is the geometric phase of walking.")
I('''check["with every foot kept on the ground, a stride buys nothing", Max[Abs[coords[stride[Append[p0, "lift" -> False]]]]] < 10^-9]
check["with the feet lifting, a stride carries the spider 0.61 body lengths", Abs[coords[stride[p0]][[1]] - 0.6125] < 10^-3]''')

S("9. Where to go next")
Item("The Lab (Geometric-Phase-Lab.nb, and the web Lab): eighteen sections from vectors and frames to the spider, each with a demonstration and the code explained.")
Item("Geometric phases in motion: the paper's robots in three dimensions, with the bundle picture of each.")
Item("Sidewinding and Spider walking: the two animals, live, with their notebooks.")
Item("The library, with everything in one place: https://lossofgenerality.github.io/geometric-phase/library.html")

import json, sys
UPDATED = sys.argv[1] if len(sys.argv) > 1 else "2026-12-04"
by = "By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)\nAI System Programming Laboratory\nComputational Classnotes"
H = [["Title", "A first look at the geometric phase"],
 ["Subtitle", "Pictures and animations: an arrow on a globe, Foucault's pendulum, a robot that steps sideways, a car parking, a robot turning in space, a snake on sand and a spider on the floor"],
 ["Text", by], ["Text", "Updated " + UPDATED + ". © Computational Classnotes · CC BY-NC-SA 4.0"]]
json.dump({"H": H, "G": G}, open('intro_cells.json','w'), ensure_ascii=False)
print(len(H) + len(G), "cells")
