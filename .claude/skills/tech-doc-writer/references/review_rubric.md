# Review rubric

Used by step 7 on your own draft and by `review` mode on someone else's doc. Review like a
senior engineer whose name is on the approval: catch the wrong number, the missing failure
mode, the box no requirement asked for. Every finding points at a line and says what to
change. You do not rewrite the doc.

## First — read it as its reader

Identify the type (`design`, `adr`, `pipeline`, `runbook`, `postmortem`, `explainer`,
`cheatsheet`, `faq`) and open its skeleton in [the doc templates](doc_templates.md) — for the
last two, the card or answer shape in [the interview lens](interview_lens.md). Read the doc once without judging, then
write its thesis in one sentence. If you cannot, that is the first finding.

## Score seven dimensions (1–5)

| Dimension | 5 looks like | 1 looks like |
|---|---|---|
| **Accuracy** | every checkable claim right; derived numbers recompute; versions and limits current | a wrong fact, an invented number, or a misdescribed mechanism a reader would act on |
| **Requirements** | numbers stated or assumptions labelled; non-goals present; every component traces to a requirement | boxes before requirements; "scalable" with no number |
| **Decisions** | each non-obvious choice names the option not taken and its flip condition | one option presented as the only one; "it depends" |
| **Depth** | the crux is named and walked through the ladder; correctness over time covered | lists components; stays at box level; happy path only |
| **Operability** | failure modes with detection; alerts with thresholds; rollout and rollback; cost | nothing on how it is run, observed or undone |
| **Clarity** | thesis up top; terms defined at first use; one idea per paragraph; diagrams labelled and consistent with prose | jargon walls; the decision buried on page three; a diagram that contradicts the text |
| **Format** | the type's required sections, in order; tagged fences; working links; no skipped heading levels | missing required sections; broken rendering |

For a `runbook`, **Operability** and **Clarity** are weighted double. For a `postmortem`,
**Accuracy** is weighted double, and any blame on a person is a blocker.

### Interview material — `cheatsheet` and `faq`

A cheatsheet section or FAQ answer is scored on **Accuracy**, **Clarity** and **Format** above,
plus three that replace Requirements, Decisions and Operability. Check them against
[the interview lens](interview_lens.md):

| Dimension | 5 looks like | 1 looks like |
|---|---|---|
| **Signal** | Recognise / the 30-second answer gives the statement cue and the claim; the key point is the invariant said before coding | a topic description; the point arrives after the code |
| **Follow-ups** | the escalation ladder in the order an interviewer asks it, each with what changes | a bare list of LC numbers, or no follow-ups at all |
| **Traps** | each trap names the input that springs it, including the ones interviewers probe on purpose; the common wrong answer is called out | "watch out for edge cases"; no wrong answer named |

The placement, card shape and translation are judged by `/lc-cheatsheet` and `/lc-faq-add`'s
own gates (`check_cheatsheet_cards.py`, `zh.js check`), not re-scored here.

**Overall** = weighted mean, one decimal. Verdict:

- **Ready** — overall ≥ 4.0 and no blocker.
- **Needs revision** — overall 3.0–3.9, or any major finding.
- **Not ready** — overall < 3.0, or any blocker.

## Severity

- **blocker** — a factual error, an invented number, a missing required section, a design with
  no rollback, a pipeline with no dedupe key, blame in a postmortem.
- **major** — a trade-off with no flip condition, an unsourced number a decision rests on, a
  failure mode the lens's table lists and the doc ignores, a diagram contradicting the text.
- **minor** — wording, an undefined term, a heading jump, a long paragraph.

## Correctness traps

Claims that sound right and are not. Flag every one a doc makes.

| Claim | Why it is wrong |
|---|---|
| "Kafka gives us exactly-once, so no dedupe needed" | exactly-once covers Kafka-to-Kafka transactions; a sink outside the transaction still needs an idempotent write or a dedupe key |
| "Checkpointed state means replays will not double count" | a checkpoint restores operator state; it is not dedupe on `event_id` at the sink |
| "Retries make it reliable" | retries without idempotency duplicate writes, and without backoff and jitter they turn a blip into a retry storm |
| "Add a cache to fix latency" | without an invalidation story and a stampede guard, it adds staleness and a thundering herd on expiry |
| "Merge the per-shard top-N lists for the global top-N" | an item ranked N+1 on every shard can be the global winner; it needs exact counts or a bounded-error sketch |
| "Backfill by rerunning the job" | a rerun reloads rows that were deleted since, unless every replay applies the delete filter |
| "Use the timestamp as the version" | clock skew and same-millisecond writes reorder updates; use a sequence or a monotonic version |
| "Multi-AZ, so it is highly available" | only if the dependencies, the quorum and the capacity headroom survive losing an AZ too |

## Output format

```markdown
## Doc review — `<file name>`

**Verdict:** Ready | Needs revision | Not ready · **Overall:** 3.8 / 5 · **Type:** design
**Thesis (as read):** <one sentence>

| Accuracy | Requirements | Decisions | Depth | Operability | Clarity | Format |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 4 | 3 | 4 | 4 | 2 | 4 | 5 |

### Findings
| # | Severity | Line | Finding | Suggested fix |
|---|---|---|---|---|
| 1 | blocker | 88 | No rollback: the migration drops `orders.status` in the same deploy | Expand-contract: add the new column, dual-write, backfill, switch reads, drop later |

### Verified claims
- ✅ L42 — <claim> — <source>
- ❓ L97 — <claim> — could not confirm

### What works
- <one to three specific strengths, so the author knows what to keep>
```

Keep the findings table to the 15 most important, ranked by severity then line.
