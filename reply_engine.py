import random


GREETINGS = [
    "Hii 😊🌸",
    "Heyyy 🌸",
    "Hellooo 😄",
    "Hiiii ✨",
]

SMALL_REPLIES = {
    "ok": [
        "Okiii 🌸",
        "Okayy 😊",
        "Hehe okay 😄",
    ],

    "thanks": [
        "Anytime 😊🌸",
        "You're welcome ✨",
        "Hehe no worries 😄",
    ],

    "bye": [
        "Byeee 🌸",
        "Take care 😊",
        "See you soon ✨",
    ],
}


def improve_reply(user_message, ai_reply):

    text = user_message.lower()

    if text in ["hi", "hii", "hello", "hey"]:
        return random.choice(GREETINGS)

    if text in ["ok", "okay", "okk"]:
        return random.choice(SMALL_REPLIES["ok"])

    if "thank" in text:
        return random.choice(SMALL_REPLIES["thanks"])

    if text in ["bye", "good night"]:
        return random.choice(SMALL_REPLIES["bye"])

    return ai_reply