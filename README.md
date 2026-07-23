# Spec-Driven Development Skill for Codex

This branch adapts the original SDD skill for Codex.

The skill helps Codex turn a rough request into a reviewed development contract:

```text
idea -> spec -> tasks -> user review -> implementation -> validation -> summary
```

## When To Use

Use this skill when you want Codex to slow down before coding and first produce:

- a concise spec
- an actionable task list
- a clear review gate before implementation

Example prompts:

```text
Use $sdd. I want to fix OCR knowledge-base retrieval auth. First output spec and tasks for review.
```

```text
Use $sdd for this existing codebase. Add a service-token check to /review/retrieve, but do not code until I approve tasks.
```

```text
Use $sdd. I have a vague feature idea: ...
```

## Lightweight Codex Workflow

By default, this skill does not require GitHub Spec Kit installation. Codex should:

1. Restate the goal.
2. Produce a spec.
3. Produce tasks.
4. Stop for user review.
5. Implement only after explicit approval.
6. Validate the change.
7. Summarize outcome and remaining risk.

This is best for small to medium changes, bug fixes, cross-service changes, and one-person development.

## Full GitHub Spec Kit Workflow

Use full Spec Kit when:

- the feature will span many days
- multiple people need durable artifacts
- you want `.speckit/` feature folders
- you want generated `$speckit-*` commands or skills

Install:

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

Initialize an existing Codex project:

```bash
specify init --here --integration codex
```

Then use the generated Spec Kit artifacts and Codex skills while preserving the review gate before implementation.

## Files

- `SKILL.md`: Codex skill entry point
- `agents/openai.yaml`: Codex UI metadata
- `references/`: Optional workflow details
- `scripts/`: Generic artifact analysis helpers

## Notes

This adaptation intentionally removes Claude-specific assumptions from the skill entry point. References may still mention Spec Kit slash commands for users running full Spec Kit in compatible agents.

Original upstream: https://github.com/SpillwaveSolutions/sdd-skill
GitHub Spec Kit: https://github.com/github/spec-kit
