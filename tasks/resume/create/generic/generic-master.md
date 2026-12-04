# Resume for Generic Role (master)

Run as `jd-master` agent.

Input: career path or generic position from user (e.g. "senior backend engineer"). Set `[company-role]` = `generic-<role slug>` and `<repo path>` (absolute path of project root).

Create folder `<repo path>/temp/applications/[company-role]/temp` before starting groups.

Same as `../for-jd/for-jd-master.md` except Group 1. Run groups synchronously, in order. Run steps inside each group asynchronously (all at once); wait for all before next group.
Task paths below are relative to `<repo path>/tasks/resume/create/`.
Steps marked (direct): run yourself, no agent, no token line. Other steps in isolated context (fresh `jd-step` agent). Pass only: task file path, `[company-role]`, `<repo path>`, and for `generic-role-to-jd.md` the role text. Do not read files unless instructed.
After each step completes, prepend its token usage (from the Agent result's usage, not the agent's own report) to its output file as first line: `Tokens: <n>`, followed by a blank line.

**Group 1**
- `generic/tasks/generic-role-to-jd.md` → `original_jd.md`
- (direct) `for-jd/tasks/jd-resume-view.md` → `resume-view-*.md`

**Group 2**
- `for-jd/tasks/jd-requirements.md` → `jd_requirements.md`

**Group 3**
- (opus, low effort) `for-jd/tasks/jd-aliases.md` → `aliases.md`

**Group 3b**
- (direct) `python <repo path>/scripts/resume_select/normalize_aliases.py --temp-abs-path <repo path>/temp/applications/[company-role]/temp` → renames in `aliases.md`, `jd_requirements.md` (Skill/Aliases exact match to `skills.name`)

**Group 4**
- (direct) `for-jd/tasks/jd-skill-search.md` → `skill_search_output.md`

**Group 5**
- `for-jd/tasks/jd-embedding-review.md` → `embedding_suggestions.md`

!!! STOP Here and present top jd requirements vs fuzzy matches. Continue after user approval

**Group 6**

Run each with `--runner gemini`. If one exits non-zero, rerun only that script with `--runner claude`. HALT if Claude also fails.
- (direct) `python <repo path>/scripts/resume_select/select_skills.py --company-role [company-role] --runner gemini` → `selected_skills.md`
- (direct) `python <repo path>/scripts/resume_select/select_employment.py --company-role [company-role] --runner gemini` → `selected_employment.md`
- (direct) `python <repo path>/scripts/resume_select/select_projects.py --company-role [company-role] --runner gemini` → `selected_projects.md`
- (direct) `python <repo path>/scripts/resume_select/select_pitches.py --company-role [company-role] --runner gemini` → `selected_pitches.md`

**Group 7**
- (direct) `python <repo path>/scripts/resume_select/select_summary.py --company-role [company-role] --runner gemini` → `resume_summary.md`, `resume_title.md`. On non-zero exit rerun with `--runner claude`; HALT if Claude also fails.

**Group 8**
- (direct) `for-jd/tasks/jd-final.md` → `final.md`
