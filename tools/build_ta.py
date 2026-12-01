"""Build the TA's knowledge pack, ta/knowledge.json, from the Lab's own files (one source each):
   the eighteen sections (their ledes and Wolfram cells), the language and its glossary, the paper written in the
   language, the paper's notebook section by section with its summary of results, the tutorial on the language (Part II names the
   language's blocks instead of repeating them), and the Lab's results and references.
   The rules (ta/rules.md) and the tool (ta/tool.json) are carried in the pack, so pages and the examination send the same."""
import json, re, pathlib, datetime
R = pathlib.Path(__file__).resolve().parents[1]
NAMES = {"Xi":"ξ","Eta":"η","Omega":"ω","Theta":"θ","Phi":"φ","Psi":"ψ","CapitalPhi":"Φ","Cross":"⨯","Wedge":"∧","SmallCircle":"∘",
 "CircleDot":"⊙","LeftAngleBracket":"⟨","RightAngleBracket":"⟩","DifferentialD":"ⅆ","ScriptCapitalA":"𝒜","ScriptCapitalD":"𝒟",
 "Element":"∈","CenterDot":"·","Dash":"–","Ellipsis":"…","GothicE":"𝔢","GothicG":"𝔤","GothicH":"𝔥","GothicO":"𝔬","GothicS":"𝔰",
 "Minus":"−","Section":"§","Times":"×","Alpha":"α","Beta":"β","Gamma":"γ","Delta":"δ","Epsilon":"ε","Lambda":"λ","Mu":"μ","Rho":"ρ",
 "Sigma":"σ","Tau":"τ","CapitalOmega":"Ω","CapitalGamma":"Γ","Degree":"°","Pi":"π","Infinity":"∞","Rule":"→","DoubleStruckCapitalR":"ℝ","PartialD":"∂","InvisibleSpace":""}
def uni(s):
    s = re.sub(r'\\\[([A-Za-z]+)\]', lambda m: NAMES.get(m.group(1), m.group(0)), s)
    s = re.sub(r'\\:([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), s)
    return re.sub(r'\\\.([0-9a-fA-F]{2})', lambda m: chr(int(m.group(1), 16)), s)
tpl = (R/"lab/page/template.html").read_text()
ledes = dict(re.findall(r'\n (s\d\d|start): "((?:[^"\\]|\\.)*)",', tpl))
titles = dict(re.findall(r'\["(s\d\d)", "\d+", "([^"]+)"\]', tpl))
docs = []
docs.append({"name": "About the Lab", "source": "the Lab's start page",
  "text": ledes.get("start", "") + "\nThe Lab: https://lossofgenerality.github.io/geometric-phase/lab/ . The 3D animations of the paper's eight systems: https://lossofgenerality.github.io/geometric-phase/docs/ . Sources: GitHub geometric-phase."})
for f in sorted((R/"lab/cells").glob("s*.txt")):
    k = f.name[:3]
    if k == "s00": continue
    docs.append({"name": f"Lab §{int(k[1:])} {titles.get(k, '')}", "source": f"lab/cells/{f.name}",
                 "text": ledes.get(k, "") + "\n\nThe section's Wolfram cell, in the Lab's language:\n" + uni(f.read_text().strip())})
g = (R/"src/language/gp_glossary.txt").read_text()
rows = re.findall(r'\{"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"\}', g)
docs.append({"name": "The language: glossary", "source": "src/language/gp_glossary.txt",
  "text": "\n".join(" | ".join(uni(c).replace('\\"', '"') for c in r) for r in rows)})
docs.append({"name": "The language: its definitions", "source": "src/language/gp_language.txt", "text": uni((R/"src/language/gp_language.txt").read_text())})
docs.append({"name": "The paper written in the language", "source": "src/language/gp_paper.txt", "text": uni((R/"src/language/gp_paper.txt").read_text())})
for f in sorted((R/"src/cells").glob("c*.txt")):
    docs.append({"name": "The paper's notebook, " + f.stem.split("_", 1)[1], "source": f"src/cells/{f.name}", "text": uni(f.read_text())})
tut = json.loads((R/"src/tutorial/tutorial_cells.json").read_text()); lang = (R/"src/language/gp_language.txt").read_text()
def plain(cells):  # the tutorial as plain text; Part II's code cells are the language's own blocks, already in the pack, so they are named, not repeated
    out = []
    for st, s in cells:
        if st == "Input" and s.strip() in lang: out.append("[the code of this block of src/language/gp_language.txt]")
        elif st == "Input": out.append("```\n" + s + "\n```")
        elif st == "Item": out.append("- " + s)
        elif st in ("Section", "Subsection"): out.append(("## " if st == "Section" else "### ") + s)
        else: out.append(s)
    return uni("\n\n".join(out))
docs.append({"name": "Tutorial, Part I: the tools (= and :=, patterns, /: up-values, attributes, display rules) on simpler algebras", "source": "Geometric-Phase-Language-Tutorial.nb (src/tutorial/tutorial_cells.json)", "text": plain(tut["P1"])})
docs.append({"name": "Tutorial, Part II: the Lab's language block by block, call by call", "source": "Geometric-Phase-Language-Tutorial.nb (src/tutorial/tutorial_cells.json)", "text": plain(tut["P2"])})
def plainAll(cells):  # a notebook as plain text, its code included
    out = []
    for st, s in cells:
        if st == "Input": out.append("```\n" + s + "\n```")
        elif st == "Item": out.append("- " + s)
        elif st in ("Section", "Subsection"): out.append(("## " if st == "Section" else "### ") + s)
        else: out.append(s)
    return uni("\n\n".join(out))
sw = json.loads((R/"sidewinding/sidewinding_cells.json").read_text())
docs.append({"name": "Sidewinding: the notebook, text and code (the model of Lab §17 in full)", "source": "sidewinding/Sidewinding.nb (sidewinding/sidewinding_cells.json)", "text": plainAll(sw["G"])})
sp = json.loads((R/"spider/spider_cells.json").read_text())
docs.append({"name": "Spider walking: the notebook, text and code (the model of Lab §18 in full)", "source": "spider/Spider-Walking.nb (spider/spider_cells.json)", "text": plainAll(sp["G"])})
gr = json.loads((R/"grammars/grammar_cells.json").read_text())
docs.append({"name": "Parametric grammars and modules: the notebook, text and code", "source": "grammars/Parametric-Grammars-and-Modules.nb (grammars/grammar_cells.json)", "text": plainAll(gr["G"])})
docs.append({"name": "The Lab's companion pages and their demonstrations", "source": "ta/pages.md", "text": (R/"ta/pages.md").read_text()})
docs.append({"name": "Results and references from the Lab", "source": "the Lab's sections, checked in its notebooks", "text": (R/"ta/results.md").read_text()})
pack = {"title": "the Geometric Phase Lab", "built": datetime.datetime.now(datetime.timezone.utc).strftime("%d %B %Y, %H:%M UTC"),
        "rules": (R/"ta/rules.md").read_text(), "tool": json.loads((R/"ta/tool.json").read_text()), "documents": docs}
(R/"ta/knowledge.json").write_text(json.dumps(pack, ensure_ascii=False, indent=0))
print(len(docs), "documents,", sum(len(d["text"]) for d in docs), "characters")
