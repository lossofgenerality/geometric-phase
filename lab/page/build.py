import json, re, datetime, pathlib, html
R = pathlib.Path(__file__).resolve().parents[2]
NAMES = {"Xi":"ξ","Eta":"η","Omega":"ω","Theta":"θ","Phi":"φ","Psi":"ψ","CapitalPhi":"Φ","Cross":"⨯","Wedge":"∧","SmallCircle":"∘",
 "CircleDot":"⊙","LeftAngleBracket":"⟨","RightAngleBracket":"⟩","DifferentialD":"ⅆ","ScriptCapitalA":"𝒜","ScriptCapitalD":"𝒟",
 "Element":"∈","CenterDot":"·","Dash":"–","Ellipsis":"…","GothicE":"𝔢","GothicG":"𝔤","GothicH":"𝔥","GothicO":"𝔬","GothicS":"𝔰",
 "Minus":"−","Section":"§","Times":"×"}
def uni(s):
    s = re.sub(r'\\\[([A-Za-z]+)\]', lambda m: NAMES.get(m.group(1), m.group(0)), s)
    s = re.sub(r'\\:([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), s)
    return re.sub(r'\\\.([0-9a-fA-F]{2})', lambda m: chr(int(m.group(1), 16)), s)
lang = (R/"src/language/gp_language.txt").read_text()
CHECK = 'check[label_String, test_] := (Print[If[TrueQ[test], "\\:2713 ", "\\:2717 "] <> label]; Null);'
prelude = lang + "\n" + CHECK + "\n"
assert "`" not in prelude, "backtick breaks String.raw"
snips = {}
for f in sorted((R/"lab/cells").glob("s*.txt")):
    k = f.name[:3]
    if k != "s00": snips[k] = uni(f.read_text().strip())
paper = (R/"src/language/gp_paper.txt").read_text()
paper = re.sub(r'^check\[label_String.*\n', '', paper, flags=re.M)
snips["paper"] = uni(paper.strip())
g = (R/"src/language/gp_glossary.txt").read_text()
rows = re.findall(r'\{"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"\}', g)
tb = '<table class="data gloss"><thead><tr><th class="l">In the paper</th><th class="l">What to type</th><th class="l">Meaning</th><th class="l">Eq.</th></tr></thead><tbody>'
rows = [r for r in rows if r[0] != "in the paper"]
for r in rows: tb += "<tr>" + "".join(f'<td class="l">{html.escape(uni(c))}</td>' for c in r) + "</tr>"
tb += "</tbody></table>"
css = (R.parent/"lossofgenerality/laplacian-lab/index.html").read_text().split("<style>")[1].split("</style>")[0]
t = (R/"lab/page/template.html").read_text()
t = t.replace("__CSS__", css).replace("__PRELUDE__", prelude).replace("__SNIPS__", json.dumps(snips, ensure_ascii=False)) \
     .replace("__GLOSSARY__", json.dumps(tb, ensure_ascii=False)).replace("__UPDATED__", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"))
(R/"lab/index.html").write_text(t)
print(len(rows), "glossary rows;", len(snips), "cells;", len(t), "bytes")
