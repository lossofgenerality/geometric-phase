"""Write src/tutorial/tutorial_cells.json from part1.py and part2.py (Part II reads src/language/gp_language.txt).
   The notebook is then built by tools/notebooks/build_nb.wl and checked by tools/notebooks/verify.wl."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
LANGFILE = os.path.join(here, "..", "language", "gp_language.txt")
src2 = open("part2.py").read().replace("/home/claude/geometric-phase/src/language/gp_language.txt", LANGFILE)
exec(open("part1.py").read()); exec(src2)
UPDATED = sys.argv[1] if len(sys.argv) > 1 else "2026-12-01 17:10 UTC"
by = "By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)\nAI System Programming Laboratory\nComputational Classnotes"
H = [["Title", "The Language of the Geometric Phase Lab, Call by Call"],
 ["Subtitle", "A tutorial for readers and for the Lab's TA: = and :=, patterns, /: and the other tools, first on simpler algebras, then the Lab's language block by block"],
 ["Text", by], ["Text", "Updated " + UPDATED + ". © Computational Classnotes · CC BY-NC-SA 4.0"],
 ["Section", "How to read this notebook"],
 ["Text", "Evaluate the cells from the top (Evaluation ▸ Evaluate Notebook). Every example is followed by the result to expect, and by checks: lines that end True when the claim holds. Part I uses only small algebras of its own; Part II defines the whole language of the Lab, so after it any cell of the Lab's notebooks can be evaluated here. The same text is part of what the Lab's TA (an AI-model) reads before it answers, so that its explanations of code use the words used here."]]
json.dump({"H": H, "P1": P1, "P2": P2}, open("tutorial_cells.json", "w"), ensure_ascii=False)
print(len(P1) + len(P2) + len(H), "cells")
