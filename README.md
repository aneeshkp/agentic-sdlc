# Agentic SDLC intake lab

This project teaches one part of an **agentic software development life cycle (SDLC)**: turning a reported user problem into a source-backed request that engineering can refine. The goal is to learn the handoffs and quality checks, not to build another ticket-writing agent.

> **Explain it in 30 seconds:** A partner engineer brings back a user problem and supporting evidence. A small program checks that the intake has the information needed for a handoff. A person verifies the facts; an existing AI-assisted tool can then draft and review an RFE. Engineers later decide on the technical strategy and implementation epics. The AI proposes work; people remain responsible for what gets accepted.

## What runs today

```text
Fictional training scenario (JSON)
  → intake.py: check required fields (Python, no AI)
  → source-labeled text handoff (stdout)
  → human compares it with the original source
```

The example is an [invented Pending-model scenario](cases/pending-model-scenario.md): a model deployment appears Pending in a dashboard, but the user cannot tell whether to wait or ask for help. **It is not a customer report or a claim about any product's current behavior.**

| Piece | Technology | Job |
|---|---|---|
| `cases/pending-model.json` | JSON | Holds the scenario's problem, impact, desired outcome, source, evidence, and open questions separately. This is our lab format, not a Jira schema. |
| `cases/pending-model-scenario.md` | Markdown | The source text for the invented exercise; keeps the example self-contained. |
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

The second command prints the source, observation, impact, desired outcome, evidence, and unanswered questions. If a required field is empty, it prints an error and exits without a handoff. Compare its output with the [scenario](cases/pending-model-scenario.md): which details come from that text, and which would you still need to ask a customer or engineer?

## Where the agents fit next

The following steps are **conceptual**; this lab does not run them yet:

```text
Checked handoff
  → RFE Creator: draft and review the WHAT and WHY
  → human review: confirm customer need and acceptance criteria
  → Strat Creator: propose and review the architectural HOW
  → human engineering sign-off
  → Epic Creator: propose implementation and investigation epics
```

- [RFE Creator](https://github.com/fullsend-ai/rfe-creator) drafts and reviews what a user needs and why. A person must check that the draft did not invent a customer, measurement, release commitment, or solution.
- [Strat Creator](https://github.com/fullsend-ai/strat-creator) proposes the architectural approach to an approved RFE, with human engineering sign-off.
- [Epic Creator](https://github.com/fullsend-ai/epic-creator) proposes implementation and investigation epics from a signed-off strategy.

Our next exercise is to take the **human-checked** output from `intake.py` into RFE Creator in a separate checkout, inspect its draft and review, and record one specific mistake or missing question. Only then should we change an instruction or check and compare before and after.

## Boundaries

Keep real customer data and credentials out of this **public** repository. The validator checks structure, **not truth or technical feasibility**; a human must compare claims with their source. Nothing here submits to Jira. We will use dry-run or local review before considering any write integration.
