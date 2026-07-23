---
name: sdd
description: Lightweight Spec-Driven Development workflow for Codex. Use when the user mentions SDD, Spec-Driven Development, Spec Kit, specs, requirements, planning, task review, "先输出 spec/tasks", or asks Codex to turn a rough feature idea into a spec, plan, and task list before implementation. Enforce a review gate: produce spec and tasks first, wait for explicit user approval, then implement.
---

# Spec-Driven Development for Codex

Use this skill to turn rough intent into a reviewed implementation contract before editing code.

## Core Rule

Do not implement immediately unless the user explicitly asks to skip SDD. First produce:

1. Spec
2. Tasks
3. Review gate

Proceed to implementation only after the user explicitly approves the tasks, for example "确认", "task 没问题", "开始实现", or equivalent.

## Default Lightweight Workflow

Use this workflow for existing Codex projects unless the user asks for full GitHub Spec Kit.

1. Intake
   - Restate the user's goal in one sentence.
   - Identify affected repos, services, files, interfaces, data schemas, and external systems.
   - Call out assumptions and open questions only when they materially affect safety.

2. Spec
   - Write a concise spec with these sections:
     - Goal
     - Non-goals
     - Current behavior or problem
     - Proposed behavior
     - Inputs and outputs
     - Rules and edge cases
     - Security, data, and operational constraints
     - Acceptance criteria

3. Tasks
   - Produce checkable tasks.
   - Keep tasks reviewable by a human.
   - Include validation tasks.
   - Mark cross-repo or cross-service dependencies clearly.

4. Review Gate
   - Stop after spec/tasks.
   - Ask the user to confirm or revise.
   - Do not edit files, run migrations, push commits, or call destructive commands before approval.

5. Implement
   - After approval, follow the approved task order.
   - Update task status as work progresses.
   - Keep code changes scoped to the spec.
   - If implementation reveals a spec problem, pause and propose the spec change before continuing.

6. Validate
   - Run the relevant tests, linters, type checks, or targeted compile checks.
   - If validation cannot run, state exactly why and what remains unverified.

7. Closeout
   - Summarize what changed, what was validated, and any residual risk.
   - Include artifact or branch links when applicable.

## Full Spec Kit Mode

Use full GitHub Spec Kit only when the user asks for it, when a feature will span many days, or when a team needs durable artifacts.

Read `references/sdd_install.md` before giving installation or initialization commands. Prefer Codex integration examples such as:

```bash
specify init --here --integration codex
```

When full Spec Kit is active, use the generated `$speckit-*` skills or commands where available, and still preserve the review gate before implementation.

## Output Templates

### Spec Template

```md
# Spec: <feature-name>

## Goal
<what we are trying to accomplish>

## Non-goals
<what this change explicitly will not do>

## Current Problem
<current behavior, bug, or gap>

## Proposed Behavior
<target behavior in plain language>

## Inputs and Outputs
<APIs, events, files, schemas, commands, UI states>

## Rules and Edge Cases
<ordering, fallback, error behavior, security, permissions>

## Acceptance Criteria
- [ ] <observable outcome>
- [ ] <testable behavior>
- [ ] <no-regression condition>
```

### Tasks Template

```md
# Tasks

- [ ] T1: <inspect or prepare>
- [ ] T2: <implement smallest coherent change>
- [ ] T3: <update tests or fixtures>
- [ ] T4: <update docs/config/examples>
- [ ] T5: <run validation>
```

## Status Tracking

Use these statuses when tracking a feature:

- Specifying: spec in progress
- Tasked: tasks ready for review
- Approved: user approved tasks
- Implementing: code changes in progress
- Validating: checks in progress
- Complete: accepted and summarized

Keep status updates short and practical.

## References

- Read `references/brownfield.md` for existing-codebase workflows.
- Read `references/greenfield.md` for new-project workflows.
- Read `references/feature_management.md` when the user asks to add, reorder, remove, or inspect feature status.
- Read `references/sdd_install.md` when the user asks to install or use GitHub Spec Kit.
