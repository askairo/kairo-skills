---
name: p-task
description: Turn concrete tasks into a complete development workflow. Use when Codex needs to execute a task, ticket, requirement link, or prototype after `p-loop`, then verify and hand it off. For pure entity table design, use `entity-design` instead.
---

# P Task

## Goal

Turn a concrete task into a local development flow that is executable, verifiable, and deliverable. This covers Zentao, Jira, GitHub issues, prototype links, internal docs, screenshots, or directly pasted task descriptions.

If the project is still in an exploratory phase, the architecture is unstable, or project-level docs are not yet organized, use `p-loop` first to establish the project documentation and architecture order, then come back here for task breakdown and implementation.

## Resolve material decisions

Check the source, repository and recorded decisions first. Proceed with clear, authorized work. If an unresolved choice changes scope, business rules, API, data handling or acceptance, explain its impact and wait for a decision before implementing or dispatching the affected work. Continue independent checks within scope. Record assumptions the user authorized. Reuse prior decisions while their scope and conditions still match.

## Local Configuration

This skill uses private local configuration to store stable paths and authentication information. Do not write this configuration into the project repository.

### Shared Configuration

`<AGENTS_HOME>` is the user-level shared Agent Skills root, fixed at `~/.agents`. All Agents read and write this one shared configuration directory; Agent-specific homes must not provide alternate copies. An explicitly supplied path is allowed only for an isolated run.

### Config Files

- Auth config: `<AGENTS_HOME>/local-config/p-task/auth-sites.yaml`
- Path config: `<AGENTS_HOME>/local-config/p-task/paths.yaml`

Recommended path config:

```yaml
version: 1

docs:
  root: <absolute-task-docs-root>
```

- `docs.root` is the root directory for task docs, for example Obsidian's `03-req`.
- This skill owns the structure under `docs.root`:
  - Project-level docs: `<docs.root>/<repo-name>/`
  - Execution plans: `<docs.root>/<repo-name>/plans/`
  - Task docs: `<docs.root>/<repo-name>/tasks/`
- If the project already has an older flat structure, keep it compatible; new projects should prefer `tasks/`.
- If nothing is configured and the user has not given a docs root, ask first, then write the local config.

## Execution Mode Before Implementation

`p-task` defines the task lifecycle; it does not decide who implements it. Before changing code, recover the applicable user instructions, repository rules, current project decisions and collaboration records.

- If the user or applicable project instructions already select coordinated delivery, use that established workflow. In a non-Bot host with an applicable `t-loop` mandate, read `t-loop` and retain the coordinator/implementer separation. In a Bot-team host, retain its native orchestration unless the user explicitly selected t-loop.
- A concrete ticket, small change, or complete task card does not cancel an established team workflow. The coordinator prepares the task and dispatches implementation rather than writing the business code itself.
- Mere historical role names, an installed skill, or a local alias mapping do not alone establish a delivery mandate. Check whether the instruction is current and covers this repository/task. Do not launch subagents without user or applicable project authorization.
- If no coordinated workflow is selected, execute through `p-task` in the current session. Missing required team capabilities are a blocker to that workflow, not permission for the coordinator to silently take over implementation.
- Record the selected mode, its instruction source, implementer, verification limits, workspace and baseline in the task doc. Reuse existing authorization and role assessments; ask only about material unresolved conflicts.

## Workflow

When this task was handed off by `p-loop`, follow its external-document recovery and return contract in [p-loop execution-loop](../p-loop/references/execution-loop.md). Do not rely on the handoff conversation as the only task context.

1. Gather task information.
   - Support task links, issue numbers, screenshots, prototypes, and natural language descriptions.
   - Extract stable facts: title, task ID, requirement ID (when present at the start of the title), source link, product area, repository, target branch.
   - Keep the source task ID separate from the requirement ID; they identify different objects, not conflicting numbers.
   - Keep commit type separate from branch prefix. Requirement-based feature branches use `feat-<requirement_id>`; branches using a source task number use `task-<task_id>`. Bug-number branches remain `fix-<bug_id>`; requirement-based performance branches may use `perf-<requirement_id>`.
   - Prefer the requirement ID at the start of the task title for a shared requirement branch. If no requirement ID is available, or the user requests a separate task branch under an existing requirement, use `task-<task_id>`, not `feat-<task_id>`. An explicit user-supplied branch name takes precedence.
   - Read [task-intake](references/task-intake.md) for extraction examples and metadata boundaries.

