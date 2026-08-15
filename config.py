import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Primary AI model
MODEL = "openai/gpt-oss-20b:free"

# Fallback
FALLBACK_MODELS = [
    "openrouter/free"
]

REQUEST_TIMEOUT = 60
MAX_HISTORY = 30