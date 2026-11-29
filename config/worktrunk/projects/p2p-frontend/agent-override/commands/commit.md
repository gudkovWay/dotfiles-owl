---
name: commit
description: Create atomic Conventional Commits; automatically stage unstaged files when the index is empty. English messages, WL-tag support.
argument-hint: "[optional notes, e.g. release only for PS admin]"
---

# Commit

Create one or more atomic git commits following project conventions. If `git diff --cached` is empty but unstaged changes exist, inspect and stage them yourself without asking the user which files to add. Split independent topics into separate commits when needed.

## Commit Rules

Format: `type(scope): short description`

### Types
- `feat` — new feature
- `fix` — bug fix
- `refactor` — refactoring without behavior change
- `docs` — documentation
- `chore` — maintenance (deps, configs, scripts)
- `style` — formatting only, no logic changes
- `test` — tests
- `perf` — performance improvement
- `ci` — CI/CD
- `build` — build system

### Scope
Pick the most specific scope from the changed file paths:

Whitelabel apps: `psc`, `pcr`, `lp`, `gh`
Shared layers: `admin-layer`, `merchant-layer`, `form-layer`, `common-layer`
Feature area (if more precise): `cascade`, `auth`, `permissions`, `routes`, etc.
Omit scope for repo-wide changes (e.g. `chore: update deps`).

When changes span multiple whitelabels, use the shared layer scope rather than listing individual apps.

### Description
- English
- Lowercase, no period at end
- Max 72 characters total (including type and scope prefix)
- No backticks, no markdown, plain text only

### WL tag
Never ask about the whitelabel. Default to no tag.

Append `[TAG]` after the description only when the user says so in the arguments of the command
(e.g. `/commit release only for PSC` -> `[PSC]`).
Available tags: `PSC`, `PCR`, `LP`, `GH`.

```
fix(cascade): remove unused search logic [PSC]
```

### Examples
```
feat(cascade): add priority permission guard
refactor(common-layer): extract shared permission hook
chore: update node dependencies
feat(admin-layer): add cascade priority page
fix: correct base api url
```

## Constraints
- Never commit `.env`, `.env.local`, or any secrets files
- No auto-push unless explicitly asked
- No `--no-verify`, `--amend` without explicit request
- No `git add -A`, `git add .`, or blanket staging — only explicitly named files you understand
- Never commit `.superpowers/**`, `docs/superpowers/**`, or agent-created scratch artifacts
- Never add `Co-Authored-By` or any Claude authorship trailer to commit messages

## Execution

User notes: $ARGUMENTS. Inspect current Git status and recent commits through tools;
shell expressions embedded in this Markdown are not executable context.

1. Inspect `git status --short`, `git diff --cached`, and `git diff` to understand the index and working tree. Inspect relevant untracked files as well; they do not appear in `git diff`.
2. If the staged diff is empty but unstaged or relevant untracked files exist, select and stage the eligible changes yourself — do not ask which files to add or stop just because nothing is staged. If there are no eligible changes, report that there is nothing to commit.
3. Before staging or committing, identify and briefly list the logical topics. Independent changes, different layers, or separately revertible fixes belong in separate commits; use one commit only when all selected changes serve one topic. Respect explicit user restrictions on the commit scope.
4. For each topic, determine `type` and the narrowest `scope`, then stage only its explicitly named files (`git add -- <file> ...`). If the index already mixes topics, separate the staging without discarding working-tree changes. Split hunks when a file contains independent topics.
5. Review `git diff --cached` and its file list before each commit; ensure only the current topic is staged and no secrets or excluded artifacts are included.
6. Generate an English commit message following the rules above. If the user notes name a whitelabel/release target, append the matching `[WL]` tag; otherwise no tag — never ask.
7. Commit each selected topic with `git commit -m "type(scope): description"`, preserving repository hooks. A contributor's configured local wrapper may execute the operation with the same staged scope, message and required checks; preserve its failure behavior and do not fall back after an error. No personal wrapper is required by the repository. Repeat for each selected topic.
8. Report the created commits and intentionally excluded changes. Do not push unless explicitly asked.
