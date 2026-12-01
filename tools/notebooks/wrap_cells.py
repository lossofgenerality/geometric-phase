"""Wrap each Lab cell (lab/cells/s01..s17) in Block[{its own names}, ...], so that no value of one section reaches another.
   A cell's top-level statements are found by bracket depth; a statement that displayed a result (no semicolon, not a check,
   not the last) becomes Print[...]; the last statement stays the cell's result. Run once; cells already wrapped are left alone."""
import re, sys, pathlib
OPS = set("=+-*/&|,>:<^@~.\\!")
def statements(src):
    out, cur, depth, i, n = [], "", 0, 0, len(src)
    instr, incom = False, 0
    while i < n:
        c = src[i]
        if incom:
            if src.startswith("*)", i): incom -= 1; cur += "*)"; i += 2; continue
            if src.startswith("(*", i): incom += 1; cur += "(*"; i += 2; continue
            cur += c; i += 1; continue
        if instr:
            cur += c
            if c == "\\" and i + 1 < n: cur += src[i + 1]; i += 2; continue
            if c == '"': instr = False
            i += 1; continue
        if src.startswith("(*", i): incom = 1; cur += "(*"; i += 2; continue
        if c == '"': instr = True; cur += c; i += 1; continue
        if c in "([{": depth += 1
        if c in ")]}": depth -= 1
        if c == "\n" and depth == 0:
            code = re.sub(r"\(\*.*?\*\)", "", cur, flags=re.S).rstrip()
            if code and code[-1] not in OPS: out.append(cur); cur = ""; i += 1; continue
            if not code.strip(): out.append(cur); cur = ""; i += 1; continue
        cur += c; i += 1
    if cur.strip(): out.append(cur)
    return out
def code_of(s): return re.sub(r"\(\*.*?\*\)", "", s, flags=re.S).strip()
NAME = r"((?:\\\[[A-Za-z]+\]|[A-Za-z$])(?:\\\[[A-Za-z]+\]|[\w$])*)"
def wrap(src):
    sts = statements(src.strip() + "\n")
    codes = [k for k, s in enumerate(sts) if code_of(s)]
    names = []
    for s in sts:
        for m in re.finditer(r"(?:^|;)\s*" + NAME + r"\s*(?:\[[^=]*?\])?\s*:?=(?!=)", code_of(s), flags=re.M):
            if m.group(1) not in names and m.group(1) not in ("check",): names.append(m.group(1))
    local = set()
    for m in re.finditer(r"(?:Module|Block|With|DynamicModule)\[\{([^}]*)\}", src):
        for v in m.group(1).split(","):
            v = v.split("=")[0].strip()
            if v: local.add(v)
    top = []
    for s in sts:
        for m in re.finditer(r"(?:^(?=\S)|;[ \t]*)" + NAME + r"\s*(?:\[[^=]*?\])?\s*:?=(?!=)", code_of(s), flags=re.M):
            if m.group(1) not in top: top.append(m.group(1))
    names = [x for x in names if x in top or x not in local]
    names.append("$gpCoordinates")
    body = []
    for k, s in enumerate(sts):
        c = code_of(s)
        if not c: body.append(s.rstrip("\n")); continue
        last = (k == codes[-1])
        if last: body.append(s.rstrip("\n").rstrip().rstrip(";")); continue
        if c.endswith(";"): body.append(s.rstrip("\n")); continue
        if c.startswith("check["): body.append(s.rstrip("\n").rstrip() + ";"); continue
        lead = s[:len(s) - len(s.lstrip())]
        body.append(lead + "Print[" + s.strip() + "];")
    head = [s for s in body[:1] if s.lstrip().startswith("(* =====")]
    rest = body[len(head):]
    return "\n".join(head) + ("\n" if head else "") + "Block[{" + ", ".join(names) + "},   (* this section's own names: nothing here reaches another section *)\n" + "\n".join("  " + l if l else l for l in "\n".join(rest).split("\n")) + "\n]"
if __name__ == "__main__":
    R = pathlib.Path(__file__).resolve().parents[2]
    for f in sorted((R / "lab/cells").glob("s[0-9][0-9]_*.txt")):
        if f.name.startswith("s00"): continue
        t = f.read_text()
        if "\nBlock[{" in t: continue
        f.write_text(wrap(t) + "\n")
        print(f.name)
