# gt-mcp

MCP server for Graph Talk person lookups, plus (in progress) a Python client built on the
Claude Agent SDK that will replace the current Claude Code workflow. Server and client live in
one repo because the server has a single consumer.

## Layout
- `graph_talk/` - shared code: HTTP client, resource client, response cleaner
- `server/` - MCP server (`server/main.py`); tools wrap `graph_talk`
- `client/` - Agent SDK client (placeholder; spawns the server over stdio)
- `tests/server/`, `tests/client/` - tests; JSON fixtures in `tests/responses/`

## Commands
- Install: `pip install -e ".[dev]"` (add `client` extra for the client)
- Run server: `gt-server` (or `python -m server.main`)
- Tests: existing tests are standalone scripts, not pytest tests. Run from the repo root
  (fixtures use root-relative paths): `python tests/server/test_response_cleaner.py`.
  `test_http_client.py` calls the live Graph Talk API and needs `.env`.
  Converting them to real pytest tests is a TODO.

## Subagents
- `person-profiler` (`.claude/agents/person-profiler.md`): one-page briefing for a person from a
  client number or person ID. Read-only, masks bank/social-security/document numbers by default.

## Conventions
- Tool responses go through `graph_talk.response_cleaner.clean_response`.
- Person tools take the internal person ID (`ID-xxxx`), not the client number; use
  `find_person_id` first.
- Config comes from `.env` (see `.env.example`); never commit `.env`.
