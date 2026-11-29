---
description: Vue/Nuxt ownership, typed contracts, shared-code boundaries and financial invariants for p2p frontend changes.
alwaysApply: false
---

# P2P code rules

Apply these requirements to code within the accepted task.


## 1. Choose references from this repository

Inspect the target and its real consumers before choosing a pattern. Use available local examples for the matching responsibility:

- `lib/admin-layer/features/user-account/`: a thin component backed by typed state and API composables.
- `lib/admin-layer/features/sessions/`: list/filter orchestration in `useSessionsList.ts`, with a separate `useSessionsApi.ts`.
- `lib/admin-layer/features/history/`: an existing transaction editor with baseline/draft, fresh reads, confirmation and mutation recovery.
- `lib/admin-layer/features/change-balance/`: operation creation and paired reallocation with distinct financial lifecycles.

Use these as responsibility references, not templates to copy wholesale. Verify that each cited file exists and fits the target. An external or missing checkout is not an architectural prerequisite.

## 2. Organize by ownership and independent flows

Do not choose structure by counting modal windows. An editor and its confirmation can be two views of one action; unrelated actions can share a page.

- Keep pages thin wrappers over layer features.
- New code follows the mandatory architecture of its feature module or independently owned domain submodule: public module-owned contracts live in that module's root `types.ts`; API entrypoints live in root `useXxxApi.ts` files grouped by cohesive responsibility. Root means the owning module, not necessarily the entire feature directory. Model- or step-private types may stay beside their implementation.
- Keep a small action flat. Use existing action directories when independent add/edit actions make them useful.
- Use feature-local `model/lib` for pure validation, snapshots, transformations and complex state composables, including flows outside action directories. Extract by responsibility, not file length alone.
- A controller owns the action lifecycle and may delegate it to a typed feature composable. Do not move a tested lifecycle back into a `.vue` file just to make its handler inline.
- Keep API calls, permission decisions, recovery and action-specific state out of presentation components.
- Name a selected-row editor as an editor; use `Cell` when the component actually represents a table cell. Do not create one editor per row when the list already owns one selected action.

Large features may contain domain submodules for distinct entities or independent flows, as in `clients/ClientsContent`, `clients/TerminalsTabs`, `vendors/vendors-content`, `vendors/provider-tabs` and `orders/deals`. Preserve meaningful boundaries; do not flatten their APIs/types into feature-wide catch-all files. Multiple focused API composables may share a module root. Place genuinely shared contracts with their nearest common owner and import canonical shared DTOs rather than duplicating them. Do not create a submodule per request or call an arbitrary technical folder a domain module to evade these requirements.

Restructure existing code only when the owner explicitly requests refactoring or structural unification of that area, and only within the named scope. A request to refactor one component does not authorize restructuring the whole feature. During a bugfix, layout change or added functionality, an existing structural deviation alone is not grounds for migration: report it without opportunistic cleanup. New code follows these rules without duplicating existing contracts or creating an alternative API owner. An existing deviation is not a new standard; when structural migration is explicitly in scope, align that flow and migrate all affected consumers without obsolete compatibility paths.

## 3. Distinguish shared domain code from feature details

Before extracting or moving anything, identify its production consumers through symbol references when LSP is available.

- Feature-specific draft/baseline, filter consequences, mutation recovery and confirmation snapshots stay with the feature.
- A genuinely reused administrative contract or domain rule may live in `admin-layer/shared/lib`; it need not move into one consuming feature.
- Related reused domain components may be grouped under `admin-layer/shared/ui/<domain>/`, following existing grouped UI modules. Reuse alone does not make them cross-role `common-layer` primitives.
- Shared UI accepts renderable facts and ready messages. Do not make it know named optional fields for every consuming feature, or carry raw form snapshots that only a controller reads.
- Keep shared code independent of its consuming features. A feature must not import another page's implementation merely to reuse domain mathematics or a catalog.
- Move a common reason/status type to its actual shared owner rather than duplicating unions in one feature and using arbitrary strings in another. Preserve runtime validation and entity-specific restrictions.

Do not extract hypothetical abstractions, generic form schemas, policy engines or wrappers without a real need. Keep justified formatting and interaction state in UI; share domain decisions through small pure functions.

## 4a. Nuxt auto-imports and deployed demo mode

- Nuxt auto-imports and auto-registered components are the default in SFC code. Before adding or removing an explicit import, resolve the target app/layer and inspect its generated `.nuxt/types/imports.d.ts` and `.nuxt/types/components.d.ts`; run the native Nuxt prepare entrypoint first when those registries are stale. A layer's own registry is not the app's: modules such as `shadcn` register prefixed names in the app (`ShadcnButton`) while the layer registered the bare file name (`Button`), so a name that is only valid in layer tests is not proof it resolves in the built app.
- In Nuxt SFCs use registered Vue runtime helpers (`ref`, `watch`, `onMounted`, etc.) without explicit Vue imports by default. Keep explicit type imports, side effects, runtime values absent from the app registry, and imports in tests or standalone modules outside Nuxt compilation. A component referenced from script (`:is`, `h(...)`, `component:`) needs a real binding: import it. Do not normalize unrelated imports.
- Classify the target flow as `production-flow`, `deployed-demo`, `UI-only`, `shared-component` or `test-only` before refactoring.
- `deployed-demo` may run in a production deployment: keep the real route, UI, loading/error/empty states, accessibility and user-visible actions, while fixture data and transport may stay in memory. Do not add backend concurrency, ownership, idempotency, revision, policy or security simulation unless a named user-visible scenario requires it.
- Keep a technical identity or hash when the existing media/UI contract uses it to bind a result to its source; do not delete it merely because it resembles a backend guarantee.

