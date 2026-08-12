import os

from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

HINDSIGHT_API_KEY = os.environ["HINDSIGHT_API_KEY"]
HINDSIGHT_BASE_URL = os.environ["HINDSIGHT_BASE_URL"]
GROQ_API_KEY = os.environ["GROQ_API_KEY"]

hindsight = Hindsight(base_url=HINDSIGHT_BASE_URL, api_key=HINDSIGHT_API_KEY)
groq = Groq(api_key=GROQ_API_KEY)

BANK_ID = "canon-guardian"


def main() -> None:
    hindsight.create_bank(bank_id=BANK_ID)

    hindsight.retain(
        bank_id=BANK_ID,
        content="Canon Guardian project was set up with Hindsight + Groq.",
    )

    recalled = hindsight.recall(bank_id=BANK_ID, query="What is Canon Guardian?")
    memory_context = "\n".join(r.text for r in recalled.results) if recalled.results else ""

    completion = groq.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": f"Relevant memory:\n{memory_context}"},
            {"role": "user", "content": "What is Canon Guardian?"},
        ],
    )

    print(completion.choices[0].message.content)


if __name__ == "__main__":
    main()
