# Generic Role to JD

Input: career path or generic position (role text) from master.

1. Research the role with web search (at least 3 searches: current postings, required skills, typical responsibilities). Do not read the DB or any repo file.
2. Write an abstract, company-agnostic JD from the most common findings. No company names, locations, salary, benefits or EEO text. Sections:
   - `# <Role title>`
   - `## About the role`: 2-3 sentences.
   - `## Responsibilities`: 5-8 bullets.
   - `## Required qualifications`: must-haves most postings share; name specific tools only when most postings name them, else use the abstract category.
   - `## Preferred qualifications`: common nice-to-haves.
3. Output to `<repo path>/temp/applications/[company-role]/temp/original_jd.md`.
