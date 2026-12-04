"""Normalize aliases.md Skill names to skills.name (exact, case-insensitive; Skill and Aliases columns only), and apply the same renames to jd_requirements.md.
Usage: python normalize_aliases.py --temp-abs-path <repo>/temp/applications/[company-role]/temp"""
import argparse, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "vector"))
import db

ap = argparse.ArgumentParser()
ap.add_argument("--temp-abs-path", required=True)
temp = Path(ap.parse_args().temp_abs_path)
aliases_md, req_md = temp / "aliases.md", temp / "jd_requirements.md"

with db.pg_connect(db.env("RESUME_READER_DB_URL")) as conn:
    names = {r[0].casefold(): r[0] for r in conn.execute("select name from skills").fetchall()}

renames, out = {}, []
for line in aliases_md.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if not line.startswith("|") or len(cells) < 3 or cells[0] in ("Skill", "") or set(cells[0]) <= set("-: "):
        out.append(line)
        continue
    skill, aliases = cells[0], [a.strip() for a in cells[1].split(",") if a.strip()]
    hit = names.get(skill.casefold()) or next((names[a.casefold()] for a in aliases if a.casefold() in names), None)
    if hit and hit != skill:
        aliases = [skill] + [a for a in aliases if a.casefold() != hit.casefold()]
        renames[skill] = hit
        cells[0], cells[1] = hit, ", ".join(aliases)
        line = "| " + " | ".join(cells) + " |"
    out.append(line)
aliases_md.write_text("\n".join(out) + "\n", encoding="utf-8")

# jd_requirements.md list items: "- <name>" or "- <name> - explicit|abstract"
item = re.compile(r"^(- )(.+?)( - (?:explicit|abstract))?$")
req = []
for line in req_md.read_text(encoding="utf-8").splitlines():
    m = item.match(line)
    if m and m.group(2) in renames:
        line = m.group(1) + renames[m.group(2)] + (m.group(3) or "")
    req.append(line)
req_md.write_text("\n".join(req) + "\n", encoding="utf-8")

for old, new in renames.items():
    print(f"{old} -> {new}")
