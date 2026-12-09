import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

api_key = os.getenv("MINIMAX_API_KEY")

if not api_key:
    raise RuntimeError("MINIMAX_API_KEY not found")

client = OpenAI(api_key=api_key, base_url="https://api.minimax.io/v1")
