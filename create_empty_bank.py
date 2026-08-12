import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()
h = Hindsight(base_url=os.environ["HINDSIGHT_BASE_URL"], api_key=os.environ["HINDSIGHT_API_KEY"])

h.create_bank(
    bank_id="demo-empty-universe",
    mission=(
        "I am the continuity guardian for the Fifth Age Chronicles "
        "cinematic universe. I track every character, death, timeline event, "
        "and magic rule so new pitches can be checked for canon conflicts."
    ),
)

h.create_directive(
    bank_id="demo-empty-universe",
    name="Permanent death rule",
    content=(
        "Character deaths are permanent unless a prior film has already "
        "established a resurrection mechanism."
    ),
)

h.create_directive(
    bank_id="demo-empty-universe",
    name="Magic cost rule",
    content=(
        "Magic always costs the caster years of life — a spell with no "
        "cost is a canon violation."
    ),
)

print("Created empty bank: demo-empty-universe (mission + directives, no facts retained)")
