(* ---- words: a module A(a1,...,an) is the expression "A"[a1, ..., an]; a word is a list of modules ---- *)
moduleRE = RegularExpression["([A-Za-z~!$+\\-&^\\\\/|\\[\\]])(\\(([^()]*)\\))?"];
parseWord[s_String] := StringCases[StringDelete[s, Whitespace], moduleRE :> 
   Apply[$letter["$1"], If["$3" === "", {}, ToExpression[StringSplit["$3", ","]]]]] /. $letter[l_] :> l;
showModule[m_] := Head[m] <> If[Length[m] == 0, "", "(" <> StringRiffle[ToString[#, InputForm] & /@ List @@ m, ","] <> ")"];
showWord[w_List] := StringJoin[showModule /@ w];

(* ---- context-free (0L) derivation: every module is rewritten at once, by the first production that matches ---- *)
derive[prods_List][w_List] := Flatten[Replace[#, Append[prods, m_ :> {m}]] & /@ w, 1];
derivation[prods_List, axiom_List, n_Integer] := NestList[derive[prods], axiom, n];

(* ---- context-sensitive (2L) derivation: a production sees {left neighbour, module, right neighbour} ---- *)
neighbours[w_List, i_Integer, ignore_List] := Module[{l = i - 1, r = i + 1},
   While[l >= 1 && MemberQ[ignore, Head[w[[l]]]], l--];
   While[r <= Length[w] && MemberQ[ignore, Head[w[[r]]]], r++];
   {If[l >= 1, w[[l]], None], w[[i]], If[r <= Length[w], w[[r]], None]}];
derive2L[prods_List, ignore_List : {}][w_List] := Flatten[Table[
    Replace[neighbours[w, i, ignore], Append[prods, {_, m_, _} :> {m}]], {i, Length[w]}], 1];

(* ---- turtle interpretation in the plane: the first parameter sets the step or the angle; no parameter means the default ---- *)
turtle2D[w_List, delta_ : 90, step_ : 1, start_ : {{0, 0}, 90}] := Module[{p = start[[1]], a = start[[2]], st = {}, lines = {}, q},
   Do[Switch[Head[m],
      "F", q = p + If[Length[m] > 0, First[m], step] {Cos[a Degree], Sin[a Degree]}; AppendTo[lines, {p, q}]; p = q,
      "f", p = p + If[Length[m] > 0, First[m], step] {Cos[a Degree], Sin[a Degree]},
      "+", a += If[Length[m] > 0, First[m], delta],
      "-", a -= If[Length[m] > 0, First[m], delta],
      "[", AppendTo[st, {p, a}],
      "]", {p, a} = Last[st]; st = Most[st],
      _, Null], {m, w}];
   Graphics[{CapForm["Round"], Line[lines]}]];

(* ---- the filament of Anabaena: cells F(s,t,c) as boxes of length s, shaded by concentration c; heterocysts H(s) as red disks; f(a) a gap ---- *)
anabaenaPicture[w_List, cmax_ : 2] := Module[{x = 0, g = {}},
   Do[Switch[Head[m],
      "F", If[m[[1]] > 0, AppendTo[g, {EdgeForm[GrayLevel[0.3]], Blend[{White, RGBColor[0.1, 0.45, 0.25]}, Clip[m[[3]]/cmax, {0, 1}]], Rectangle[{x, -0.6}, {x + m[[1]], 0.6}]}]]; x += m[[1]],
      "f", x += If[Length[m] > 0, First[m], 1],
      "H", AppendTo[g, {RGBColor[0.85, 0.15, 0.1], Disk[{x, 0}, 0.35 m[[1]]]}],
      _, Null], {m, w}];
   Graphics[g, PlotRange -> All]];

(* ---- turtle interpretation in space (ABOP 1.5 and 2.2): heading H, left L, up U, with y up as in the book; ! sets the width, $ levels L, tropism bends H toward T ---- *)
rotU[a_] := {{Cos[a], Sin[a], 0}, {-Sin[a], Cos[a], 0}, {0, 0, 1}};
rotL[a_] := {{Cos[a], 0, -Sin[a]}, {0, 1, 0}, {Sin[a], 0, Cos[a]}};
rotH[a_] := {{1, 0, 0}, {0, Cos[a], -Sin[a]}, {0, Sin[a], Cos[a]}};
turtle3D[w_List, delta_ : 45, opts : OptionsPattern[{"Tropism" -> None, "Elasticity" -> 0}]] :=
  Module[{p = {0., 0., 0.}, M = Transpose[{{0., 1., 0.}, {-1., 0., 0.}, {0., 0., 1.}}], wd = 1., st = {}, segs = {},
     T = OptionValue["Tropism"], e = OptionValue["Elasticity"], arg, q, ax, a},
   arg[m_, d_] := If[Length[m] > 0, First[m], d];
   Do[Switch[Head[m],
      "F", q = p + arg[m, 1] M[[All, 1]]; AppendTo[segs, {wd, {p, q}}]; p = q;
        If[T =!= None, ax = Cross[M[[All, 1]], T]; a = e Norm[ax]; If[a > 0, M = RotationMatrix[a, ax] . M]],
      "f", p = p + arg[m, 1] M[[All, 1]],
      "+", M = M . rotU[arg[m, delta] Degree], "-", M = M . rotU[-arg[m, delta] Degree],
      "&", M = M . rotL[arg[m, delta] Degree], "^", M = M . rotL[-arg[m, delta] Degree],
      "\\", M = M . rotH[arg[m, delta] Degree], "/", M = M . rotH[-arg[m, delta] Degree],
      "|", M = M . rotU[Pi],
      "!", wd = arg[m, wd],
      "$", With[{h = M[[All, 1]], l = Normalize[Cross[{0., 1., 0.}, M[[All, 1]]]]}, M = Transpose[{h, l, Cross[h, l]}]],
      "[", AppendTo[st, {p, M, wd}], "]", {p, M, wd} = Last[st]; st = Most[st],
      _, Null], {m, w}];
   With[{wmax = Max[segs[[All, 1]]]},
    Graphics3D[{CapForm["Round"], RGBColor[0.35, 0.25, 0.15],
      KeyValueMap[{AbsoluteThickness[0.5 + 3.5 #1/wmax], Line[#2]} &, GroupBy[segs, First -> Last]]},
     Boxed -> False, Lighting -> "Neutral", ViewPoint -> {1.2, 0.6, 3}, ViewVertical -> {0, 1, 0}]]];
