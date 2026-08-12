import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()
h = Hindsight(base_url=os.environ["HINDSIGHT_BASE_URL"], api_key=os.environ["HINDSIGHT_API_KEY"])
h.create_bank(bank_id="canon-guardian-test")
h.retain(bank_id="canon-guardian-test", content="The wizard Aldric Thornwake guards the Canon of the Fifth Age.")
print(h.recall(bank_id="canon-guardian-test", query="Who guards the Canon of the Fifth Age?").results[0].text)
