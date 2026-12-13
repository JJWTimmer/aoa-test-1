# AGENTS.md

Instructions for coding agents (and humans) working in this repository.

## Setup
    python -m pip install -r requirements-dev.txt

## Test
    python -m pytest -q

## Lint and format
    ruff check .
    ruff format .

## Conventions
- Source code lives in `src/`, tests in `tests/`.
- New behaviour needs tests. Existing tests must keep passing.
- Keep changes small and focused on the ticket. Commit locally with a clear message; never push.
- Do not edit CI files (`.github/workflows/**`), `CODEOWNERS`, `AGENTS.md`, `opencode.json`,
  `.opencode/**`, `CLAUDE.md` or `.cursorrules` unless the ticket requires it. If one is needed,
  say which file and why in your final summary; a technical owner must approve it first.
