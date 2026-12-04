"""jd-summary.md via --runner -> resume_summary.md, resume_title.md
Usage: python scripts/resume_select/select_summary.py --company-role <company-role> [--runner gemini|claude] [--repo-path <abs>]"""
import re
from pydantic import BaseModel
from common import args, read, read_json, prompt, run, write

repo, role, d = args()
titles = (read_json(d, "resume-view-intro.md")[0].get("title") or [])
PRONOUNS = re.compile(r"\b(I|me|my|we|our)\b", re.I)


class Reply(BaseModel):
    title_index: int  # position in intro `title` (0-based); -1 if there are no titles
    summary: str


def check(r):
    if titles and not 0 <= r.title_index < len(titles):
        return f"title_index must be 0..{len(titles) - 1}, got {r.title_index}"
    words = len(r.summary.split())
    if words > 60:
        return f"summary is {words} words; max 60"
    if m := PRONOUNS.search(r.summary):
        return f"summary uses first-person pronoun '{m[0]}'"
    if "\n" in r.summary.strip():
        return "summary must be one paragraph"


names = ["original_jd.md", "jd_requirements.md", "selected_pitches.md", "selected_employment.md", "resume-view-intro.md"]
text = prompt("jd-summary.md", repo, role, {n: read(d, n) for n in names},
              f"return `title_index` (0-based position in the intro `title` list{'' if titles else '; -1, there are none'}) "
              "and `summary` (the paragraph from step 4). Files are written automatically.")
r, tokens = run(text, Reply, check)
write(d, "resume_summary.md", tokens, r.summary.strip())
if titles:
    write(d, "resume_title.md", 0, titles[r.title_index])
