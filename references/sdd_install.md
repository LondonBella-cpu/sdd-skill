# GitHub Spec Kit Setup for Codex

Read this file only when the user asks for full GitHub Spec Kit, installation help, or generated `$speckit-*` workflows.

## Lightweight SDD Does Not Require Spec Kit

For most Codex tasks, use the lightweight workflow in `SKILL.md`:

```text
idea -> spec -> tasks -> user review -> implement -> validate
```

Install Spec Kit only when the user wants durable `.speckit/` artifacts or generated Spec Kit commands/skills.

## Prerequisites

- Git
- Python 3.11+
- `uv`
- A supported AI coding agent

## Install Specify CLI

Persistent install:

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

One-time usage:

```bash
uvx --from git+https://github.com/github/spec-kit.git specify --help
```

Verify:

```bash
specify check
```

## Initialize for Codex

Existing project:

```bash
specify init --here --integration codex
```

New project:

```bash
specify init my-project --integration codex
```

Expected Codex-oriented output includes Spec Kit artifacts and generated Codex skills or commands under project agent folders such as `.agents/skills`.

## Common Commands

After initialization, use generated Spec Kit capabilities when available:

```text
$speckit-constitution
$speckit-specify
$speckit-plan
$speckit-tasks
$speckit-implement
```

Exact generated names can vary by Spec Kit version. Inspect `.agents/skills` or the initialization output if a command is not available.

## Troubleshooting

`specify: command not found`

- Run `uv tool list`.
- Ensure the `uv` tool bin directory is on `PATH`.

Generated commands are not available in Codex

- Confirm the project was initialized with `--integration codex`.
- Inspect `.agents/skills`.
- Restart or reload the agent session if needed.

Feature detection is wrong

- Work from the intended Git branch.
- If needed, set `SPECIFY_FEATURE` before running follow-up commands:

```bash
export SPECIFY_FEATURE=001-feature-name
```

Network or corporate GitHub issues

- Retry with your configured GitHub authentication.
- If your environment requires a token, follow the current GitHub Spec Kit documentation for token support.

## When To Prefer Full Spec Kit

Use full Spec Kit when:

- the change spans several days or teams
- requirements must be preserved as formal artifacts
- many features need status tracking
- you want generated implementation tasks and consistency checks

For small or exploratory changes, prefer the lightweight SDD workflow in `SKILL.md`.
