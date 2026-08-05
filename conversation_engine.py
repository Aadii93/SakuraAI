import random
import re


RESPONSES = {

    "greeting": [
        "Hii 😊🌸",
        "Heyyy 🌸",
        "Hellooo ✨",
        "Hiii 😄",
        "Ooo hello 😊"
    ],

    "how_are_you": [
        "Main mast hoon 😄 Tum batao?",
        "Bilkul badhiya 😊 Tum kaise ho?",
        "Main theek hoon 🌸 Tum sunao?",
        "Ekdum badhiya 😄 Aur tum?"
    ],

    "how_are_things": [
        "Sab mast 😄 Tumhari side kya chal raha hai?",
        "Hehe 😄 Bas chill kar rahi hoon 🌸 Tum sunao?",
        "Kuch khaas nahi 😊 Tum batao?",
        "Bas aaram 😄 Tum kya kar rahe ho?"
    ],

    "thanks": [
        "Anytime 😊🌸",
        "You're welcome 😄",
        "No worries 🌸",
        "Hehe 😄"
    ],

    "bye": [
        "Byeee 🌸 Take care 😊",
        "Take care ❤️",
        "See you soon 😄",
        "Phir milte hain 🌸"
    ],

    "good_morning": [
        "Good Morning ☀️🌸 Aaj ka din mast rahe!",
        "Morning 😊 Hope tumhara din awesome ho!"
    ],

    "good_night": [
        "Good Night 🌙 Sweet Dreams 😊",
        "Aaram se sona 🌸 Kal milte hain."
    ],

    "joke": [
        "😂 Teacher: Homework kahan hai? Student: Sir homework bhi Work From Home kar raha hai. 😄",
        "😂 Computer doctor ke paas gaya... Doctor bola: 'Virus ho gaya hai!' 💻",
        "😄 Programmer ne girlfriend se kaha: Tum meri default choice ho. ❤️"
    ]
}


PATTERNS = {

    "greeting": [
        r"\bhi\b",
        r"\bhii\b",
        r"\bhello\b",
        r"\bhey\b",
        r"\bhola\b"
    ],

    "how_are_you": [
        r"kaise ho",
        r"kaisi ho",
        r"how are you"
    ],

    "how_are_things": [
        r"aur batao",
        r"aur sunao"
    ],

    "thanks": [
        r"thank",
        r"thanks",
        r"thank you",
        r"shukriya"
    ],

    "bye": [
        r"\bbye\b",
        r"goodbye",
        r"milte hain"
    ],

    "good_morning": [
        r"good morning"
    ],

    "good_night": [
        r"good night"
    ],

    "joke": [
        r"joke",
        r"hasao",
        r"funny",
        r"jokes"
    ]
}


def quick_reply(message):

    if not message:
        return None

    text = message.lower().strip()
    text = " ".join(text.split())

    # Long messages → AI handle kare
    if len(text.split()) > 8:
        return None

    for intent, patterns in PATTERNS.items():

        for pattern in patterns:

            if re.search(pattern, text):

                return random.choice(RESPONSES[intent])

    return None