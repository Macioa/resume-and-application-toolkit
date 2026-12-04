# ATS Review

## Inputs

- Job role or career path from user. Prompt for it if not given.

## Phase 1: Generate resume

1. Set `[company-role]` = `generic-<role slug>`.
2. Run `tasks/resume/create/generic/generic-master.md` as a `jd-master` agent with the role text.
3. Render the PDF: `python tasks/resume/templates/<template>.py --input-abs-path <temp>/final.md --output-abs-path <temp>/resume-<template>.pdf` (default template: first in `tasks/resume/templates/`).

## Phase 2: Scan

Browser: Claude in Chrome. Upload the PDF via the page's hidden file input (`file_upload`); never click the upload button. Decline non-essential cookies. Close tabs when done.

Run each site. If one fails or blocks, record why and continue.

| Site | URL | Steps |
|---|---|---|
| DailyRemote | https://dailyremote.com/tools/ats-resume-checker | Upload. Results load in place. Record overall score, every category score, and each failed or warning check. |
| scale.jobs | https://scale.jobs/free-tools/ats-checker | Upload, click View Result, wait ~30s. Expand Keyword Analysis, Suggested Improvements, Resume Strengths. Record overall and content scores, summary, matched keywords, strengths, critical missing elements, each suggested improvement. |
| Toptal | https://www.toptal.com/resume/ats-resume-checker | Upload, enter the role as target job title, click Review My Resume, wait ~60s. Record total score and each category. Requires an email address visible in the resume text. |
| Novoresume | https://novoresume.com/tools/ats-resume-checker | Upload, tick the Terms of Use checkbox (box itself, not the label link), Continue. Background: country, experience level, goal "Apply for a job". Paste the Required qualifications from `original_jd.md` (50+ chars). Record ATS match score, each key area score and comment, AI suggestions. |

Use `get_page_text` or `javascript_tool` reading `document.body.innerText` from the results heading to extract text. Strip URLs from extracted text.

## Phase 3: Report

Show in chat, succinct and structured:

1. **Overall table**: site, score, role/JD given, notes (blocked, paywalled, etc.).
2. **One table per site**: category, score, issues flagged, passed checks (where given).
3. **Shared issues table**: issue, which sites flagged it, source (pipeline step, template, or DB content).
4. **Biggest impact changes**: ranked short list, most sites helped first. For each: the change, sites it helps, and whether it is a pipeline change or a DB content edit. Avoid changes that cut content (e.g. fewer bullets) unless every site rewards it.

Make no changes. Report only.
