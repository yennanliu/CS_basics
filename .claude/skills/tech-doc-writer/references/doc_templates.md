# Doc templates

One skeleton per doc type. `cheatsheet` and `faq` have none here: their shape is
`doc/cheatsheet/00_template.md`'s cards and `/lc-faq-add`'s numbered sections, filled from
[the interview lens](interview_lens.md). Keep the **required** sections in this order; an *optional* one is
dropped rather than padded. Every doc opens the same way:

```markdown
# <Name a reader would recognise>

> **TL;DR** — <the thesis in one or two sentences: what, and why this over the alternative>.
> **Status**: draft | in review | accepted | superseded by <link> · **Owner**: <team or role> · **Updated**: <YYYY-MM-DD>
```

The TL;DR is the thesis, not a table of contents. A reader who stops there should still know
the decision.

## `design` — design doc / RFC

| # | Section | Required | What it holds |
|---|---|---|---|
| 1 | Context | ✔ | the problem today, with evidence (an incident, a metric, a cost); why now |
| 2 | Goals and non-goals | ✔ | goals measurable; non-goals that someone would otherwise assume are in scope |
| 3 | Requirements | ✔ | functional, then the numbers: scale, latency or freshness, consistency, availability, budget. Assumptions labelled |
| 4 | Estimates | *optional* | back-of-envelope math, each result tied to a decision it drives |
| 5 | Proposal | ✔ | the architecture diagram, the data model, the API or interface, the key flow as a sequence |
| 6 | Deep dive | ✔ | the one or two hard parts — the crux — walked through the explanation ladder |
| 7 | Alternatives considered | ✔ | each: what it is, why it lost here, its flip condition |
| 8 | Failure modes | ✔ | trigger → impact → detection → mitigation, per row |
| 9 | Operations | ✔ | SLOs, dashboards, alerts with thresholds, capacity and cost |
| 10 | Rollout and rollback | ✔ | flag / canary / percentages, migration or backfill, the rollback trigger and steps |
| 11 | Security and privacy | *optional* | authn/z, PII, retention, audit — required when user data is touched |
| 12 | Open questions | ✔ | each with an owner or a date |

## `adr` — architecture decision record

Short — one screen to two. It records a decision so nobody re-litigates it without new facts.

| # | Section | Required | What it holds |
|---|---|---|---|
| 1 | Context | ✔ | the forces: requirements, constraints, what is already in place |
| 2 | Options | ✔ | two to four, each one line; a criteria table when three or more criteria matter |
| 3 | Decision | ✔ | "We will …", in one sentence |
| 4 | Consequences | ✔ | what gets easier, what gets harder, what we now owe (migration, a skill, a cost) |
| 5 | Revisit when | ✔ | the concrete flip conditions — a scale, a cost, a feature — that reopen this |

## `pipeline` — data pipeline spec

| # | Section | Required | What it holds |
|---|---|---|---|
| 1 | Purpose and consumers | ✔ | who reads the output and the decision it feeds |
| 2 | Sources and contracts | ✔ | each source: owner, schema, delivery (CDC, batch file, events), keys, how schema changes are announced |
| 3 | SLAs | ✔ | freshness, completeness, correctness bar; what happens when one is missed |
| 4 | Flow | ✔ | the diagram: source → landing / bronze → cleaned / silver → serving / gold, with volumes on the edges |
| 5 | Semantics | ✔ | delivery guarantee, the **dedupe key**, event time vs processing time, the watermark and what late data does |
| 6 | Idempotency and backfill | ✔ | why a rerun of any partition is safe; how a backfill runs without restoring deleted rows or double counting |
| 7 | Data quality | ✔ | each check with a threshold and an action: row counts, null rates, uniqueness, reconciliation against source |
| 8 | Schema evolution | ✔ | additive vs breaking changes and who must sign off |
| 9 | Lineage, ownership, retention | ✔ | owning team, on-call, retention and deletion (GDPR/CCPA) per layer |
| 10 | Operations and cost | ✔ | orchestration, alerts, the cost per day and what drives it |
| 11 | Alternatives considered | *optional* | batch vs streaming, CDC vs query-based, and their flip conditions |

## `runbook` — on-call runbook

Written for someone tired who has never seen this service. Commands are copy-pasteable;
every step says what a good and a bad result look like.

| # | Section | Required | What it holds |
|---|---|---|---|
| 1 | Alert | ✔ | the alert name, the query and threshold that fire it, and the user impact in one line |
| 2 | Triage | ✔ | a decision tree: check → expected → if not, go to step N |
| 3 | Mitigate | ✔ | the fastest safe action first (roll back, fail over, shed load, scale), each with its command |
| 4 | Verify recovery | ✔ | the metric that says it worked and how long to watch it |
| 5 | Escalate | ✔ | when, and to whom (a role or rotation, never a person's name) |
| 6 | Background | *optional* | the architecture in one diagram and the dependencies |

## `postmortem` — blameless incident review

| # | Section | Required | What it holds |
|---|---|---|---|
| 1 | Summary | ✔ | what broke, for whom, for how long, in three sentences |
| 2 | Impact | ✔ | users, requests or rows affected, SLO budget burned, money — measured, or labelled estimate |
| 3 | Timeline | ✔ | UTC timestamps: trigger, detection, each action, mitigation, resolution. Time-to-detect and time-to-mitigate stated |
| 4 | Root cause | ✔ | the chain of causes to a system condition (5 whys); the trigger is not the root cause |
| 5 | What went well / what went badly / where we got lucky | ✔ | concrete, about systems and process |
| 6 | Action items | ✔ | each: prevent / detect / mitigate, an owner (team or role), a due date, a ticket |

## `explainer` — technical deep dive

The house skeleton for "how does X really work".

| # | Section | Required | What it holds |
|---|---|---|---|
| 1 | Hook | ✔ | what most people believe or do, against what is actually true — or a concrete incident |
| 2 | Why it is hard | ✔ | the tension the rest of the doc resolves |
| 3 | Core concepts | ✔ | one `##` each, every one walked through the ladder: intuition → mechanism → example → numbers → limits |
| 4 | Design decisions | ✔ | the non-obvious choices the technology makes, with what they cost |
| 5 | In practice | ✔ | failure modes as symptom → diagnosis (the metric, log or trace) → fix; configuration that matters |
| 6 | When not to use it | ✔ | the condition, and what to use instead |
| 7 | Summary | ✔ | the thesis restated as 3–5 bullets a reader could act on, then related reading |
