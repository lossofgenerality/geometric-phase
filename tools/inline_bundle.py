"""Put src/js/bundle.js into docs/index.html between its BUNDLE markers (one source for both pages)."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[1]
js = (R/"src/js/bundle.js").read_text()
p = R/"docs/index.html"; t = p.read_text()
t = re.sub(r"/\* BUNDLE:BEGIN \*/.*?/\* BUNDLE:END \*/", lambda m: "/* BUNDLE:BEGIN */\n" + js + "\n/* BUNDLE:END */", t, flags=re.S)
p.write_text(t); print("inlined", len(js), "bytes")
