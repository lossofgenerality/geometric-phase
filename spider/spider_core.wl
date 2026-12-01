(* ---- the spider: eight legs on the prosoma, lengths in body lengths (prosoma and abdomen together 1) ---- *)
legNames = {"L1", "L2", "L3", "L4", "R1", "R2", "R3", "R4"};
hips = Join[Table[{x, 0.1}, {x, {0.12, 0.04, -0.04, -0.12}}], Table[{x, -0.1}, {x, {0.12, 0.04, -0.04, -0.12}}]];
beta = {50, 80, 105, 135} Degree; reach = {1.0, 0.85, 0.8, 1.0};
sides = {1, 1, 1, 1, -1, -1, -1, -1};
gaitPhases["tetrapod"] = Pi {0, 1, 0, 1, 1, 0, 1, 0};                 (* L1 R2 L3 R4 together, then R1 L2 R3 L4 *)
gaitPhases["wave"] = Pi/2 {3, 2, 1, 0, 1, 0, 3, 2};                    (* a wave from the back legs to the front, the sides half a cycle apart *)

(* ---- one leg's swing angle and contact at its own phase s: stance sweeps the foot from +A to -A, the swing brings it back ---- *)
legPhase[tau_, i_, p_] := Mod[tau - gaitPhases[p["gait"]][[i]], 2. Pi];
stanceQ[tau_, i_, p_] := ! MemberQ[p["lost"], legNames[[i]]] && (! Lookup[p, "lift", True] || legPhase[tau, i, p] < 2 Pi p["duty"]);
legAmp[i_, p_] := p["A"] (1 - Max[0, -sides[[i]] p["k"]]);   (* k > 0 shortens the right legs' sweep, k < 0 the left; no leg sweeps more than A *)
swingAngle[tau_, i_, p_] := With[{s = legPhase[tau, i, p], D = p["duty"]},
  legAmp[i, p] If[s < 2 Pi D, Cos[s/(2 D)], -Cos[(s - 2 Pi D)/(2 (1 - D))]]];
footHeight[tau_, i_, p_] := With[{s = legPhase[tau, i, p], D = p["duty"]},
  If[stanceQ[tau, i, p], 0., 0.12 Sin[Pi (s - 2 Pi D)/(2 Pi (1 - D))]]];
foot[tau_, i_, p_] := With[{j = Mod[i - 1, 4] + 1, a = beta[[Mod[i - 1, 4] + 1]] - swingAngle[tau, i, p]},
  hips[[i]] + reach[[j]] {Cos[a], sides[[i]] Sin[a]}];

(* ---- the connection: the body velocity per unit of gait phase that makes the feet on the ground slip least ---- *)
connectionAt[tau_?NumericQ, p_] := Module[{d = 10.^-5, K = ConstantArray[0., {3, 3}], F = {0., 0., 0.}, q, dq, M},
   Do[If[stanceQ[tau, i, p],
      q = foot[tau, i, p]; dq = (foot[tau + d, i, p] - foot[tau - d, i, p])/(2 d);
      M = {{1, 0, -q[[2]]}, {0, 1, q[[1]]}}; K += Transpose[M] . M; F += Transpose[M] . dq], {i, 8}];
   lie[gSE[2]] @@ (-LinearSolve[K, F])];

(* ---- the geometric phase of one stride: the product of the small motions, in the Lab's language ---- *)
stride[p_, n_ : 720] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n},
   Do[g = g \[SmallCircle] Exp[h connectionAt[(k - 1/2) h, p]], {k, n}]; g];
perStride[g_] := With[{c = coords[g]}, <|"forward" -> c[[1]], "sideways" -> c[[2]], "turn (deg)" -> c[[3]]/Degree|>];
