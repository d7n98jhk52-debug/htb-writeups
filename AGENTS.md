# Agent instructions — HTB Writeups

## Stack and routing
- Static Markdown documentation; no application runtime, package manifest, test runner, build or deployment workflow is configured. `.github/workflows/maintenance.yml` checks local Markdown links on PRs and main.
- `README.md`: publication index and evidence limitations; `writeups/`: Russian lab narratives; `assets/`: existing illustrations; `reports/`: retained source PDF.
- Read the index and only the relevant writeup. Open media or source reports only when needed to verify that specific claim.

## Constraints and checks
- This maintenance task is offline/editorial only. Do not connect to labs or targets, execute exploit examples, acquire credentials, or publish new security findings.
- Preserve lab scope, source attribution and uncertainty. Do not upgrade hypotheses or unconfirmed root access to findings. Keep flags, passwords, private keys, private certificates and Kerberos tickets out of Git.
- Preserve existing media and source evidence; a second format or illustration is not proof of duplication.
- Run `git diff --check` and `python -B .github/scripts/check_docs.py` for tracked local Markdown links and document shape. There is no app lint/typecheck/test/build command; documentation CI does not validate lab claims.
- Review content and staged diff before pushing. Use PR review and retain any approval gates; documentation maintenance does not authorize deployment or disclosure.

## Context and repository workflow
- Search with `rg` / `rg --files`, then read only relevant files and targeted diffs. Reuse unchanged accepted evidence; use deterministic scripts for repeated checks.
- `.ignore` is a supported ripgrep search filter, not a Codex access-control or secret filter. Read excluded files explicitly only when relevant; no `.codexignore` support is assumed.
- Default searches exclude dependencies, build output, caches, logs, binaries, media, large data and lockfiles. Keep manifests, tests, CI and lockfiles tracked; read lockfiles only for dependency work.
- Preserve local work, unique commits, operational/mailbox/deployment/evidence refs and compatibility entry points. Use short-lived `feature/*`, `fix/*`, `docs/*`, `refactor/*` branches and PRs; never force-push main.
- Merge only complete approved PRs after checks on the exact head; never self-approve, weaken tests or bypass security/review gates. Production/external actions require their existing separate authorization.
