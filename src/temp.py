import os
from dotenv import load_dotenv, find_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

print("API KEY:", groq_api_key)