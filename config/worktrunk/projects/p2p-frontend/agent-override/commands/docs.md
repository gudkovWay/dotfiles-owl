---
name: docs
description: Find, create or update the requested p2p feature document in Linear through the existing MCP, preserving document identity and unrelated manual content.
argument-hint: "<topic or Linear document URL> [requested change]"
---

# Docs in Linear

`$ARGUMENTS` names a topic/document and the requested change. Use the unambiguous accepted conversation target when arguments are absent; ask only for genuinely missing scope or conflicting document identity. An explicit invocation authorizes the scoped document operation, not issue/project creation, code changes, Git delivery or unrelated documentation.

## Locate the source and document

1. Work only from the verified p2p checkout or its owned Git-linked worktree. Use the existing mounted Linear MCP connection. Never substitute a new HTTP/GraphQL/CLI client, token, auth profile or another workspace when MCP is unavailable. Report the exact missing tool/access and preserve the draft in ignored `.superpowers/`; do not claim publication.
2. Inspect only the relevant feature, shared contracts, consumers and existing source evidence. Describe actual behavior; proposed or unverified behavior must be labelled. No weekly all-branch sweep or automatic documentation task for every code edit.
3. Prefer an explicit document URL/ID, then the task/project's existing document links, then a scoped search/list in the existing team/project by topic. Read candidate bodies and associations to confirm identity: matching title alone is insufficient. Exhaust returned pagination before claiming absence. Do not run routine identity discovery if the existing cached connection identity is valid.
4. Reuse the matching document. Create one only after successful lookup establishes absence and the existing destination container is known. Never create a generic project or a mandatory technical/business pair. If duplicate candidates cannot be distinguished from available evidence, ask one concrete identity question instead of guessing.

## Make the smallest useful content change

- Read the complete current document body and available revision/updatedAt metadata before drafting. Preserve its ID, title unless renaming is requested, container, language, structure, links and unrelated human additions.
- Update only sections whose documented behavior/contracts changed. Keep meaningful examples, decisions and caveats. Do not rewrite the whole document for style, reorder unrelated content, append progress/test reports, or add a parallel changelog to simulate history.
- For a new document, choose structure from the actual subject and neighbouring docs: purpose, user flow, constraints, API/state/permission or financial contracts, and source links only where relevant. No empty template headings or invented product facts.
- Use stable repository/Linear links where available; never publish a machine-local worktree path, secret, credential, private runtime dump or agent scratch artifact as a team source link.

## Write safely through the actual MCP schema

1. Inspect the mounted document tools and their current schema. Do not assume issue-description patch syntax also exists for documents.
2. Prefer a genuine section/text patch when supported. If the tool accepts only full `content`, derive it from the latest read body with a minimal semantic diff. Full-body transport is not a whole-document rewrite, atomic patch or compare-and-set; do not call it those things.
3. Immediately before writing, re-read the document and compare relevant content/revision. If it changed, reconcile the intended edit with those current human changes; never overwrite them with a stale snapshot. Use a real revision precondition if provided. Without one, acknowledge that read-then-write cannot eliminate the final concurrency window.
4. Send the exact reviewed update to the same document ID. Preserve existing formatting and metadata. If nothing changed, do not write. Document version history belongs to Linear; do not delete/recreate a document to obtain a clean version.
5. After an update/create, read it back through MCP. Confirm the requested sections, preserved unrelated content, document ID and returned URL. Unknown write outcome requires lookup/read-back before any retry, especially after creation; never blindly repeat create or treat a timeout as proof no write happened.
6. Report the document link, sections changed and actual verification. Linear documents support version history, but do not claim a history entry or exact edit attribution was observed unless the available surface actually shows it.

## Single writer boundary

Linear is the publication target for this command. Do not create or synchronise repository `docs/**`, docmeta mappings, weekly schedules, CI jobs or a second document store unless the owner explicitly requests that separate output. Existing repository documents remain untouched by default. This command does not publish through GitLab CI, edit issues/comments, change server credentials or enable a background synchroniser.
