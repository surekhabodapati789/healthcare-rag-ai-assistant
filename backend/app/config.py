import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="backend/.env")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY is not set")