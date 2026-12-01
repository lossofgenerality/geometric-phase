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
t0 = (R/"lab/page/template.html").read_text()
import sys
now = datetime.datetime.now(datetime.timezone.utc)
BUILD = sys.argv[1] if len(sys.argv) > 1 else now.strftime("%Y.%m.%d-%H%M")
UPD = sys.argv[2] if len(sys.argv) > 2 else now.strftime("%Y-%m-%d %H:%M")
common = t0.replace("__CSS__", css).replace("__PRELUDE__", prelude).replace("__SNIPS__", json.dumps(snips, ensure_ascii=False)) \
     .replace("__GLOSSARY__", json.dumps(tb, ensure_ascii=False)).replace("__UPDATED__", UPD).replace("__BUILD__", BUILD).replace("__BUNDLE__", (R/"src/js/bundle.js").read_text()).replace("__CCNAPP__", (R/"src/js/ccn-app.js").read_text()).replace("__SIDEWIND__", (R/"src/js/sidewind.js").read_text()).replace("__SPIDER__", "const SPIDER = (() => {\n" + (R/"src/js/spider.js").read_text() + "\nreturn { LEGS, HIPS, foot, stanceQ, connectionAt, stride, compose, expSE2 };\n})();")
PWA_HEAD = """<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#101826">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="GP Lab">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="64x64" href="icons/favicon-64.png">
<link rel="icon" type="image/svg+xml" href="icons/icon.svg">"""
# the installable web app, served from GitHub Pages: own copies of three.js, manifest, service worker
site = common.replace("__PWA_HEAD__", PWA_HEAD).replace("__THREE__", "vendor/three.min.js").replace("__ORBIT__", "vendor/OrbitControls.js") \
     .replace("__PWA__", "true").replace(" __APPBAR_HIDDEN__", "").replace("__TAPACK__", "null").replace("__CCNLOGO__", '''<a class="ccn-logo" href="../" aria-label="Computational Classnotes"><picture><source srcset="brand/ccn-brand-stacked-on-dark.png" media="(prefers-color-scheme: dark)"><img src="brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="96" style="display:block;height:auto"></picture></a>''')
(R/"lab/index.html").write_text(site)
(R/"lab/sw.js").write_text((R/"lab/page/sw.template.js").read_text().replace("__BUILD__", BUILD))
# the single-file copy for claude.ai: three.js from the CDN, no install or update (the host keeps it current)
art = common.replace("__PWA_HEAD__", "").replace("__THREE__", "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js") \
     .replace("__ORBIT__", "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js").replace("__PWA__", "false").replace(" __APPBAR_HIDDEN__", " hidden").replace("__CCNLOGO__", '''<a class="ccn-logo" href="https://lossofgenerality.github.io/geometric-phase/" aria-label="Computational Classnotes"><picture><source srcset="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked-on-dark.png" media="(prefers-color-scheme: dark)"><img src="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="96" style="display:block;height:auto"></picture></a>''').replace("__TAPACK__", (R/"ta/knowledge.json").read_text().replace("</", "<\\/"))
(R/"lab/page/artifact.html").write_text(art)
print(len(rows), "glossary rows;", len(snips), "cells; build", BUILD, ";", len(site), "and", len(art), "bytes")
