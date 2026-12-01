"""Write grammars/grammar_cells.json from grammar.py (which reads gram_core.wl). The notebook is built by
   tools/notebooks/build_nb.wl and checked by tools/notebooks/verify.wl."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open("grammar.py").read())
UPDATED = sys.argv[1] if len(sys.argv) > 1 else "2026-12-01 17:10 UTC"
by = "By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)\nAI System Programming Laboratory\nComputational Classnotes"
H = [["Title", "Parametric Grammars and Modules"],
 ["Subtitle", "Parametric L-systems of The Algorithmic Beauty of Plants, §1.10, in Wolfram Language: modules, productions, derivations, context, and the turtle"],
 ["Text", by], ["Text", "Updated " + UPDATED + ". © Computational Classnotes · CC BY-NC-SA 4.0"],
 ["Section", "How to read this notebook"],
 ["Text", "Evaluate the cells from the top. Each piece of code is followed by an explanation of every call, the result to expect, and checks that end True. The examples are the book's, with its numbers, so that every result can be compared with the page it comes from. This is the first notebook of a longer project: the whole of The Algorithmic Beauty of Plants in Wolfram Language."]]
json.dump({"H": H, "G": G}, open("grammar_cells.json", "w"), ensure_ascii=False)
print(len(G) + len(H), "cells")
