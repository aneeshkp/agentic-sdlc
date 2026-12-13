# Agentic SDLC intake lab

This project teaches one part of an **agentic software development life cycle (SDLC)**: turning a reported user problem into a source-backed request that engineering can refine. The goal is to learn the handoffs and quality checks, not to build another ticket-writing agent.

> **Explain it in 30 seconds:** A partner engineer brings back a user problem and supporting evidence. A small program checks that the intake has the information needed for a handoff. A person verifies the facts; an existing AI-assisted tool can then draft and review an RFE. Engineers later decide on the technical strategy and implementation epics. The AI proposes work; people remain responsible for what gets accepted.

## What runs today

```text
Public training fixture (JSON)
  → intake.py: check required fields (Python, no AI)
  → source-labeled text handoff (stdout)
  → human compares it with the original source
```

The example comes from a [public Epic Creator evaluation fixture](https://github.com/fullsend-ai/epic-creator/blob/main/eval/cases/case-001-simple-two-component/artifacts/strat-tasks/RHAISTRAT-9001.md): a model deployment appears Pending in the OpenShift AI Dashboard, but the user cannot see why without leaving the Dashboard. **This is a training fixture, not a real customer report.**

| Piece | Technology | Job |
|---|---|---|
| `cases/pending-model.json` | JSON | Holds the reported problem, impact, desired outcome, source, evidence, and open questions separately. This is our lab format, not a Jira schema. |
| `intake.py` | Python standard library (`json`, `pathlib`) | Refuses missing or empty required fields, then prints a handoff. It does not establish whether a claim is true. |
| `tests/test_intake.py` | Python `unittest` | Checks that the example produces a labeled handoff and that an intake without evidence is rejected. |
| `AGENTS.md` | Markdown | Tool-agnostic entry point for coding agents; points to the shared project brief when relevant. |
| `context.md` | Markdown | Shared project purpose, evidence boundaries, and extension rules. Point an IDE or agent at it if it does not load `AGENTS.md`. |
| Git | Version control | Lets us review changes to the intake rules and examples before using them. |

There is **no AI call, Jira connection, deployment, database, or credential** in this first exercise.

## Try the example

From the repo root, with Python 3:

```bash
python3 -m unittest discover -s tests -v
python3 intake.py cases/pending-model.json
```

The second command prints the source, observation, impact, desired outcome, evidence, and unanswered questions. If a required field is empty, it prints an error and exits without a handoff. Compare its output with the [original fixture](https://github.com/fullsend-ai/epic-creator/blob/main/eval/cases/case-001-simple-two-component/artifacts/strat-tasks/RHAISTRAT-9001.md): which details come from the source, and which would you still need to ask a customer or engineer?

## Where the agents fit next

The following steps use **existing tools in separate repositories**; this lab does not run them yet:

```text
Checked handoff
  → RFE Creator: draft and review the WHAT and WHY
  → human review: confirm customer need and acceptance criteria
  → Strat Creator: propose and review the architectural HOW
  → human engineering sign-off
  → Epic Creator: propose implementation and investigation epics
```

- [RFE Creator](https://github.com/fullsend-ai/rfe-creator) uses skills such as `rfe-create` and `rfe-review` to produce and assess a request. We should not let a draft invent a customer, measurement, release commitment, or solution.
- [Strat Creator](https://github.com/fullsend-ai/strat-creator) refines an approved RFE using architecture context; a staff engineer or architect signs off on the strategy.
- [Epic Creator](https://github.com/fullsend-ai/epic-creator) breaks a signed-off strategy into a reviewed proposal of dependent epics. The owning engineering team checks that breakdown.

Our next exercise is to take the **human-checked** output from `intake.py` into RFE Creator in a separate checkout, inspect its draft and review, and record one specific mistake or missing question. Only then should we change an instruction or check and compare before and after.

## Boundaries

Keep real customer data and credentials out of this **public** repository. The validator checks structure, **not truth or technical feasibility**; a human must compare claims with their source. Nothing here submits to Jira. We will use dry-run or local review before considering any write integration.
