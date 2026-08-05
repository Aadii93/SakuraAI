import re


def detect_language(text: str) -> str:

    if not text:
        return "hinglish"

    text = text.strip()

    # Hindi Script
    if re.search(r"[\u0900-\u097F]", text):
        return "hinglish"

    lower = text.lower()

    english_words = {
        "what", "why", "when", "where", "who",
        "how", "hello", "hi", "thanks", "thank",
        "good", "morning", "night", "afternoon",
        "evening", "please", "can", "could",
        "would", "should", "yes", "no"
    }

    hinglish_words = {
        "hai", "haan", "nahi", "acha", "accha",
        "thik", "theek", "kaise", "kaisi",
        "kya", "kyu", "kyun", "kab", "aur",
        "batao", "sunao", "mera", "meri",
        "mujhe", "tum", "aap", "main",
        "kar", "raha", "rahi", "ho", "hun",
        "pasand", "naam", "din", "samay",
        "anime", "bhai"
    }

    english_score = 0
    hinglish_score = 0

    words = re.findall(r"[a-zA-Z']+", lower)

    for word in words:

        if word in english_words:
            english_score += 1

        if word in hinglish_words:
            hinglish_score += 1

    # Agar Hinglish zyada hai to Hinglish
    if hinglish_score >= english_score:
        return "hinglish"

    return "english"


def language_instruction(language: str):

    if language == "english":

        return """
IMPORTANT:

Reply ONLY in natural English.

Do NOT use Hindi.

Keep the conversation friendly, short and natural.

Never suddenly switch to Hinglish.
"""

    return """
IMPORTANT:

Reply ONLY in Hinglish.

Rules:

- Never use Hindi script.
- Always use English letters.

Correct:

Main thik hoon 😊

Tum kya kar rahe ho?

Bilkul 🌸

Wrong:

मैं ठीक हूँ।

आप क्या कर रहे हैं?

Never suddenly switch to English.

If the user writes mixed English + Hinglish,
reply completely in Hinglish.
"""