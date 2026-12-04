# Install

LLM instructions. Run from the repo root. For each step: check if already installed or set; if not, install or ask the user for the value. Never print secrets. Never commit `local.env`. Report a checklist at the end: done / skipped / needs user. After installing, complete `logins.md` for everything that needs an account or login.

## 1. CLI tools
- `git`, `gh` (run `gh auth login` if not logged in), `curl`
- Python 3.10+ with pip
- Node.js (provides `npx`; used by `tasks/db/graph.md`: `@dbml/cli`, `@softwaretechnik/dbml-renderer`)
- ffmpeg / ffprobe: `winget install Gyan.FFmpeg` (Mac: `brew install ffmpeg`)
- Claude CLI (`claude`, logged in): fallback runner for `scripts/resume_select` (`--runner claude`)
- Supabase CLI: deploys `supabase/functions` and sets their secrets

## 2. Python packages
`python -m pip install pydantic requests pg8000 "psycopg[binary]" reportlab python-docx fastembed faster-whisper sherpa-onnx numpy edge-tts`
- Auto-installed on first run if missing: `scripts/vector` (fastembed, psycopg), `scripts/transcribe` (faster-whisper, sherpa-onnx, numpy)
- Models download on first run, no key needed: fastembed BAAI/bge-base-en-v1.5, Whisper, sherpa-onnx pyannote segmentation and titanet speaker embedding (to `~/.cache/transcribe`)

## 3. Node packages
- Playwright: `npm i -D @playwright/test` then `npx playwright install`

## 4. Supabase
1. Ask the user for a Supabase project (create at supabase.com if none).
2. Apply `supabase/migrations/*.sql` in numeric order.
3. Create the DB roles' passwords (`resume_reader`, `transcriber`) out of band; ask the user to set them.
4. Deploy edge functions: `supabase functions deploy embed-skill get-jwt notify-inbound-message`
5. Set function secrets (`supabase secrets set NAME=value`), asking the user for each:
   - `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`: project API settings
   - `RESUME_READER_KEY`, `LLM_JWT_SECRET`, `JWT_PROXY_SECRET`: get-jwt
   - `WEBHOOK_SECRET`, `GMAIL_USER`, `GMAIL_PASS` (Gmail app password), `NOTIFY_TO`: notify-inbound-message
   - `ALLOWED_ORIGINS`: CORS allowlist
   - Optional telemetry: `SENTRY_DSN`, `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_HEADERS`, `TELEMETRY_IGNORE_IPS`

## 5. local.env
Copy `local.env.example` to `local.env`. Ask the user for each value:
- `RESUME_READER_DB_URL`: Postgres URL for the `resume_reader` role (resume scripts, skill search)
- `TRANSCRIBER_DB_URL`: Postgres URL for the `transcriber` role (`scripts/vector`)
- `RESUME_GEMINI_KEY`: Google AI Studio API key (aistudio.google.com) for the default Gemini runner
- `KEEPALIVE_URL`, `KEEPALIVE_KEY`: `public.alive` PostgREST URL and publishable key (`scripts/keepalive.py`)
- Optional: `SENTRY_DSN`, `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_HEADERS`, `TELEMETRY_IGNORE_IPS`

## 6. MCP servers and connectors
Install each and add to the LLM client (e.g. `.mcp.json` for Claude Code). Logins: `logins.md`.
- Supabase connector/MCP: project access (all DB reads and writes)
- `testonly-donotuse-supabase-resume`: read-only resume MCP used by the `jd-step` agent
- Composio MCP (composio.dev, API key): Gmail, Google Calendar
- EasyPlaywrightMCP: https://github.com/Macioa/EasyPlaywrightMCP
- Claude in Chrome (browser extension): job sites, applications, ATS scanners
- Fathom (optional): call transcripts; local Whisper is the fallback

## 7. Verify
- `gh auth status`, `claude --version`, `ffmpeg -version`, `npx --version`
- `python scripts/resume_view.py --help` connects with `RESUME_READER_DB_URL`
- Each MCP lists its tools
