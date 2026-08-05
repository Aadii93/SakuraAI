import re


def clean(value: str) -> str:
    value = value.strip()
    value = re.sub(r"[.!?,]+$", "", value)
    return value.title()


def extract_profile(message):

    text = message.lower().strip()
    profile = {}

    # -------------------------
    # Ignore Questions
    # -------------------------

    if "?" in text:
        return profile

    question_words = [
        "kya", "kaun", "kab", "kaise", "kyu", "kyun",
        "who", "what", "when", "where", "why"
    ]

    if any(text.startswith(word) for word in question_words):
        return profile

    # -------------------------
    # Name
    # -------------------------

    name_patterns = [

        r"my name is (.+)",
        r"call me (.+)",
        r"mera naam (.+?) hai",
        r"main (.+?) hoon",

    ]

    for pattern in name_patterns:

        match = re.search(pattern, text)

        if match:

            name = clean(match.group(1))

            if 1 <= len(name.split()) <= 3:
                profile["name"] = name

            break

    # -------------------------
    # Goal
    # -------------------------

    goal_patterns = [

        r"my goal is (.+)",
        r"i want to become (.+)",
        r"mera goal (.+?) hai",
        r"mujhe (.+?) banna hai",
        r"main (.+?) banna chahta hoon",
        r"main (.+?) banna chahti hoon",

    ]

    for pattern in goal_patterns:

        match = re.search(pattern, text)

        if match:
            profile["goal"] = clean(match.group(1))
            break

    # -------------------------
    # Favourite Anime
    # -------------------------

    anime_names = [

        "naruto",
        "one piece",
        "bleach",
        "dragon ball",
        "demon slayer",
        "jujutsu kaisen",
        "attack on titan",
        "death note",
        "tokyo ghoul",

    ]

    anime_patterns = [

        r"my favourite anime is (.+)",
        r"my favorite anime is (.+)",
        r"mera favourite anime (.+?) hai",
        r"mera favorite anime (.+?) hai",

    ]

    # Explicit patterns
    for pattern in anime_patterns:

        match = re.search(pattern, text)

        if match:
            profile["favourite_anime"] = clean(match.group(1))
            break

    # Detect anime names naturally
    if "favourite_anime" not in profile:

        for anime in anime_names:

            if anime in text:
                profile["favourite_anime"] = anime.title()
                break

    # -------------------------
    # Favourite Color
    # -------------------------

    color_patterns = [

        r"my favourite color is (.+)",
        r"my favorite color is (.+)",
        r"mera favourite color (.+?) hai",
        r"mera favorite color (.+?) hai",

    ]

    for pattern in color_patterns:

        match = re.search(pattern, text)

        if match:
            profile["favourite_color"] = clean(match.group(1))
            break

    return profile