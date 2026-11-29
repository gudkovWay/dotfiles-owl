# Component and flow navigation

Use this map to locate unfamiliar source, then inspect current owners and consumers. Entries are navigation, not mandatory visual standards. Update changed paths/responsibilities without enumerating every file.

## Entry points and ownership

| Area | Start here | What to trace next |
| --- | --- | --- |
| Branded applications | `apps/*/nuxt.config.ts`, `apps/*/src/` | Actual layer extensions, aliases, plugins and role routes |
| Role behavior | `lib/admin-layer/`, `lib/merchant-layer/`, `lib/provider-layer/`, `lib/form-layer/` | Page → feature → state/model → API; do not assume every role has identical semantics |
| Cross-role components | `lib/common-layer/shared/custom-components/` | Public props/events, adapters and production consumers |
| Low-level controls | `lib/common-layer/shared/Shadcn/` | Underlying primitive behavior and wrappers; not automatic redesign targets |
| Shared helpers/contracts | `lib/common-layer/shared/helpers/`, `lib/common-layer/shared/entities/interfaces/` | Existing validation, formatting and DTO ownership |
| Role-specific shared code | `lib/admin-layer/shared/` | Domain consumers before moving code into common-layer |

Module-level architecture is defined in `rules/p2p-code.md`.

| Large feature | Existing module boundaries | Ownership to preserve |
| --- | --- | --- |
| `lib/admin-layer/features/clients/` | `ClientsContent/useClientsApi.ts`; `TerminalsTabs/types.ts` and `useTerminalTabsApi.ts`; separate `useTerminalCreationApi.ts` | Client-screen, terminal-tab and creation flows; do not combine them into one client API/types file |
| `lib/admin-layer/features/vendors/` | `vendors-content/` and `provider-tabs/`, each with local `types.ts` and an API composable | Vendor listing versus provider settings; inspect real consumers before sharing contracts |
| `lib/admin-layer/features/orders/` | `deals/`, `appeals/`, `fee-correction/`; root `types.ts` contains the page-tab contract | Module-specific request/data contracts versus the orders-page shell; not a requirement to rename all existing API files |
| `lib/admin-layer/features/support/` | Public `types.ts`, `type-options.ts`, `useSupportApi.ts` and `useAppealWorkspaceApi.ts`; session/domain/navigation under `model/lib/`; composed screens under `ui/` | Appeals entry and exact file/version/back navigation; materials and manual review with session-scoped review baselines and same-key action recovery. No correspondence tab/composer. `media/photo/` and `media/video/` own separate lifecycle controllers and engines; `mocks/` owns simulation, not financial writes. Keep transaction ledger/timers in `createSupportMock`, pure list projection in `querySupportDemoAppeals`. |

## Common control investigations

| Question | Source location | Boundary to inspect |
| --- | --- | --- |
| Responsive modal lifecycle | `lib/common-layer/shared/custom-components/ResponsiveModal/` | Dialog/Drawer selection, open state, focus and dismissal; compare real consumers |
| Tabs and panels | `lib/common-layer/shared/custom-components/Tabs/` | Page navigation, segmented selection and actual tab panels have different routing, keyboard and ARIA contracts; verify before substitution |
| Unsaved changes | `lib/common-layer/shared/features/unsaved-changes/` | Editable baseline/draft, modal dismissal and route guards; preserve pending/unknown-result handling and focus integration |
| Select/combobox trigger | `lib/common-layer/shared/custom-components/Comboboxes/ChoiceTrigger.vue`, sibling comboboxes and `custom-components/Select/` | Trigger field, label/value and options interaction; do not infer container styling from its name |
| Input presentation | `lib/common-layer/shared/custom-components/Input/`, `lib/common-layer/shared/Shadcn/input/` | Wrapper versus primitive, model conversion, disabled/error states |
| Tables and cells | `lib/common-layer/shared/custom-components/Table/`, `custom-components/table-columns/`, `custom-components/MobileTable/` | Column definitions, cell contents/actions and mobile detail composition, not only table wrapper |
| Copy/identifier values | `lib/common-layer/shared/custom-components/Copy/`, `custom-components/Uuid/` | Display versus complete copied value, tooltip and event propagation |
| Cascade numeric fields | `lib/admin-layer/features/clients/TerminalsTabs/model/ui/CascadeNumberField.vue` | Numeric model, reset, label association and suffix; feature-local, not a global field standard |

## Existing flow examples

These are starting points for matching responsibilities, not templates to transplant:

- `lib/admin-layer/features/sessions/useSessionsList.ts` and `useSessionsApi.ts`: list/filter orchestration versus API operations.
- `lib/admin-layer/features/history/`: transaction display/editing with local model code; inspect exact baseline/draft, confirmation and recovery consumers.
- `lib/admin-layer/features/change-balance/`: creation and paired reallocation with distinct monetary lifecycles. Similar amount fields do not make operations interchangeable.
- `lib/admin-layer/features/user-account/`: component/state/API ownership examples. Confirm the relevant files and behavior before citing them.

## Native verification entry points

Root `package.json` defines finite `test:common`, `test:admin`, `test:merchant`, `test:provider` and separate `test:form:classic`/`test:form:exchange` scripts. Layer `vitest*.config.mts` and setup files define their real environment. Inspect `.gitlab-ci.yml` and `scripts/typecheck-app.sh` for affected complete typecheck projects; Exchange Form's app name is `exchange-form`, not `payscrow-exchange-form`.
