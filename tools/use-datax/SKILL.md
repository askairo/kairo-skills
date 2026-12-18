---
name: use-datax
description: Generate, validate, and run DataX sync jobs for MySQL table transfers. Use when the user needs to move one or more tables between environments, prepare explicit-column DataX JSON, read runtime DB settings from the shared .agents/local-config directory, or troubleshoot a DataX sync run.
---

# Use DataX

## Overview

Use this skill to prepare and execute DataX syncs for project databases. It covers runtime config resolution, template-driven job generation, overwrite safety, execution, and fast failure reporting.

## Configuration

Read runtime settings from the user's `.agents/local-config` directory.

Only these values are externalized:

- `config_dir`: directory that contains environment database config files
- `datax_home`: DataX installation root
- `job_dir`: directory for generated executable DataX JSON

Do not hardcode source/target environments, tables, columns, or date ranges in the skill.
Derive JDBC settings from the env config files under `config_dir`.
Treat any project-provided DataX JSON template as a structure reference only; when documenting or reproducing it, replace real credentials, hosts, and database names with placeholders.

## Template First

When the project already contains a DataX JSON template, use it as the primary shape reference.

Prefer these adjustments over inventing a new layout:

- preserve the job nesting and only the writer behavior authorized for this target
- keep explicit column order aligned between reader and writer
- preserve project-specific JDBC option baselines
- keep file naming and output location driven by configuration

Do not copy real connection values into skill text or examples.

## Workflow

1. Resolve the source, target, tables, filter and requested write mode from the request and configured context. Clarify unresolved choices that affect data scope. Generation or validation alone grants no execution permission.
2. Resolve JDBC settings from `config_dir`.
3. Generate DataX JSON into `job_dir` with explicit columns by default.
4. Inspect inherited `preSql`, `postSql` and writer mode. Remove destructive template actions outside the authorized scope. A date range or filter never implies permission to truncate the whole target. Require explicit full-table replacement authorization and a recovery plan before clearing data.
5. Validate JSON, actual source and target identities, column order/types, filters and write effects. Check the source selection before clearing any target, including whether an empty result is intended.
6. For an authorized run, record a scoped baseline and execute from `datax_home`. Reconcile read, written and rejected counts with target keys or aggregates for the same scope. Account for existing rows and upserts.
7. On error or mismatch, stop further writes. Report the affected tables, confirmed changes and gaps. Inspect partial writes before resuming to avoid duplicate inserts or repeated truncation.

## Rules

- Prefer explicit column lists for nontrivial tables.
- Use full overwrite only when the user confirms the target table should be cleared.
- Fail fast if the generated JSON points at the wrong environment.
- Keep generated job files under the configured `job_dir`, not inside the skill.
- When a project already has local DataX examples, align the generated jobs with those conventions instead of inventing new ones.

## References

- See [references/config.md](references/config.md) for the external config boundary used by this skill.
