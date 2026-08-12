# Canon Guardian

**A memory-native continuity agent for shared cinematic universes, built on Hindsight.**

> Every script coverage tool forgets your universe the moment the session ends. Canon Guardian remembers every film, every director's history, and every decision — and gets sharper with each pitch.

Built for the Hindsight "AI Agents That Learn Using Hindsight" hackathon.

---

## The Problem

In a shared cinematic universe, no single director can hold every past film's canon in their head: who died, what the magic rules are, what timeline a story sits on. Generic script coverage tools analyze one script in isolation — they have no idea a character was already killed off three films ago. Canon Guardian solves this by giving the pitch-review process persistent memory.

## How It Works

1. **Pitch intake** — A director submits a one-line pitch plus their name.
2. **Recall** — The agent queries Hindsight for (a) canon facts relevant to the pitch and (b) this specific director's past pitch/decision history.
3. **Analysis** — The pitch, recalled facts, and the memory bank's mission/directives are sent to an LLM (Groq, JSON mode) to produce: canon conflicts, director history notes, comparable stories, benefits, risks, and a greenlight/revise/reject recommendation.
4. **Output** — Conflicts are surfaced first, then the full analysis.
5. **Decision capture** — The director's actual decision (approve/revise/reject + notes) is retained back into Hindsight, so the next pitch benefits from it.
6. **Reflect** — Every few decisions, the bank runs a `reflect()` call and consolidates raw decisions into standing patterns (e.g. "cost-free magic pitches consistently require revision").
7. **Demo Video:** [https://drive.google.com/file/d/1Q2nyAQrkbYIy_GJBe7k2obPNvp2TLvZq/view?usp=sharing]

## Why Hindsight

Hindsight's architecture is a genuine fit for this problem, not a bolted-on requirement:

- **Retain** automatically extracts entities and temporal data from each film fact, so "Lyra Voss," "year 8 of the Fifth Age," and "sealing a rift" are all resolved as structured, linkable facts — not flat text blobs.
- **Recall** uses multiple retrieval strategies (semantic, keyword, graph, temporal), which is exactly what continuity checking needs: "did this character die?" is a graph/entity question, not just a semantic-similarity one.
- **Reflect**, guided by the bank's mission and directives, is what turns a pile of past decisions into an actual standing belief about the universe's own patterns — this is the part that makes the agent demonstrably *improve* over time rather than just accumulate logs.

## The Demo Universe: The Fifth Age Chronicles

A seeded, synthetic 6-film universe used to prove the system works:

- **The Fifth Age: Genesis** — Introduces Aldric Thornwake (wizard, Canon guardian) and villain Mordant Vale
- **The Fifth Age: Ember Court** — Introduces Lyra Voss; establishes the world rule that all magic costs the caster years of life
- **The Fifth Age: The Hollow King** — Prequel; Osric Bellweather dies defending the Canon (permanent death)
- **The Fifth Age: Shattered Vale** — Mordant Vale is imprisoned, not killed
- **The Fifth Age: Requiem** — Lyra Voss dies sealing a magical rift (permanent death)
- **The Fifth Age: New Dawn** — Current timeline anchor

Two hard directives are set on the memory bank: permanent deaths cannot be reversed without a previously established resurrection mechanism, and magic can never be cost-free.

## Proof: Memory vs. No Memory

The same pitch — a resurrection using cost-free magic, submitted by a director with prior history on this exact topic — was run against two banks:

| | `demo-empty-universe` (no memory) | `fifth-age-universe` (seeded memory) |
|---|---|---|
| Magic-cost conflict | Caught (generic, from directive text only) | Caught, cited by name |
| Character death conflict | **Missed** — model wasn't aware Lyra Voss had died | Caught, cited by name (Requiem) |
| Director history | None | Surfaced director's near-identical prior pitch and the note they received |
| Comparable stories | None | Multiple named comparables |
| Recommendation | Generic | Revise, with specific reasoning |

The empty-bank run wasn't just weaker — it was factually wrong about a character being alive. That's the core proof: memory isn't a nice-to-have here, it's the difference between a correct and incorrect answer.

## Tech Stack

- **Memory**: [Hindsight Cloud](https://hindsight.vectorize.io/) — Retain / Recall / Reflect
- **LLM**: Groq (JSON-mode structured output, with error handling for function-calling failures)
- **Interface**: CLI (`main.py`)

## Setup

```bash
pip install hindsight-client
export HINDSIGHT_API_KEY=your-hindsight-key
export HINDSIGHT_BASE_URL=https://api.hindsight.vectorize.io
export GROQ_API_KEY=your-groq-key
```

## Usage

```bash
# Dry-run analysis (no memory written) against the seeded universe
python main.py --bank fifth-age-universe

# Record the decision back into memory
python main.py --bank fifth-age-universe --record

# Run against an empty bank for comparison
python main.py --bank demo-empty-universe
```

Every 3rd recorded decision automatically triggers a `reflect()` call and prints the consolidated pattern observation.

## Team

1. Devendiran K
2. Hariharan R
3. Sathappan T
