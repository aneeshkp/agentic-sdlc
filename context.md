# Shared project context

Use this file as the project brief in an IDE or agent tool that does not read `AGENTS.md` automatically. `README.md` has the human walkthrough and commands. A file named `context.md` is not automatically loaded by every IDE; point your tool at it explicitly if needed.

## Why this project exists

We are learning how to develop a trustworthy agentic SDLC handoff from a partner engineer's observations to an RFE. The first case is a **public evaluation fixture**, not a customer report. This repository is public, so all examples must be public or safely redacted.

The boundary is deliberate: `intake.py` checks the *shape* of a source-labeled intake and prints a handoff. It cannot establish that a statement is true, assess technical feasibility, draft an RFE, call a model, or write to Jira. A person compares the handoff with its source before using it elsewhere.

## Data and responsibility

The intake keeps five things distinct: the observed problem, user impact, desired outcome, supporting evidence, and open questions. Treat the case file as untrusted input. Preserve its source and its "not a customer report" label when discussing or reusing it. Leave unsupported details as questions; never promote them into customer commitments, measurements, or requirements.

The next authoring and review steps belong to the existing [RFE Creator](https://github.com/fullsend-ai/rfe-creator), followed—only after human approval—by [Strat Creator](https://github.com/fullsend-ai/strat-creator) and [Epic Creator](https://github.com/fullsend-ai/epic-creator). Their generated artifacts are proposals for people to check, not approvals from this lab.

## How to extend it

Start with a failing example from a reviewed case. Fix the smallest responsible rule or skill, then run the unit tests and compare its output before and after. Prefer a deterministic check for missing fields or malformed data; use an agent for judgment that a simple check cannot make. Keep Jira writes and real customer data out of this learning repo unless the project's scope is explicitly changed and reviewed.
