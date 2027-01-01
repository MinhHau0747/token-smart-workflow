---
name: token-smart-workflow
description: Use for coding tasks when the user asks to reduce token or context usage, adopt Eco/Balanced/Full workflows, or set up project context, handoff and targeted verification. Supports Vietnamese requests such as "tiết kiệm token" and "tối ưu ngữ cảnh".
---

# Token Smart Workflow

Use the user's language and the project's own commands. Preserve required checks, permissions and existing edits. Do not report estimated token savings as measured results.

## Choose effort per task

Default to **Balanced**. Reassess when dependencies or risk change. Respect an explicit mode while keeping necessary verification.

- **Eco** for isolated edits or questions. Inspect the relevant lines, check the changed behavior or links, and answer briefly. Skip ceremonial planning.
- **Balanced** for ordinary features. Trace entry point → owner → affected consumers. Verify the happy path, a boundary and a likely regression. Group related edits into one build where practical.
- **Full** for authentication, permissions, migrations, concurrency, shared protocols, hard failures or releases. Check cross-module contracts, negative paths, persistence and integration. Benchmark affected hot paths or requested targets. Expand evidence progressively, even in Full.

These modes control effort. Only select a different model when permitted and supported. If delegation is authorized, match routine work to a capable lightweight model and reserve difficult design and final integration review for a stronger one.

## Spend context on evidence

1. Read applicable instructions and reuse fresh context. Consult a short project index, then only relevant module notes. Read handoff state when resuming. Check current source if notes could be stale.
2. Establish the existing change set before editing. Use scoped Git status, diffs and untracked paths, or record a small path and fingerprint list for relevant files without Git. Keep pre-existing changes separate.
3. Prefer narrow symbol searches and bounded excerpts. Avoid generated bundles, dependencies, caches, binaries and duplicate history unless directly relevant. Never index credentials, personal data or raw sensitive logs.
4. When available, use Context Mode for large outputs. Use ctx_execute to compute a short answer at source, ctx_batch for related queries and ctx_search for already indexed evidence. Recheck after changes. Otherwise use native filters, line ranges and counts. Keep exit status visible.
5. For visual issues inspect a thumbnail first, then original-resolution crops of the failing area. Reuse source assets and rerender only affected variants. Skip screenshots when other evidence suffices.
6. Select tests by changed behavior and risk. Read [the optional setup guide](references/project-setup.md) only for project integration or test tooling. Check exit codes, skipped tests and meaningful assertions. On failure expand the smallest useful trace. Never treat missing tests as success.
7. Finish with the outcome, verification and remaining uncertainty. Update durable notes only when facts change. If history is unwieldy, prepare a short handoff at a natural boundary instead of interrupting work.

Do not add scaffolding for a one-off request. When asked to make the workflow persistent, merge the relevant parts of the setup guide into existing project instructions without replacing them.
