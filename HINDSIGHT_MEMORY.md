# How Hindsight Memory Drives Canon Guardian

This document explains specifically how persistent memory — not just an LLM call — produces Canon Guardian's core value. Every claim below is backed by an actual test run, not a hypothetical.

## The Core Claim

Without memory, a pitch-review agent can only check a new idea against general storytelling rules. With memory, it can check a new idea against the *specific, accumulated history* of a specific universe and a specific director. That difference is not cosmetic — in our own testing, it was the difference between a correct answer and a factually wrong one.

## What Gets Retained

Two distinct kinds of facts are written into each memory bank:

1. **World facts** — objective canon: character introductions, character deaths, magic rules, and timeline markers. Example: *"Lyra Voss dies sealing a magical rift at the end of 'The Fifth Age: Requiem.' Her death is permanent canon."*
2. **Experience facts** — the agent's own history of decisions: which director pitched what, what conflicts were flagged, what note they received, and what the final decision was. Example: *"Director Meera Iyer pitched a story where Osric Bellweather returns from death. She received the note: clarify how this doesn't violate permanent-death canon."*

Notably, Hindsight auto-split that second example into three linked sub-facts (the pitch, the note received, the revision outcome) without any manual structuring on our part — confirming Retain is doing real entity/event extraction, not flat storage.

## What Gets Recalled

Every incoming pitch triggers two parallel recall queries: one against the pitch's content (to surface relevant canon), and one scoped to the submitting director's name (to surface their personal history, even when the current pitch's wording doesn't overlap with their past pitch). This dual-recall is what let the system correctly surface Director Meera Iyer's prior, near-identical resurrection pitch on a *different* test pitch that shared no wording with the original — proof the recall is entity-based, not keyword-matching.

## What Reflect Adds

After every third recorded decision, the bank runs a `reflect()` call guided by its mission and two directives (permanent deaths cannot be reversed without an established mechanism; magic can never be cost-free). Rather than returning a list of past decisions, it returned a genuinely consolidated observation: a synthesized statement that pitches involving cost-free magic or unresolved character deaths consistently require revision in this universe. That is the system forming a standing belief across multiple directors' decisions — not recalling a fact, but noticing a pattern in its own history.

## The Controlled Comparison

To isolate memory's actual contribution, we ran the identical pitch — a resurrection using cost-free magic, submitted by a director with real prior history on this exact topic — against two banks with identical mission, directives, and model, differing only in whether memory had been seeded:

| | Empty bank | Seeded bank |
|---|---|---|
| Magic-cost conflict | Caught (generic, directive text only) | Caught, cited to the specific film that established the rule |
| Character-death conflict | **Missed entirely** — the model was not aware the character had died | Caught, cited to the specific film and scene |
| Director history | None | Surfaced the director's near-identical past pitch and the note they received |
| Recommendation | Generic, under-informed | Revise, with specific, citable reasoning |

The empty-bank run did not just produce a weaker answer — it produced an incorrect one, asserting a character was available for a story beat when she was, in fact, established as permanently dead three films earlier. This is the clearest evidence that memory is not a peripheral feature of Canon Guardian; it is the mechanism that makes the agent's output correct rather than merely plausible.

## Summary

| Hindsight operation | Role in Canon Guardian |
|---|---|
| Retain | Builds the canon (world facts) and the decision history (experience facts) as they happen |
| Recall | Surfaces both relevant canon and director-specific history for every new pitch |
| Reflect | Consolidates accumulated decisions into standing patterns that inform future analysis |

Each operation is load-bearing: removing any one of them collapses the system back into a generic, memoryless script-coverage tool — which is precisely the category of product Canon Guardian is built to outperform.