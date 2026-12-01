(* verify.wl: evaluates every Input cell of a cells file in order, in this kernel;
   check[...] is replaced by a recorder. Returns a short summary. *)
verifyCells[file_String] := Module[{d = Import[file, "RawJSON"], cs, res, msgs = {}, chks},
  cs = Cases[Join @@ Values[d], {"Input", s_} :> s];
  res = Reap[Do[
     ClearAll[check]; SetAttributes[check, HoldRest];
     check[label_String, test_] := (Sow[{label, TrueQ[test]}, "chk"]; Null);
     Check[$lastOut[i] = ToExpression[cs[[i]], InputForm], AppendTo[msgs, {i, StringTake[cs[[i]], UpTo[60]]}]],
     {i, Length[cs]}], "chk"];
  chks = Flatten[res[[2]], 1];
  <|"cells" -> Length[cs], "checks" -> Length[chks], "passed" -> Count[chks, {_, True}],
    "failed" -> Select[chks, ! #[[2]] &][[All, 1]], "messages" -> msgs|>];
