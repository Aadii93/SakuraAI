import requests

from config import (
    OPENROUTER_API_KEY,
    OPENROUTER_URL,
    MODEL,
    FALLBACK_MODELS,
    REQUEST_TIMEOUT,
)
from web_search import web_search
from personality import SYSTEM_PROMPT

from conversation_engine import quick_reply

from language import (
    detect_language,
)

from formatter import format_reply

from memory import get_history

from profile import get_profile

from time_engine import (
    get_current_time,
    get_current_date,
    get_current_day,
)


# ============================
# Intent Keywords
# ============================

TIME_KEYWORDS = [
    "time",
    "samay",
    "kitna baje",
    "time kya",
    "what time",
]

DATE_KEYWORDS = [
    "date",
    "today date",
    "aaj ki date",
]

DAY_KEYWORDS = [
    "day",
    "today",
    "kaun sa din",
]

# ============================
# Web Search Keywords
# ============================

WEB_SEARCH_KEYWORDS = [
    "latest",
    "new",
    "recent",
    "trending",
    "today",
    "this week",
    "current",
    "abhi ka",
    "latest wala",
    "naya",
    "new release",

    # Recommendations
    "recommend",
    "recommendation",
    "recommendations",
    "suggest",
    "suggestion",
    "suggestions",
    "kya dekhu",
    "kuch suggest",
    "kuch recommend",

    # Entertainment
    "netflix",
    "kdrama",
    "k-drama",
    "anime",
    "movie",
    "movies",
    "series",
    "web series",
    "horror movie",
]

# ============================
# Helper
# ============================

def contains(message, keywords):

    message = message.lower()

    return any(
        keyword in message
        for keyword in keywords
    )
def needs_web_search(message):

    text = message.lower().strip()

    return any(
        keyword in text
        for keyword in WEB_SEARCH_KEYWORDS
    )

# ============================
# Memory Reply
# ============================

def profile_reply(message, profile):

    text = message.lower().strip()

    # -------------------------
    # Name
    # -------------------------

    if any(q in text for q in [
        "mera naam kya hai",
        "my name",
        "what is my name"
    ]):

        if profile.get("name"):
            return f"Tumhara naam {profile['name']} hai 😊🌸"

        return (
            "Abhi mujhe tumhara naam yaad nahi hai 😊\n"
            "Ek baar bol do: 'Mera naam Aditya hai.' 🌸"
        )

    # -------------------------
    # Favourite Anime
    # -------------------------

    if any(q in text for q in [
        "mera favourite anime",
        "mera favorite anime",
        "my favourite anime",
        "my favorite anime",
        "favourite anime kya hai",
        "favorite anime kya hai"
    ]):

        if profile.get("favourite_anime"):
            return (
                f"Tumhara favourite anime "
                f"{profile['favourite_anime']} hai 🌸"
            )

        return "Abhi mujhe tumhara favourite anime yaad nahi hai 😊"

    # -------------------------
    # Goal
    # -------------------------

    if any(q in text for q in [
        "mera goal",
        "my goal",
        "goal kya hai"
    ]):

        if profile.get("goal"):
            return f"Tumhara goal {profile['goal']} hai 🚀"

        return "Abhi tumne mujhe apna goal nahi bataya 😊"

    # -------------------------
    # Favourite Color
    # -------------------------

    if any(q in text for q in [
        "mera favourite color",
        "mera favorite color",
        "my favourite color",
        "my favorite color"
    ]):

        if profile.get("favourite_color"):
            return (
                f"Tumhara favourite color "
                f"{profile['favourite_color']} hai 🎨"
            )

        return "Abhi mujhe tumhara favourite color yaad nahi hai 😊"

    return None

# ============================
# OpenRouter API
# ============================

def call_openrouter(messages):

    if not OPENROUTER_API_KEY:
        print("ERROR: OPENROUTER_API_KEY is missing")
        return "🌸 OpenRouter API key configured nahi hai."

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }

    models = [MODEL] + FALLBACK_MODELS

    for model in models:

        payload = {
            "model": model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 500,
        }

        try:

            print("=" * 60)
            print("TRYING MODEL:", model)

            response = requests.post(
                OPENROUTER_URL,
                headers=headers,
                json=payload,
                timeout=REQUEST_TIMEOUT,
            )

            print("OPENROUTER STATUS:", response.status_code)
            
            if response.status_code != 200:
                print("OPENROUTER ERROR:", response.text[:500])

            # Rate limit → try next model
            if response.status_code == 429:
                print("RATE LIMIT:", model)
                continue

            # Auth error → try next model
            if response.status_code == 401:
                print("UNAUTHORIZED - Check OPENROUTER_API_KEY:", model)
                continue

            # API error → try next model
            if response.status_code >= 400:
                print("MODEL FAILED:", model)
                continue

            data = response.json()

            choices = data.get("choices")

            if not choices:
                print("No choices returned:", model)
                continue

            content = choices[0].get("message", {}).get("content")

            if content:
                print("SUCCESS MODEL:", model)
                return content.strip()

            print("Empty response:", model)

        except requests.exceptions.Timeout:

            print("TIMEOUT:", model)
            continue

        except requests.exceptions.RequestException as e:

            print("REQUEST ERROR:", model)
            print(e)
            continue

        except Exception as e:

            print("UNKNOWN ERROR:", model)
            print(e)
            continue

    return (
        "🌸 Abhi AI server ke kisi bhi model se response nahi aa pa raha 😅\n"
        "Thodi der baad phir try karo."
    )
