import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()
h = Hindsight(base_url=os.environ["HINDSIGHT_BASE_URL"], api_key=os.environ["HINDSIGHT_API_KEY"])

BANK_ID = "fifth-age-universe"

h.create_bank(
    bank_id=BANK_ID,
    mission=(
        "I am the continuity guardian for the Fifth Age Chronicles "
        "cinematic universe. I track every character, death, timeline event, "
        "and magic rule so new pitches can be checked for canon conflicts."
    ),
)

h.create_directive(
    bank_id=BANK_ID,
    name="Permanent death rule",
    content=(
        "Character deaths are permanent unless a prior film has already "
        "established a resurrection mechanism."
    ),
)

h.create_directive(
    bank_id=BANK_ID,
    name="Magic cost rule",
    content=(
        "Magic always costs the caster years of life — a spell with no "
        "cost is a canon violation."
    ),
)

facts = [
    'Mordant Vale is a sorcerer who attempts to steal the Canon of the '
    'Fifth Age in the film "The Fifth Age: Genesis," set in year 1 of '
    'the Fifth Age calendar.',

    'Lyra Voss is a rogue mage introduced in "The Fifth Age: Ember '
    'Court," set in year 3 of the Fifth Age.',

    'World rule established in "The Fifth Age: Ember Court": every '
    'spell cast in the Fifth Age universe costs the caster years of '
    'their own life. There is no cost-free magic in this universe.',

    '"The Fifth Age: The Hollow King" is a prequel set 20 years before '
    'Genesis, in year -20 of the Fifth Age calendar.',

    "Osric Bellweather, Aldric Thornwake's mentor, dies defending the "
    'Canon of the Fifth Age in "The Fifth Age: The Hollow King." His '
    'death is permanent canon.',

    'Mordant Vale is defeated and imprisoned, not killed, at the end '
    'of "The Fifth Age: Shattered Vale," set in year 5 of the Fifth Age.',

    'Lyra Voss dies sealing a magical rift at the end of "The Fifth '
    'Age: Requiem," set in year 8 of the Fifth Age. Her death is '
    'permanent canon.',

    '"The Fifth Age: New Dawn" is the most recent film in the '
    'timeline, set in year 10 of the Fifth Age, and serves as the '
    'current canon anchor point.',
]

for fact in facts:
    h.retain(bank_id=BANK_ID, content=fact)

h.retain(
    bank_id=BANK_ID,
    content=(
        "Director Meera Iyer pitched a story where Osric Bellweather returns "
        "from death. She received the note: clarify how this doesn't violate "
        "permanent-death canon. The pitch was revised and later approved."
    ),
)

h.create_mental_model(
    bank_id=BANK_ID,
    name="Universe Canon Summary",
    source_query="What are the key characters, deaths, and rules in this universe?",
)

print("Bank, directives, facts, and mental model created for:", BANK_ID)
