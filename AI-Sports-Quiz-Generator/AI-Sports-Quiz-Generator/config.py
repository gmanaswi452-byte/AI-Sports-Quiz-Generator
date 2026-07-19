import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
CHROMA_PATH= "chroma_db"
DATA_FILE ="data/sports_facts.json"

print("Loaded API KEY:", GOOGLE_API_KEY)