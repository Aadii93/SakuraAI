import re


# ============================
# Messages Sakura can ignore
# ============================

IGNORED_MESSAGES = {
    "ok",
    "okay",
    "okk",
    "hmm",
    "hm",
    "acha",
    "accha",
    "haan",
    "han",
    "yes",
    "no",
    "nice",
    "thanks",
    "thank you",
    "👍",
    "👌",
    "😂",
    "🤣",
    "❤️",
    "❤",
    "😊",
}


# ============================
# Direct Sakura keywords
# ============================

SAKURA_KEYWORDS = {
    "sakura",
    "sakura ai",
    "hey sakura",
    "hii sakura",
    "hi sakura",
}


# ============================
# Check meaningful message
# ============================

def should_reply(message: str) -> bool:

    if not message:
        return False

    text = message.strip().lower()

    if not text:
        return False

    # Ignore only emojis / extremely short messages
    if len(text) <= 1:
        return False

    # Ignore simple reactions
    if text in IGNORED_MESSAGES:
        return False

    # Ignore messages made only of emojis
    if not re.search(r"[a-zA-Z0-9]", text):
        return False

    return True


# ============================
# Check if Sakura is mentioned
# ============================

def is_sakura_mentioned(message: str) -> bool:

    if not message:
        return False

    text = message.lower().strip()

    return any(
        keyword in text
        for keyword in SAKURA_KEYWORDS
    )