## 4. Typed Vue contracts

- Use `defineProps<T>()`, typed named-tuple `defineEmits<T>()` and `import type` for compile-time-only imports.
- Use `defineModel<T>()` for a component-owned model contract where appropriate; preserve a required model versus a defaulted model deliberately.
- Use `withDefaults` only for real defaults. Type public composable contracts and ambiguous empty/null state; preserve useful inference instead of adding unrelated annotation churn.
- Prefer `unknown` in catches and existing typed error helpers. Do not add `any`, assertion casts or duplicate interfaces to evade a contract mismatch.
- Reuse canonical shared DTOs and interface types when they are the actual contract. Do not copy them into feature `types.ts` solely to avoid an import.
- Strengthen invalid-state types only when constructors and all consumers can satisfy the invariant without fabricated defaults.

## 5. API and state boundaries

API entrypoints expose typed operations and own endpoint/request/response serialization, not local form state, toasts or modal controls. A Nuxt-backed API composable captures `useNuxtApp().$api` synchronously in setup. Preserve an existing mock/session transport behind the owning module's API boundary; a consistent structure does not authorize inventing a backend or removing dependency injection. Use the existing endpoint and permission contract; do not copy a sample URL.

- Preserve HTTP methods, payload allowlists, cache/retry behavior and error propagation.
- Do not replace `$api` with `$guardedApi` mechanically. Inspect their failure and permission semantics; an `undefined` denial must not be mistaken for a successful monetary mutation.
- Keep `open`, `pending` and form state in the owning component or its feature composable, not a new Pinia store.
- Existing cross-feature stores remain valid. State that must survive remounts to prevent an unsafe mutation retry is not interchangeable with ordinary modal-local state.
- Keep one authoritative editable draft; use explicit immutable snapshots when a confirmation must bind to particular values. Reset on the existing open/revision boundary, not every prop update indiscriminately.
- Preserve stale-response generation guards, unmount handling and successful-update events for the original target. During a structural move, preserve success/error/finally guards, reset/invalidation boundaries and watcher flush. Treat a proposed race fix as a separate behavior change, not an incidental consequence of extraction.

## 6. Financial and permission invariants

Financial refactoring changes the implementation, not the rules:

- Preserve Decimal-string arithmetic, precision limits and normalization. Never use `Number(amount)` or floating-point calculations for money validation, deltas or forecasts.
- Reuse domain validators. Zero is neither globally valid nor globally invalid: retain the operation/entity rule, including terminal Shadow and its coupled USDT `0/0` pair.
- Preserve baseline compatibility for unchanged historical values; current new-input limits must not invalidate unrelated metadata or direction-only edits.
- Preserve minimal PATCH semantics: omitted means unchanged, `null` means cleared. Entity-only fields must not leak into another entity's request.
- Keep permission and domain validation at the final mutation boundary as well as UI gating. A disabled button is not authorization.
- Preserve exact permissions, fresh reads, re-confirmation after changed values/balance, pending dismissal locks and explicit acknowledgement.
- Preserve `retry: 0` and the unknown-result recovery flow for monetary mutations. A lost response is not an ordinary failed operation that can simply be retried.
- Server-side visibility, authorization and persistence remain backend responsibilities. Do not substitute client filtering, invented endpoint behavior or local state for a missing backend guarantee.

Do not merge creation, editing and paired transfers into one lifecycle just because they share amount fields.

## 7. Forms, errors and responsive presentation

For a simple nonfinancial form a computed guard may express local requirements:

```typescript
const canSubmit = computed<boolean>(() => form.value.name.trim() !== '' && !isPending.value)
```

Reuse existing domain validation for complex forms and recheck at submit. Preserve validation timing, field errors, API-message fallbacks, success events and closing/reset behavior. Release pending state in `finally` while retaining any required ambiguous-result or recovery state.

Use the existing `ResponsiveModal` contract when available. Render one form for desktop/mobile rather than copying its markup into separate Dialog/Drawer branches. Keep specialized native shells where their interaction contract genuinely differs.

Presentation components receive form/view state and emit typed changes or actions. A controller can compose the input modal, confirmation and recovery views without making them independent actions. Preserve keyboard focus, labels, Escape/outside behavior, mobile scrolling and loading/error/empty states.

Keep local option arrays in `type-options.ts` and pass them through the owning boundary where that is the established pattern. A genuinely shared catalog stays with its shared domain owner; do not duplicate it or rename unrelated constants for style.

