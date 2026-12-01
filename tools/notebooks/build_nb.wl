(* build_nb.wl: a cells file (JSON lists of [style, text]) becomes a notebook.
   Input cells are parsed into boxes by the front end; the logo goes first, top-left. *)
toBoxes[s_String] := UsingFrontEnd[FrontEndExecute[FrontEnd`ReparseBoxStructurePacket[s]]];
mkCell[{"Input", s_}] := Cell[BoxData[toBoxes[s]], "Input"];
mkCell[{"Item", s_}] := Cell[s, "Item"];
mkCell[{st_, s_}] := Cell[s, st];
buildNotebook[json_String, logo_String, out_String] := Module[{d = Import[json, "RawJSON"], cells, nb},
  cells = Join[{Cell[BoxData[ToBoxes[Thumbnail[Import[logo], 140]]], "Text", TextAlignment -> Left]},
    mkCell /@ Join @@ Values[d]];
  nb = Notebook[cells, StyleDefinitions -> "Default.nb", CellContext -> Notebook];
  Export[out, nb, "NB"]];
