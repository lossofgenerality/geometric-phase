"""Write spider/spider_cells.json from spider.py (which reads spider_core.wl)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open("spider.py").read())
UPDATED = sys.argv[1] if len(sys.argv) > 1 else "2026-12-01 20:00 UTC"
by = "By Dara O Shayda and Hikari Noor Hoshino (星野ヌール)\nAI System Programming Laboratory\nComputational Classnotes"
H = [["Title", "Spider walking"], ["Subtitle", "The geometric phase of a spider walking on eight legs: the alternating tetrapod, steering, and the loss of two legs, in the language of the Geometric Phase Lab"],
 ["Text", by], ["Text", "Updated " + UPDATED + ". © Computational Classnotes · CC BY-NC-SA 4.0"],
 ["Section", "How to read this notebook"],
 ["Text", "Evaluate the cells from the top; the first loads the Lab's language from the repository. Each piece of code is followed by an explanation of every call, the result to expect, and checks that end True. The live version is the page Spider walking, at lossofgenerality.github.io/geometric-phase/spider/, which runs the same model and compares its numbers with this notebook's."]]
json.dump({"H": H, "G": G}, open("spider_cells.json", "w"), ensure_ascii=False)
print(len(G) + len(H), "cells")
