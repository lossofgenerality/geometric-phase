(* ---- the robot and its two waves (Astley et al. 2015): 16 joints alternating yaw and pitch, 17 links, body length 1 ---- *)
nJ = 16; ell = 1./(nJ + 1); sJ = Range[nJ]/(nJ + 1.); yawQ = OddQ /@ Range[nJ];
waves[tau_, p_] := Module[{Ah = p["Ah"], Av = p["Av"], xi = p["xi"], xv = p["xi"] p["ratio"], ph = p["phi"], g = p["grad"]},
  {Table[Ah (1 + g (sJ[[i]] - 1/2)) Sin[2 Pi xi sJ[[i]] - tau], {i, nJ}], Table[Av Sin[2 Pi xv sJ[[i]] - tau + ph], {i, nJ}]}];

(* ---- the posture: link headings from the yaw joints, link midpoints in the plane, link heights from the vertical wave ---- *)
backbone[tau_, p_] := Module[{h, v, head = 0., th = {}, pts = {{0., 0.}}},
  {h, v} = waves[tau, p];
  Do[AppendTo[th, head]; If[k <= nJ && yawQ[[k]], head += h[[k]]], {k, nJ + 1}];
  Do[AppendTo[pts, Last[pts] + ell {Cos[th[[k]]], Sin[th[[k]]]}], {k, nJ + 1}];
  {MovingAverage[pts, 2], th, Table[p["Av"] Sin[2 Pi p["xi"] p["ratio"] ((k - 1/2)/(nJ + 1.)) - tau + p["phi"]], {k, nJ + 1}]}];
bodyShape[tau_, p_] := Module[{m, th, z, c, tb},
  {m, th, z} = backbone[tau, p]; c = Mean[m]; tb = Mean[th];
  {(RotationMatrix[-tb] . (# - c)) & /@ m, th - tb, z}];

(* ---- the connection: the body velocity per unit of wave phase that makes the segments in contact slip least ---- *)
connectionAt[tau_?NumericQ, p_, opts : OptionsPattern[{"ct" -> 1., "cn" -> 1., "zc" -> 0.}]] :=
  Module[{q, a, z, dq, d = 10.^-4, K = ConstantArray[0., {3, 3}], F = {0., 0., 0.}, M, t, n, W},
   {q, a, z} = bodyShape[tau, p];
   dq = (bodyShape[tau + d, p][[1]] - bodyShape[tau - d, p][[1]])/(2 d);
   Do[If[z[[k]] < OptionValue["zc"],
      M = {{1, 0, -q[[k, 2]]}, {0, 1, q[[k, 1]]}}; t = {Cos[a[[k]]], Sin[a[[k]]]}; n = {-t[[2]], t[[1]]};
      W = OptionValue["ct"] Outer[Times, t, t] + OptionValue["cn"] Outer[Times, n, n];
      K += Transpose[M] . W . M; F += Transpose[M] . W . dq[[k]]], {k, Length[q]}];
   lie[gSE[2]] @@ (-LinearSolve[K, F])];

(* ---- the geometric phase of one cycle of the waves: the product of the small motions, in the Lab's language ---- *)
cycle[p_, n_ : 720, opts : OptionsPattern[]] := Module[{g = identityElem[gSE[2]], h = 2. Pi/n},
  Do[g = g \[SmallCircle] Exp[h connectionAt[(k - 1/2) h, p, opts]], {k, n}]; g];
perCycle[g_] := With[{c = coords[g]}, <|"sideways" -> c[[2]], "along" -> c[[1]], "turn (deg)" -> c[[3]]/Degree|>];
