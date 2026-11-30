"""Build every page of the site with one build number: the home page, the animations page and the Lab.
   One source each: src/home/, src/docs-template.html, lab/page/; shared scripts in src/js/."""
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
a = re.sub(r'<div class="appbar">.*?</div>\n', "", d, count=1, flags=re.S)
a = re.sub(r"\{ const el = document.getElementById\('ccn-say'\).*?sw: false \}\); \}", "", a, flags=re.S)
(R/"docs/artifact.html").write_text(a)
subprocess.run([sys.executable, str(R/"lab/page/build.py"), BUILD, UPD], check=True)
print("site build", BUILD)
