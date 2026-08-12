import argparse
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

DECISION_COUNT_FILE = Path(__file__).parent / ".decision_count"

hindsight = Hindsight(
    base_url=os.environ["HINDSIGHT_BASE_URL"],
    api_key=os.environ["HINDSIGHT_API_KEY"],
)
groq = Groq(api_key=os.environ["GROQ_API_KEY"])

DEFAULT_BANK_ID = "fifth-age-universe"
GROQ_MODEL = "llama-3.3-70b-versatile"

MISSION = (
    "I am the continuity guardian for the Fifth Age Chronicles "
    "cinematic universe. I track every character, death, timeline event, "
    "and magic rule so new pitches can be checked for canon conflicts."
)
DIRECTIVES = [
    "Character deaths are permanent unless a prior film has already "
    "established a resurrection mechanism.",
    "Magic always costs the caster years of life — a spell with no "
    "cost is a canon violation.",
]

ANALYSIS_SCHEMA = {
    "type": "object",
    "properties": {
        "canon_conflicts": {"type": "array", "items": {"type": "string"}},
        "director_history_note": {"type": ["string", "null"]},
        "comparable_stories": {"type": "array", "items": {"type": "string"}},
        "benefits": {"type": "array", "items": {"type": "string"}},
        "risks": {"type": "array", "items": {"type": "string"}},
        "recommendation": {
            "type": "object",
            "properties": {
                "decision": {"type": "string", "enum": ["greenlight", "revise", "reject"]},
                "reason": {"type": "string"},
            },
            "required": ["decision", "reason"],
        },
    },
    "required": [
        "canon_conflicts",
        "director_history_note",
        "comparable_stories",
        "benefits",
        "risks",
        "recommendation",
    ],
}


def get_input() -> tuple[str, str]:
    director = input("Enter director name: ").strip()
    pitch = input("Enter your one-line pitch: ").strip()
    return director, pitch


def recall_context(bank_id: str, pitch: str, director: str) -> tuple[list[str], list[str]]:
    pitch_hits = hindsight.recall(bank_id=bank_id, query=pitch)
    director_hits = hindsight.recall(
        bank_id=bank_id, query=f"Past decisions involving director {director}"
    )
    pitch_facts = [r.text for r in pitch_hits.results] if pitch_hits.results else []
    director_facts = [r.text for r in director_hits.results] if director_hits.results else []
    return pitch_facts, director_facts


def analyze_pitch(director: str, pitch: str, pitch_facts: list[str], director_facts: list[str]) -> dict:
    system_prompt = (
        "You are a canon-continuity analyst for a cinematic universe.\n\n"
        f"Mission: {MISSION}\n\n"
        "Directives:\n" + "\n".join(f"- {d}" for d in DIRECTIVES) + "\n\n"
        "Given a new pitch, recalled canon facts, and the director's past history, "
        "return a strict JSON object matching this schema:\n"
        f"{json.dumps(ANALYSIS_SCHEMA, indent=2)}\n\n"
        "Base canon_conflicts ONLY on the recalled facts and directives provided. "
        "If nothing conflicts, return an empty list. If no director history is relevant, "
        "set director_history_note to null."
    )
    user_prompt = (
        f"Director: {director}\n"
        f"Pitch: {pitch}\n\n"
        "Recalled canon facts (relevant to pitch):\n"
        + ("\n".join(f"- {f}" for f in pitch_facts) or "(none found)")
        + "\n\nRecalled director history:\n"
        + ("\n".join(f"- {f}" for f in director_facts) or "(none found)")
    )

    try:
        completion = groq.chat.completions.create(
            model=GROQ_MODEL,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        raw = completion.choices[0].message.content
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Groq returned malformed JSON: {e}\nRaw output: {raw!r}") from e
    except Exception as e:
        raise RuntimeError(f"Groq analysis call failed: {e}") from e


def print_analysis(analysis: dict) -> None:
    print("\n" + "=" * 60)
    conflicts = analysis.get("canon_conflicts") or []
    print("CANON CONFLICTS:")
    if conflicts:
        for c in conflicts:
            print(f"  [!] {c}")
    else:
        print("  None found.")

    print("\nDIRECTOR HISTORY NOTE:")
    print(f"  {analysis.get('director_history_note') or 'None found.'}")

    print("\nCOMPARABLE STORIES:")
    for s in analysis.get("comparable_stories") or []:
        print(f"  - {s}")

    print("\nBENEFITS:")
    for b in analysis.get("benefits") or []:
        print(f"  + {b}")

    print("\nRISKS:")
    for r in analysis.get("risks") or []:
        print(f"  - {r}")

    rec = analysis.get("recommendation") or {}
    print(f"\nRECOMMENDATION: {rec.get('decision', 'unknown').upper()}")
    print(f"  Reason: {rec.get('reason', 'n/a')}")
    print("=" * 60 + "\n")


def bump_decision_count() -> int:
    count = 0
    if DECISION_COUNT_FILE.exists():
        count = int(DECISION_COUNT_FILE.read_text().strip() or 0)
    count += 1
    DECISION_COUNT_FILE.write_text(str(count))
    return count


def maybe_reflect(bank_id: str) -> None:
    count = bump_decision_count()
    if count % 3 != 0:
        return
    print("\n--- Reflecting on decision patterns (every 3rd retained decision) ---")
    try:
        result = hindsight.reflect(
            bank_id=bank_id,
            query="What patterns exist in how pitches get approved, revised, or rejected in this universe?",
        )
        print(result.text)
    except Exception as e:
        print(f"Reflect call failed: {e}")
    print("---\n")


def capture_decision(bank_id: str, director: str, pitch: str, record: bool) -> None:
    if not record:
        answer = input("\nRetain this decision into Hindsight? (y/N): ").strip().lower()
        if answer != "y":
            print("Decision not recorded.")
            return

    decision = input("Your decision (approve/reject/revise): ").strip().lower()
    notes = input("Notes (optional): ").strip()
    fact = f"Director {director} pitched '{pitch}'. Outcome: {decision}. Notes: {notes or 'none'}."
    hindsight.retain(bank_id=bank_id, content=fact)
    print("\nDecision recorded in Hindsight.")
    maybe_reflect(bank_id)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--record",
        action="store_true",
        help="Skip the retain confirmation prompt and always record the decision (use for demo recording).",
    )
    parser.add_argument(
        "--bank",
        default=DEFAULT_BANK_ID,
        help=f"Hindsight bank ID to run the pipeline against (default: {DEFAULT_BANK_ID}).",
    )
    args = parser.parse_args()

    director, pitch = get_input()
    pitch_facts, director_facts = recall_context(args.bank, pitch, director)

    try:
        analysis = analyze_pitch(director, pitch, pitch_facts, director_facts)
    except RuntimeError as e:
        print(f"\nAnalysis failed: {e}")
        return

    print_analysis(analysis)
    capture_decision(args.bank, director, pitch, record=args.record)


if __name__ == "__main__":
    main()
