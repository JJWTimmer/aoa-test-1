# agent-ready-template-instance

A minimal repository that satisfies everything the always-on-agent system needs from a target
repo. Use it as a GitHub template ("Use this template"), then replace the placeholder project with
your own code.

## What is in here
| File | Why |
|---|---|
| `AGENTS.md` | Tells the agent how to set up, test and lint, and the rules for protected files |
| `.devcontainer/devcontainer.json` | The sandbox toolchain: ONLY `image` (or `build.dockerfile`) is accepted; the image must be glibc based and contain `git` and a shell |
| `.github/workflows/ci.yml` | CI that publishes a status check on every PR; read-only permissions, no secrets |
| `.github/CODEOWNERS` | Protected paths need a human owner's review |
| `.github/pull_request_template.md` | Consistent PR descriptions |
| `src/`, `tests/`, `pyproject.toml`, `requirements-dev.txt` | A tiny Python project so CI has something real to run; swap it for your stack and update `AGENTS.md` and the devcontainer image |

## One-time GitHub settings (after you create your repo from this template)
1. Settings, General: tick "Template repository" only on the template itself, not on repos made from it.
2. Install the GitHub App on this repository (Settings, GitHub Apps, Configure, add the repo).
3. Settings, Branches (or Rulesets): protect `main`: require a pull request, require the `test`
   status check from `CI`, require review from Code Owners, block force pushes. The agent's PRs
   are comment-type reviews and never approve, so a human always has to approve and merge.
4. Settings, Actions, General: Workflow permissions: "Read repository contents permission"; if
   the first PR run waits for approval ("Approve and run"), allow runs for the App's pull
   requests or approve once. Not yet verified live.
5. Replace `@JJWTimmer` in `.github/CODEOWNERS` with your own handle or team.

## Ticket checklist (Jira)
Write the ticket as a small, testable change: a clear summary, acceptance criteria, one repo per
ticket. See the always-on-agent docs: `docs/repo-readiness-guide.md` and `docs/adapters/jira.md`.