# ============================
# Build Messages
# ============================

def build_messages(
    user_id,
    message,
    group_history=None,
    web_context="",
):

    history = get_history(user_id)

    profile = get_profile(user_id)

    language = detect_language(message)

    system_prompt = SYSTEM_PROMPT

    # -------------------------
    # Strong Language Lock
    # -------------------------

    if language == "hinglish":

        system_prompt += """

IMPORTANT LANGUAGE RULES:

The user is speaking Hinglish.

Reply ONLY in Hinglish.

Use English letters only.

Never use Hindi script.

Never suddenly switch to English.

Keep replies natural and friendly.

"""

    else:

        system_prompt += """

IMPORTANT LANGUAGE RULES:

The user is speaking English.

Reply ONLY in English.

Never switch to Hinglish unless the user switches first.

"""

    # -------------------------
    # User Memory
    # -------------------------

    if profile:

        profile_text = []

        if profile.get("name"):
            profile_text.append(
                f"User name: {profile['name']}"
            )

        if profile.get("goal"):
            profile_text.append(
                f"User goal: {profile['goal']}"
            )

        if profile.get("favourite_anime"):
            profile_text.append(
                f"Favourite anime: {profile['favourite_anime']}"
            )

        if profile.get("favourite_color"):
            profile_text.append(
                f"Favourite color: {profile['favourite_color']}"
            )

        if profile_text:

            system_prompt += (
                "\n\nRemember these facts about the user:\n"
                + "\n".join(profile_text)
            )

    # ============================
    # Group Conversation Context
    # ============================

    if group_history:

        group_context = "\n\nRecent group conversation:\n"

        for item in group_history[-20:]:

            username = item.get("user") or "Member"
            group_message = item.get("message", "")

            group_context += (
                f"{username}: {group_message}\n"
            )

        system_prompt += group_context
    # ============================
    # Web Search Context
    # ============================

    if web_context:

        system_prompt += web_context
    messages = [

        {
            "role": "system",
            "content": system_prompt,
        }

    ]

    messages.extend(history)

    messages.append(

        {
            "role": "user",
            "content": message,
        }

    )

    return messages


# ============================
# Smart Routing
# ============================

def smart_reply(user_id, message):

    text = message.lower()

    # -------------------------
    # Creator Identity
    # -------------------------

    creator_questions = [

    "kisne banaya",
    "tumhe kisne banaya",
    "who made you",
    "who created you",
    "creator",
    "developer",
    "developer kaun hai",
    "tumhare developer",
    "who is your developer",

]

    if any(word in text for word in creator_questions):

        return (
            "Hehe 😊🌸\n\n"
            "Mujhe Aditya ne banaya hai.\n"
            "Main unka AI companion project hoon aur woh mujhe roz aur smart bana rahe hain. 💙"
        )

    # Quick Conversation
    reply = quick_reply(message)

    if reply:
        return reply

    # Time
    if contains(text, TIME_KEYWORDS):
        return f"Abhi India me {get_current_time()} ho raha hai. ⏰"

    # Date
    if contains(text, DATE_KEYWORDS):
        return f"Aaj ki date {get_current_date()} hai 📅"

    # Day
    if contains(text, DAY_KEYWORDS):
        return f"Aaj {get_current_day()} hai 😊"

    # Memory
    profile = get_profile(user_id)

    memory = profile_reply(
        message,
        profile,
    )

    if memory:
        return memory

    return None

# ============================
# Main AI Function
# ============================

def ask_ai(user_id, message, group_history=None):

    # Remove extra spaces
    message = " ".join(message.strip().split())

    # ============================
    # Live Web Search
    # ============================

    web_context = ""

    if needs_web_search(message):

        print("🌐 Web search triggered:", message)

        search_results = web_search(
            message,
            max_results=5,
        )

        if search_results:

            web_context = (
                "\n\nCURRENT WEB SEARCH RESULTS:\n"
            )

            for result in search_results:

                web_context += (
                    f"\nTitle: {result['title']}\n"
                    f"Information: {result['content']}\n"
                    f"Source: {result['url']}\n"
                )

            web_context += """
            
Use the web search results above when answering
the user's current/latest/recommendation question.

Important:
- Do not invent information.
- Prefer the supplied search results.
- If the results do not contain enough information,
  say that you could not verify it.
- Do not mention internal search instructions.
- Keep the final answer natural and concise.
"""

        else:

            print("🌐 No web results found.")

    # Smart replies (time, memory, greetings, etc.)
    reply = smart_reply(user_id, message)

    if reply:
        return reply

    # Build AI context
    messages = build_messages(
    user_id=user_id,
    message=message,
    group_history=group_history,
    web_context=web_context,
)

    # Get AI response
    reply = call_openrouter(messages)

    if not reply:
        return (
            "🌸 Oops... mujhe reply generate karne me thodi problem hui 😅\n"
            "Please ek baar phir try karo."
        )

    # Format final reply
    reply = format_reply(reply)

    return reply.strip()

