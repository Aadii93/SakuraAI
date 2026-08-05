def should_reply(message: str) -> bool:

    text = message.strip().lower()

    # Ignore empty messages
    if not text:
        return False

    # Ignore only emojis or very short replies
    if len(text) <= 1:
        return False

    ignored = {
        "👍",
        "👌",
        "ok",
        "okk",
        "hmm",
        "hm",
        "😂",
        "🤣",
        "❤️",
        "❤",
    }

    if text in ignored:
        return False

    return True