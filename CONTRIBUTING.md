# Contributing

Read [AGENTS.md](AGENTS.md) and the relevant README contract first. Keep changes
small and preserve public paths, source evidence and all mandatory safety policies.
This workflow permits offline/synthetic verification only. It does not authorize
live target requests, research publication, worker activation or mailbox actions.

## Branches and review

1. Inspect `git status --short --branch`; preserve unrelated local changes.
2. Fetch origin and branch from the intended base using `feature/*`, `fix/*`,
   `docs/*` or `refactor/*`. Keep main protected by the existing PR workflow;
   never force-push main or discard unique commits.
3. Inspect test/fixture changes before implementation changes. Keep assertions,
   security gates, compatibility adapters and operational/evidence refs intact.
4. Record the base/head commits, actual commands, exit status, counts/skips,
   environment and limitations in the PR. Use the existing PR template if present.
5. Obtain required independent approval and checks on the exact head before
   squash merge. Drafts, missing evidence and unresolved review gates stay open.
   Delete branches only after proving integration or complete supersession and
   confirming no active PR, deployment, mailbox or evidence use.

## Verification

Run `git diff --check`; validate changed relative Markdown links against tracked paths. Run `python -B .github/scripts/check_docs.py` for local Markdown links. The maintenance workflow performs this offline documentation check for PRs and main. This static repository has no application lint/typecheck/test/build or deployment workflow. Do not claim automated validation that does not exist.

## Context and artifacts

Use `rg` / `rg --files`, targeted diffs and deterministic scripts. `.ignore`
filters default ripgrep searches; explicit paths remain available when relevant.
Keep manifests, tests, CI configs and lockfiles in Git; read lockfiles only for
dependency changes. No `.codexignore` support is assumed. Do not add generated
outputs, caches, logs, binaries, secrets or raw/private evidence. Existing
sanitized evidence and media require content review, never automatic deletion.

Inspect `git diff --cached --name-status` and `git diff --cached` before committing.
Passing synthetic tests does not establish a finding, operator acceptance or
authorization to deploy. Deployment/external actions retain their separate gates.
