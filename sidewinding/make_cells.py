"""Write sidewinding/sidewinding_cells.json from sidewinding.py (which reads sidewind_core.wl)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open("sidewinding.py").read())
UPDATED = sys.argv[1] if len(sys.argv) > 1 else "2026-12-01 20:00 UTC"
by = "By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)\nAI System Programming Laboratory\nComputational Classnotes"
H = [["Title", "Sidewinding"], ["Subtitle", "The geometric phase of the sidewinder rattlesnake's two waves, and its three ways of turning, in the language of the Geometric Phase Lab"],
 ["Text", by], ["Text", "Updated " + UPDATED + ". © Computational Classnotes · CC BY-NC-SA 4.0"],
 ["Section", "How to read this notebook"],
 ["Text", "Evaluate the cells from the top; the first loads the Lab's language from the repository. Each piece of code is followed by an explanation of every call, the result to expect, and checks that end True. The live version is the page Sidewinding, at lossofgenerality.github.io/geometric-phase/sidewinding/, which runs the same model and compares its numbers with this notebook's."]]
json.dump({"H": H, "G": G}, open("sidewinding_cells.json", "w"), ensure_ascii=False)
print(len(G) + len(H), "cells")
