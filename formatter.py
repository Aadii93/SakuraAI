import re


def format_reply(reply: str) -> str:

    if not reply:
        return "🌸 Sorry... main abhi reply nahi de pa rahi. Ek baar phir try karo."

    # Remove markdown
    reply = reply.replace("**", "")
    reply = reply.replace("__", "")
    reply = reply.replace("```", "")

    # Normalize spaces
    reply = re.sub(r"\s+", " ", reply).strip()

    # Remove repeated punctuation
    reply = re.sub(r"!{2,}", "!", reply)
    reply = re.sub(r"\?{2,}", "?", reply)
    reply = re.sub(r"\.{3,}", "...", reply)

    # Replace common Hindi words (basic cleanup)
    replacements = {
        "हाँ": "Haan",
        "नहीं": "Nahi",
        "धन्यवाद": "Thank you",
        "ज़रूर": "Bilkul",
        "बिलकुल": "Bilkul",
        "मैं": "Main",
        "आप": "Tum",
        "कैसे": "Kaise",
        "कैसा": "Kaisa",
        "ठीक": "Thik",
    }

    for old, new in replacements.items():
        reply = reply.replace(old, new)

    # Final cleanup
    reply = reply.strip()

    if len(reply) == 0:
        return "🌸 Mujhe kuch problem aa gayi... ek baar phir try karo."

    return reply