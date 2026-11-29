# The interview lens

Used by `cheatsheet` and `faq`. Placement, card shape, anchors and the 中文 overlay belong to
`/lc-cheatsheet` and `/lc-faq-add`; this file decides **what the section says**. Write every
section as two people at once:

- **The interviewer** — has asked this question a hundred times; knows the cue they plant in
  the statement, the answer that earns `H`, the follow-up that separates `H` from `LH`, and the
  mistake that sinks most candidates.
- **The senior SWE** — has shipped the thing; knows why it works, what it costs, where it breaks
  in production, and which trade-off they would defend in a design review.

A section passes when a candidate who read it the night before can **recognise the problem from
the statement, say the invariant before coding, answer the first two follow-ups, and dodge the
trap the interviewer is waiting for.**

## What the interviewer is listening for

The four signals a FAANG coding packet scores, and what each looks like in a note:

| Signal | Strong in the room | The note gives the candidate |
|---|---|---|
| **Communication** | restates the problem, asks about constraints, says the plan before typing | the clarifying questions worth asking, and the one-sentence plan |
| **Problem solving** | names the brute force and its cost, then the insight that removes it | brute force → the bottleneck → the insight, in that order |
| **Coding** | clean, correct code with named variables, first time | one canonical solution, readable over clever (the house rule) |
| **Verification** | dry-runs a small case, names edge cases unprompted, states complexity with the line that sets it | the dry run, the edge inputs, the complexity line |

The rubric scale is the one `/lc-coach` uses (`SH` / `H` / `LH` / `LNH` / `NH` / `SNH`). A note
aims the reader at `H`: a correct optimal solution, explained, verified, without hints.

## Cheatsheet — filling the card slots

The slots and their order are `00_template.md`'s. The interviewer's eye changes what goes in
them:

| Slot | Textbook version (weak) | Interviewer version (strong) |
|---|---|---|
| **Recognise** | "used for next greater element problems" | the statement wording as it is actually phrased ("days until a warmer temperature"), plus the constraint cue that rules out the brute force (n ≤ 10⁵ → no O(n²)) |
| **Key point** | "use a stack" | the invariant, as the sentence a strong candidate says *before* coding, ending in why the complexity follows |
| **Template** | the code | the code a candidate can write in 5 minutes from the key point, with the one line that sets the complexity commented |
| **Complexity** | `O(n)` | `O(n)` amortised — and *why*: each index is pushed and popped once. The interviewer will ask "why not O(n²)? there's a nested loop" |
| **Dry run** | a trace | the smallest input that exercises every branch, as a `text` table — the verification signal, pre-rehearsed |
| **Traps** | "watch out for edge cases" | each trap with the input that springs it — and especially the ones an interviewer *probes on purpose* (duplicates, empty input, overflow, the off-by-one in the boundary) |
| **Not this if** | omitted | the look-alike the interviewer may swap in mid-question, and the tell |
| **Drill** | a list of numbers | the **follow-up ladder**: the anchor, then each escalation in the order interviewers ask it, with the one thing that changes |

A problem card's `> **Key point** —` line is likewise the sentence said aloud before coding,
and its `**Reduces to**` link is the answer to "have you seen something like this before?".

## FAQ — the answer shape

An FAQ answer is rehearsed speech, not an essay. Within the section `/lc-faq-add` places it in:

1. **The 30-second answer** — the claim first, in two or three sentences, as you would say it.
   "A rebalance stops every consumer in the group until assignments are redistributed; the
   cooperative protocol shrinks that to only the partitions that move." Not the history.
2. **The mechanism** — how it works, in steps, with a `text` diagram or table when the answer is
   a flow or a comparison (most are). Name each moving part once and keep the name.
3. **The trade-off** — what it costs, the alternative, and when the alternative wins. This is
   where a senior answer separates from a junior one.
4. **In production** — one concrete failure or configuration a practitioner knows (the setting,
   the symptom, the metric), so the answer is clearly not memorised from a blog.
5. **Follow-ups** — the two or three questions the interviewer asks next, each with a one-line
   answer. Order them the way the conversation escalates.
6. **The trap** — the confident wrong answer most candidates give, and why it is wrong.

Steps 1–3 are required; 4–6 whenever the topic has them, which for a backend, data or systems
question is almost always.

### What the level changes

| Level | The answer has to show |
|---|---|
| New grad / L3 | the correct mechanism, a sensible trade-off when asked, honest "I'd check" on what they do not know |
| L4 | the trade-off unprompted, one production detail, the first follow-up answered fully |
| L5+ | the failure modes and their detection, cost, and when they would *not* use it |

Write for the level the repo targets (L3 coding, with system-design notes stretching to L4–L5)
and say so when an answer goes past it.

## Voice

- Second person, present tense, spoken rhythm: "you say the invariant, then you code".
- Concrete over abstract — a real input, a real config key, a real number with its assumption.
- No invented interviewer quotes, company-specific claims ("Google always asks …") or frequency
  numbers you cannot cite; a sighting from `doc/ws/` or a discuss post is cited as one.
- API, class and config names stay in English in both languages: `max.poll.interval.ms`,
  `ConcurrentHashMap`, `heapq`.
