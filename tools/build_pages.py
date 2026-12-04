"""Build every page of the site with one build number: the home page, the animations page, the Lab, the parametric plants, sidewinding and the spider.
   One source each: src/home/, src/docs-template.html, lab/page/, src/grammars-template.html; shared scripts in src/js/."""
import base64 as _b64
import pathlib, datetime, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc); BUILD = now.strftime("%Y.%m.%d-%H%M"); UPD = now.strftime("%Y-%m-%d %H:%M")
def inline(t, name, path):
    return re.sub(r"/\* %s:BEGIN \*/.*?/\* %s:END \*/" % (name, name), lambda m: "/* %s:BEGIN */\n" % name + (R/path).read_text() + "\n/* %s:END */" % name, t, flags=re.S)
h = (R/"src/home/template.html").read_text()
h = inline(h, "CCNAPP", "src/js/ccn-app.js").replace("__BUILD__", BUILD).replace("__UPDATED__", UPD)
(R/"index.html").write_text(h); (R/"sw.js").write_text((R/"src/home/sw.template.js").read_text().replace("__BUILD__", BUILD))
d = (R/"src/docs-template.html").read_text()
d = inline(inline(d, "CCNAPP", "src/js/ccn-app.js"), "BUNDLE", "src/js/bundle.js").replace("__BUILD__", BUILD)
(R/"docs/index.html").write_text(d)
# the claude.ai copy of the animations page: the same page without the Update bar (the host keeps it current)
a = re.sub(r'<div class="appbar">.*?</div>\n', '<div class="appbar"><a class="ccn-logo" href="https://lossofgenerality.github.io/geometric-phase/" aria-label="Computational Classnotes"><picture><source srcset="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked-on-dark.png" media="(prefers-color-scheme: dark)"><img src="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="110" style="display:block;height:auto"></picture></a></div>\n', d, count=1, flags=re.S)
a = re.sub(r"\{ const el = document.getElementById\('ccn-say'\).*?sw: false \}\); \}", "", a, flags=re.S)
(R/"docs/artifact.html").write_text(a)
# the sidewinding page, and its claude.ai copy
for src, dst, nb, tag, js in [("src/sidewinding-template.html", "sidewinding", "Sidewinding.nb", "SIDEWIND", "src/js/sidewind.js"),
                              ("src/spider-template.html", "spider", "Spider-Walking.nb", "SPIDER", "src/js/spider.js")]:
    sq = inline(inline(inline((R/src).read_text(), "CCNAPP", "src/js/ccn-app.js"), "BUNDLE", "src/js/bundle.js"), tag, js).replace("__BUILD__", BUILD)
    (R/dst/"index.html").write_text(sq)
    sa = re.sub(r'<div class="appbar">.*?</div>\n', '<div class="appbar"><a class="ccn-logo" href="https://lossofgenerality.github.io/geometric-phase/" aria-label="Computational Classnotes"><picture><source srcset="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked-on-dark.png" media="(prefers-color-scheme: dark)"><img src="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="110" style="display:block;height:auto"></picture></a></div>\n', sq, count=1, flags=re.S)
    sa = re.sub(r"\{ const el = document.getElementById\('ccn-say'\).*?sw: false \}\); \}", "", sa, flags=re.S)
    sa = sa.replace('href="%s"' % nb, 'href="https://lossofgenerality.github.io/geometric-phase/%s/%s"' % (dst, nb))
    (R/dst/"artifact.html").write_text(sa)
# the parametric plants page, and its claude.ai copy (the same page without the Update bar)
gq = inline((R/"src/grammars-template.html").read_text(), "CCNAPP", "src/js/ccn-app.js").replace("__BUILD__", BUILD)
(R/"grammars/index.html").write_text(gq)
ga = re.sub(r'<div class="appbar">.*?</div>\n', '<div class="appbar"><a class="ccn-logo" href="https://lossofgenerality.github.io/geometric-phase/" aria-label="Computational Classnotes"><picture><source srcset="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked-on-dark.png" media="(prefers-color-scheme: dark)"><img src="https://lossofgenerality.github.io/geometric-phase/brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="110" style="display:block;height:auto"></picture></a></div>\n', gq, count=1, flags=re.S)
ga = re.sub(r"\{ const el = document.getElementById\('ccn-say'\).*?sw: false \}\); \}", "", ga, flags=re.S)
ga = ga.replace('href="Parametric-Grammars-and-Modules.nb"', 'href="https://lossofgenerality.github.io/geometric-phase/grammars/Parametric-Grammars-and-Modules.nb"')
(R/"grammars/artifact.html").write_text(ga)
subprocess.run([sys.executable, str(R/"lab/page/build.py"), BUILD, UPD], check=True)
# the public document on the TA: Markdown to a page in the site's style, the CCN logo at its top left
html = subprocess.run(["pandoc", str(R/"ta/how-the-ta-works.md"), "-f", "markdown", "-t", "html5"], capture_output=True, text=True, check=True).stdout
page = inline((R/"src/ta-doc-template.html").read_text(), "CCNAPP", "src/js/ccn-app.js").replace("__BODY__", html).replace("__BUILD__", BUILD)
(R/"ta/how-the-ta-works.html").write_text(page)
# the library, with its Update button
lq = inline((R/"src/library-template.html").read_text(), "CCNAPP", "src/js/ccn-app.js").replace("__BUILD__", BUILD)
(R/"library.html").write_text(lq)
print("site build", BUILD)
# the hosted copies admit no images from other sites: the logo travels inside them, as data
def _datauri(name):
    return "data:image/png;base64," + _b64.b64encode((R/"brand"/(name + "-360.png")).read_bytes()).decode()
SITE = "https://lossofgenerality.github.io/geometric-phase/brand/"
for f in [R/"docs/artifact.html", R/"lab/page/artifact.html", R/"grammars/artifact.html", R/"sidewinding/artifact.html", R/"spider/artifact.html"]:
    s = f.read_text()
    s = s.replace(SITE + "ccn-brand-stacked-on-dark.png", _datauri("ccn-brand-stacked-on-dark")).replace(SITE + "ccn-brand-stacked.png", _datauri("ccn-brand-stacked"))
    f.write_text(s)
