---
name: ui-ux-pro-max
description: Search the bundled local UI/UX reference catalog when the owner requests it or the accepted UI task needs a specific supplementary reference. Not a mandatory design system or a substitute for current p2p source.
---

# UI/UX reference catalog

Use the bundled Python search and CSV data as optional research. The current owner request, explicit corrections, accepted references and project conventions take precedence over catalog suggestions. A search result does not authorize a redesign, font/dependency installation, new color palette or repository-wide rollout. Do not regenerate a design system for every UI fix.

## Paths and scope

Resolve the owned repository root first. Use `/home/q/.config/worktrunk/projects/p2p-frontend/agent-override/skills/ui-ux-pro-max/scripts/search.py` from that root. Python standard library only; do not install packages as setup. Data paths resolve relative to the script, not the caller's cwd.

For p2p Vue/Nuxt implementation, inspect `/home/q/.config/worktrunk/projects/p2p-frontend/agent-override/rules/p2p-code.md`, `/home/q/.config/worktrunk/projects/p2p-frontend/agent-override/component-map.md` and actual consumers. Choose `vue` or `nuxtjs` stack guidance as relevant, not the catalog's generic HTML/Tailwind default. Preserve the accepted UI direction, respect the environment's resource limits and verify behavior in an isolated test environment. No personal controller is required. Figma requires an explicit owner request for Figma; this catalog grants no MCP access.

## Targeted search

```bash
python3 /home/q/.config/worktrunk/projects/p2p-frontend/agent-override/skills/ui-ux-pro-max/scripts/search.py "keyboard focus dialog" --domain ux --max-results 3
python3 /home/q/.config/worktrunk/projects/p2p-frontend/agent-override/skills/ui-ux-pro-max/scripts/search.py "reactivity forms" --stack vue --max-results 3
python3 /home/q/.config/worktrunk/projects/p2p-frontend/agent-override/skills/ui-ux-pro-max/scripts/search.py "layers routing" --stack nuxtjs --json
```

Inspect `--help` for supported domains/stacks and actual options. Available data covers style, typography, colors, charts, icons, landing/product patterns, UX and framework-specific recommendations. Search only what can resolve the current question; no ritual repeated query matrix.

## Optional design proposal

Only when a design proposal is actually requested, the existing generator can produce suggestions:

```bash
python3 /home/q/.config/worktrunk/projects/p2p-frontend/agent-override/skills/ui-ux-pro-max/scripts/search.py "requested product and constraints" --design-system --format markdown
```

Generated recommendations are drafts, not project policy. Do not let their "MASTER"/"source of truth" wording override owner direction or current source. Keep unaccepted alternatives separate from the selected implementation.

Persistence is optional. Working artifacts must stay inside the owned worktree's locally ignored `.superpowers/`; never create root `design-system/`, product docs or global settings as a side effect. When persistence is explicitly useful, pass the supported output directory:

```bash
python3 /home/q/.config/worktrunk/projects/p2p-frontend/agent-override/skills/ui-ux-pro-max/scripts/search.py "requested proposal" --design-system --persist --output-dir .superpowers/ui-references --project-name p2p
```

The existing generator creates a `design-system/` subtree inside that output directory. Its console paths may be relative descriptions: inspect the actual output location before linking it. Do not commit generated research. Never infer permission to publish from a generator's output.

## Delivery boundary

Cite the specific useful catalog result and explain its relevance; do not copy a global checklist into every task. Preserve existing financial semantics, permissions, accessibility and accepted responsive behavior. Source inspection, tests/typecheck and actual render/driving are distinct evidence; a recommendation or class-name assertion proves no layout.
