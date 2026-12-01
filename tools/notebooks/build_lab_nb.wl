(* build_lab_nb.wl: lab/notebook.json (the layout) and the files it names become Geometric-Phase-Lab.nb.
   An Input entry is a path relative to lab/; {voice} and {eye} are the comment and reading marks; {UPDATED} the time. *)
buildLabNotebook[repo_String, logo_String, updated_String] := Module[{d = Import[FileNameJoin[{repo, "lab", "notebook.json"}], "RawJSON"], mark, cells},
  mark[s_] := StringReplace[s, {"{voice}" -> FromCharacterCode[128483], "{eye}" -> FromCharacterCode[{128065, 65039, 8205, 128488, 65039}], "{UPDATED}" -> updated}];
  (* the marks by code point: written as \: surrogate escapes they make invalid strings, which Export writes as empty cells *)
  cells = Replace[d, {
     {"Input", path_} :> Cell[BoxData[UsingFrontEnd[FrontEndExecute[FrontEnd`ReparseBoxStructurePacket[
          StringTrim[Import[FileNameJoin[{repo, "lab", path}], "Text"]]]]]], "Input"],
     {st_, s_} :> Cell[mark[s], st]}, {1}];
  Export[FileNameJoin[{repo, "Geometric-Phase-Lab.nb"}],
   Notebook[Prepend[cells, Cell[BoxData[ToBoxes[Thumbnail[Import[logo], 140]]], "Text"]], StyleDefinitions -> "Default.nb", CellContext -> Notebook], "NB"]];
