---
name: refactor
description: Review and refactor an accepted p2p feature with repository-local ownership rules and preserved product contracts.
---

# Refactor

Target: `$ARGUMENTS` or the accepted target; ask only if ambiguous. Use this procedure only for explicitly requested refactoring and honor explicit file/scope restrictions.

1. Read `/home/q/.config/worktrunk/projects/p2p-frontend/agent-override/rules/p2p-code.md` and the owner requests/corrections. State the requested destination, permitted changes and behavior to preserve.
1a. Classify the flow (`production-flow`, `deployed-demo`, `UI-only`, `shared-component` or `test-only`) and resolve the target Nuxt app/layer. For SFC cleanup, inspect the generated auto-import/component registries before changing imports.
1b. Record a short user-visible behavior inventory before source cleanup: loading component, empty/error states, routes/query/hash, buttons/props/icons, modal behavior, pagination and desktop/mobile differences. Each item must be preserved, intentionally changed, or left explicitly unverified.

2. Inspect current edits. Trace view → controller/model → API, shared owners and actual consumers. Use LSP references/import-aware moves when a server is available.
3. Compare relevant repository analogs. Choose preserve-reference, adopt-new-flow or keep-local with reasons grounded in the task. These directions do not exempt an authorized structural migration from the coding rules.
   Compare mechanisms, not only whole components: for an editor inspect viewport/projection, gesture ownership and raster export separately. Reuse proven common mechanics without importing another feature's product lifecycle.
4. Record owning modules, responsibility/file mapping, preservation invariants and finite verification selection. Distinguish compliant code, in-scope deviations to correct and out-of-scope deviations to report.
5. Implement the accepted changes and migrate affected callers, types, fixtures and exports. Preserve unknown owner edits and remove obsolete compatibility paths.
6. Reuse existing characterization coverage; add/update a native behavioral regression for a named changed contract or uncovered failure. Verify coverage of the lifecycle actually moved: a composable test does not cover action, dismissal or request state left in a Vue component. Use the existing mounted-component test home when that boundary is affected.
7. Use `wt test -- <layer> <repo-relative files...>` and `wt typecheck -- <app>` from the target worktree. Form tests select the classic or exchange leaf by the file's owning skin. Run both affected app typechecks for shared form behavior. Server CI does not dictate the finite local test list.
8. After source-changing hooks, rerun checks whose inputs changed, then exercise required UI scenarios in an isolated environment. Respect assigned write/check ownership in delegated work. Tests/typecheck do not prove rendering, focus, persistence or design fidelity; unavailable stages stay unverified.
9. Report changes, rule applicability, exercised checks and blockers. Preserve hooks, resource limits, CI gates and separately authorized delivery scope. Do not introduce a second review cycle for each atomic commit.