2. Check the requirement source.
   - Follow the user's browser and session rules when accessing an authenticated source.
   - If authentication is needed, check the local auth config first.
   - If a stable output path is needed, check the path config first.
   - If the prototype or entity design needs separate analysis, call `entity-design` first.

3. Read repository rules.
   - Start with the repo's `AGENTS.md`, `CLAUDE.md`, and root README.
   - If there are architecture, SQL, module, or process docs, read only the parts directly related to the current task.
   - Identify any repository-defined Definition of Done (DoD), completion checklist, or equivalent acceptance rules that apply to the task.
   - Reuse the project context recovered by `p-loop`. Refresh changed records and inspect only the relevant focus docs, decisions, questions, risks, plans and task history.

4. Create or select a task branch.
   - Follow [branch-prep](references/branch-prep.md) for baseline, workspace safety, branch selection and naming.

5. Resolve material decisions as above.
   - Record confirmed facts, assumptions and open questions before planning implementation.

6. Define the deliverable in the [task template](references/task-template.md).
   - Pair each observable outcome with its check and expected result. Include the behavior that must stay unchanged. Reuse the planning handoff where available.
   - Task doc names remain `<prefix>-<task_id>.md`, usually with `feat`, `fix`, or `perf` prefixes; changing the branch suffix to a requirement ID does not rename or merge task docs.
   - Prefer writing docs into `<docs.root>/<repo-name>/tasks/`; put project-level planning in `plans/`.
   - If the project uses `p-loop` hierarchy constraints, keep the 20-layer focus docs in sync, along with `30-decisions`, `31-open-questions`, and `32-risk-log`.
   - Keep `source`, `branch`, `baseline`, and `commit` in the docs aligned with the real state.

7. Implement according to the repository structure.
   - For a defect, capture the failing case before editing when feasible. If reproduction is unavailable, record the evidence and what it cannot establish.
   - Start from the existing code paths and patterns.
   - Keep layering, naming, SQL, validation, and commit conventions aligned with the repository.
   - If a recurring project convention is missing, propose adding it to the repo rules file instead of baking it into the skill itself.

8. Verify.
   - Perform the applicable repository-defined DoD or equivalent completion checks; treat them as changed-code checks, not a request for unrelated repository cleanup.
   - Replay the original case and inspect the actual output. Start with focused checks, extending to affected callers for shared contracts, controllers, workflows or persistence.
   - Record expected vs actual results per criterion. When a check fails, use the evidence to change the approach and retest. Preserve unaffected results after a course correction.
   - Finish when agreed checks pass. Respect user limits. If a dependency blocks proof, finish independent work and report the unverified behavior, blocker and recovery condition. Never count a skipped check as passed.

9. Deliver.
   - Commit or push only when the user explicitly asks for it.
   - Read the `commit` fenced block from the external task doc and use that text verbatim.
   - The message is fixed for the whole task branch. Later commits on the same branch reuse it; do not rewrite it into a finer `fix:` / `feat:` summary.
   - If the task doc has no `commit` block yet, generate it first, write it into the doc, then commit with that exact text.

10. Wrap up.
   - Recheck that the branch, task doc, and required files are all present.
   - Summarize the changes, verification results, and remaining risks.
   - If an external task or project document was used as the task source, write the execution result, observations, risks, open questions, verification evidence, writeback status, recommended next state, and recommended next step back to that document before handoff. This applies whether the task came from `p-loop` or was started directly from an external task link. Skip the writeback only when no external document exists or the user explicitly asked for analysis without modification.
   - If the result changes project scope, architecture, priority, or approval boundary, stop at `review_required` instead of silently expanding the task.
   - Use `merge-to` only for an explicitly requested merge or branch synchronization.
