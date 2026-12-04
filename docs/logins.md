# Logins

LLM instructions. Items from `install.md` that need a user login or account. For each: check if already logged in; if not, ask the user to log in. Never enter passwords or keys yourself; the user does.

## CLI
- `gh`: `gh auth login`
- Claude CLI: `claude` (log in on first run)
- Supabase CLI: `supabase login`, then `supabase link --project-ref <ref>`

## Accounts / API keys
- Supabase: project owner account; DB role passwords for `resume_reader`, `transcriber`
- Google AI Studio: `RESUME_GEMINI_KEY`
- Gmail: app password for `GMAIL_PASS` (notify-inbound-message)
- Sentry (optional): `SENTRY_DSN`
- OTLP telemetry provider (optional): `OTEL_EXPORTER_OTLP_HEADERS`

## MCPs / connectors
- Supabase connector/MCP: OAuth to the project
- Composio MCP: API key; connect Gmail and Google Calendar
- EasyPlaywrightMCP: per-site login profiles (`login` / `set_session_auth`)
- Claude in Chrome: sign in to the extension; user signs in to job sites and ATS scanners in Chrome
- Fathom (optional): OAuth to Fathom account
