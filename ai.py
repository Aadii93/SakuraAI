import requests

from config import (
    OPENROUTER_API_KEY,
    OPENROUTER_URL,
    MODEL,
    FALLBACK_MODELS,
    REQUEST_TIMEOUT,
)

from personality import SYSTEM_PROMPT

from conversation_engine import quick_reply

from language import detect_language

from formatter import format_reply

from memory import get_history

from profile import get_profile

from time_engine import (
    get_current_time,
    get_current_date,
    get_current_day,
)

from web_search import web_search


# ============================================================
# Intent Keywords
# ============================================================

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
    "aaj kaun sa din",
]


# ============================================================
# Web Search Keywords
# ============================================================

WEB_SEARCH_KEYWORDS = [
    # Current / latest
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
    "released",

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
    "k drama",
    "korean drama",
    "anime",
    "movie",
    "movies",
    "film",
    "films",
    "series",
    "web series",
    "horror movie",
]


# ============================================================
# Helper
# ============================================================

def contains(message, keywords):

    message = message.lower()

    return any(
        keyword in message
        for keyword in keywords
    )


# ============================================================
# Web Search Detection
# ============================================================

def needs_web_search(message):

    text = message.lower().strip()

    return any(
        keyword in text
        for keyword in WEB_SEARCH_KEYWORDS
    )


# ============================================================
# Search Query Builder
# ============================================================

def build_search_query(message):

    text = message.strip()
    lower = text.lower()

    # ========================================================
    # K-DRAMA
    # ========================================================

    if any(word in lower for word in [
        "kdrama",
        "k-drama",
        "k drama",
        "korean drama",
    ]):

        return (
    "Korean dramas already released or currently airing "
    "as of August 15 2026 "
    "latest new K-dramas "
    "August 2026 "
    "actual release dates "
    "reliable entertainment sources "
    f"user request: {text}"
)
    # ========================================================
    # ANIME
    # ========================================================

    if "anime" in lower:

        return (
            "latest anime released or currently airing "
            "in August 2026 "
            "2026 anime release dates "
            "new anime series and movies "
            "official or reliable anime sources "
            f"user request: {text}"
        )

    # ========================================================
    # NETFLIX
    # ========================================================

    if "netflix" in lower:

        return (
            "latest Netflix movies and TV shows "
            "released or currently available in August 2026 "
            "Netflix August 2026 releases "
            "official Netflix or reliable entertainment sources "
            f"user request: {text}"
        )

    # ========================================================
    # MOVIES
    # ========================================================

    if any(word in lower for word in [
        "movie",
        "movies",
        "film",
        "films",
    ]):

        return (
            "latest movies released in August 2026 "
            "new movies currently in theaters or streaming "
            "2026 movie releases "
            "reliable entertainment sources "
            f"user request: {text}"
        )

    # ========================================================
    # HORROR
    # ========================================================

    if any(word in lower for word in [
        "horror",
        "scary",
        "scariest",
        "bhoot",
        "ghost",
    ]):

        return (
            "latest horror movies and horror series "
            "released or streaming in August 2026 "
            "Netflix horror recommendations "
            "new horror releases 2026 "
            "reliable entertainment sources "
            f"user request: {text}"
        )

    # ========================================================
    # GENERAL RECOMMENDATION
    # ========================================================

    if any(word in lower for word in [
        "recommend",
        "recommendation",
        "recommendations",
        "suggest",
        "suggestion",
        "suggestions",
        "kya dekhu",
        "kuch suggest",
        "kuch recommend",
        "latest recommendation",
    ]):

        return (
            "latest entertainment recommendations "
            "August 2026 "
            "new movies, Netflix shows, K-dramas and anime "
            "released or currently available in August 2026 "
            "do not include books "
            "verify actual release dates "
            "reliable entertainment sources "
            f"user request: {text}"
        )

    # ========================================================
    # GENERAL CURRENT INFORMATION
    # ========================================================

    return (
        "latest current entertainment information "
        "August 2026 "
        "verify actual dates "
        "reliable entertainment sources "
        f"user request: {text}"
    )


# ============================================================
# Memory Reply
# ============================================================

def profile_reply(message, profile):

    text = message.lower().strip()

    # --------------------------------------------------------
    # Name
    # --------------------------------------------------------

    if any(q in text for q in [
        "mera naam kya hai",
        "my name",
        "what is my name",
    ]):

        if profile.get("name"):

            return (
                f"Tumhara naam {profile['name']} hai 😊🌸"
            )

        return (
            "Abhi mujhe tumhara naam yaad nahi hai 😊\n"
            "Ek baar bol do: 'Mera naam Aditya hai.' 🌸"
        )

    # --------------------------------------------------------
    # Favourite Anime
    # --------------------------------------------------------

    if any(q in text for q in [
        "mera favourite anime",
        "mera favorite anime",
        "my favourite anime",
        "my favorite anime",
        "favourite anime kya hai",
        "favorite anime kya hai",
    ]):

        if profile.get("favourite_anime"):

            return (
                f"Tumhara favourite anime "
                f"{profile['favourite_anime']} hai 🌸"
            )

        return (
            "Abhi mujhe tumhara favourite anime "
            "yaad nahi hai 😊"
        )

    # --------------------------------------------------------
    # Goal
    # --------------------------------------------------------

    if any(q in text for q in [
        "mera goal",
        "my goal",
        "goal kya hai",
    ]):

        if profile.get("goal"):

            return (
                f"Tumhara goal {profile['goal']} hai 🚀"
            )

        return (
            "Abhi tumne mujhe apna goal nahi bataya 😊"
        )

    # --------------------------------------------------------
    # Favourite Color
    # --------------------------------------------------------

    if any(q in text for q in [
        "mera favourite color",
        "mera favorite color",
        "my favourite color",
        "my favorite color",
    ]):

        if profile.get("favourite_color"):

            return (
                f"Tumhara favourite color "
                f"{profile['favourite_color']} hai 🎨"
            )

        return (
            "Abhi mujhe tumhara favourite color "
            "yaad nahi hai 😊"
        )

    return None


# ============================================================
# OpenRouter API
# ============================================================

def call_openrouter(messages):

    if not OPENROUTER_API_KEY:

        print("OPENROUTER_API_KEY is missing")

        return (
            "🌸 OpenRouter API key configured nahi hai."
        )

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }

    print(
        "OPENROUTER KEY CHECK:",
        bool(OPENROUTER_API_KEY),
        "LENGTH:",
        len(OPENROUTER_API_KEY or ""),
    )

    print(
        "AUTH HEADER CHECK:",
        bool(headers.get("Authorization")),
    )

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

            print(
                "OPENROUTER STATUS:",
                response.status_code,
            )

            print(
                "OPENROUTER RESPONSE:",
                response.text[:2000],
            )

            # Rate limit
            if response.status_code == 429:

                print(
                    "RATE LIMIT:",
                    model,
                )

                continue

            # Authentication error
            if response.status_code == 401:

                print(
                    "OPENROUTER AUTHENTICATION FAILED"
                )

                # No point trying another model
                # with the same invalid authentication.
                break

            # Other API errors
            if response.status_code >= 400:

                print(
                    "MODEL FAILED:",
                    model,
                )

                continue

            data = response.json()

            choices = data.get("choices")

            if not choices:

                print(
                    "No choices returned:",
                    model,
                )

                continue

            content = (
                choices[0]
                .get("message", {})
                .get("content")
            )

            if content:

                print(
                    "SUCCESS MODEL:",
                    model,
                )

                return content.strip()

            print(
                "Empty response:",
                model,
            )

        except requests.exceptions.Timeout:

            print(
                "OPENROUTER TIMEOUT:",
                model,
            )

            continue

        except requests.exceptions.RequestException as e:

            print(
                "OPENROUTER REQUEST ERROR:",
                model,
            )

            print(e)

            continue

        except Exception as e:

            print(
                "OPENROUTER UNKNOWN ERROR:",
                model,
            )

            print(e)

            continue

    return (
        "🌸 Abhi AI server se response nahi aa pa raha 😅 "
        "Thodi der baad phir try karo."
    )


# ============================================================
# Build Messages
# ============================================================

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

    # --------------------------------------------------------
    # Strong Language Lock
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # User Memory
    # --------------------------------------------------------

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
                f"Favourite anime: "
                f"{profile['favourite_anime']}"
            )

        if profile.get("favourite_color"):

            profile_text.append(
                f"Favourite color: "
                f"{profile['favourite_color']}"
            )

        if profile_text:

            system_prompt += (
                "\n\nRemember these facts about the user:\n"
                + "\n".join(profile_text)
            )

    # --------------------------------------------------------
    # Group Conversation Context
    # --------------------------------------------------------

    if group_history:

        group_context = (
            "\n\nRECENT GROUP CONVERSATION:\n"
        )

        for item in group_history[-20:]:

            username = (
                item.get("user")
                or "Member"
            )

            group_message = (
                item.get("message")
                or ""
            )

            group_context += (
                f"{username}: "
                f"{group_message}\n"
            )

        group_context += """

Use the recent group conversation only
to understand the current context.

Never reveal private information from
one user's personal memory to another user.

Do not mention that you received hidden
group context.
"""

        system_prompt += group_context

    # --------------------------------------------------------
    # Web Search Context
    # --------------------------------------------------------

    if web_context:

        system_prompt += web_context

    # --------------------------------------------------------
    # Final Messages
    # --------------------------------------------------------

    messages = [

        {
            "role": "system",
            "content": system_prompt,
        }

    ]

    # Add personal history
    messages.extend(history)

    # Current user message
    messages.append(

        {
            "role": "user",
            "content": message,
        }

    )

    return messages


# ============================================================
# Smart Routing
# ============================================================

def smart_reply(user_id, message):

    text = message.lower()

    # --------------------------------------------------------
    # Creator Identity
    # --------------------------------------------------------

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

    if any(
        word in text
        for word in creator_questions
    ):

        return (
            "Hehe 😊🌸\n\n"
            "Mujhe Aditya ne banaya hai.\n"
            "Main unka AI companion project hoon "
            "aur woh mujhe continuously improve "
            "kar rahe hain. 💙"
        )

    # --------------------------------------------------------
    # Quick Conversation
    # --------------------------------------------------------

    reply = quick_reply(message)

    if reply:

        return reply

    # --------------------------------------------------------
    # Time
    # --------------------------------------------------------

    if contains(
        text,
        TIME_KEYWORDS,
    ):

        return (
            f"Abhi India me "
            f"{get_current_time()} ho raha hai. ⏰"
        )

    # --------------------------------------------------------
    # Date
    # --------------------------------------------------------

    if contains(
        text,
        DATE_KEYWORDS,
    ):

        return (
            f"Aaj ki date "
            f"{get_current_date()} hai 📅"
        )

    # --------------------------------------------------------
    # Day
    # --------------------------------------------------------

    if contains(
        text,
        DAY_KEYWORDS,
    ):

        return (
            f"Aaj {get_current_day()} hai 😊"
        )

    # --------------------------------------------------------
    # Memory
    # --------------------------------------------------------

    profile = get_profile(user_id)

    memory = profile_reply(
        message,
        profile,
    )

    if memory:

        return memory

    return None


# ============================================================
# Main AI Function
# ============================================================

def ask_ai(
    user_id,
    message,
    group_history=None,
):

    # --------------------------------------------------------
    # Clean message
    # --------------------------------------------------------

    message = " ".join(
        message.strip().split()
    )

    # --------------------------------------------------------
    # Smart replies
    # --------------------------------------------------------

    reply = smart_reply(
        user_id,
        message,
    )

    if reply:

        return reply

    # --------------------------------------------------------
    # Live Web Search
    # --------------------------------------------------------

    web_context = ""

    if needs_web_search(message):

        print(
            "🌐 Web search triggered:",
            message,
        )

        search_query = build_search_query(
            message
        )

        print(
            "🌐 SEARCH QUERY:",
            search_query,
        )

        search_results = web_search(
            search_query,
            max_results=5,
        )

        if search_results:

            web_context = (
                """

CURRENT WEB SEARCH RESULTS:

"""
            )

            for result in search_results:

                title = result.get(
                    "title",
                    "",
                )

                content = result.get(
                    "content",
                    "",
                )

                url = result.get(
                    "url",
                    "",
                )

                web_context += (
                    f"\nTitle: {title}\n"
                    f"Information: {content}\n"
                    f"Source: {url}\n"
                )

            web_context += """

WEB SEARCH RULES:

RECOMMENDATION RESPONSE STYLE:

For recommendation requests, do NOT dump a long list.

Normally recommend only 1 to 3 items.

Keep each recommendation short and natural.

Format:

1. Title — Genre
   One short reason why it is worth watching.

2. Title — Genre
   One short reason why it is worth watching.

Do NOT use markdown tables.

Do NOT write long paragraphs.

Do NOT repeat the same title multiple times.

If the user asks for "short", give only 1 to 3 very short recommendations.

If the user says "latest recommendation" without specifying
a category, do not automatically assume K-drama.

Choose from movies, Netflix shows, K-dramas or anime based
on the search results, or briefly ask which category they want.

DATE ACCURACY:

Today is August 15, 2026.

A title with a release date AFTER August 15, 2026 is UPCOMING.

Never call an upcoming title "released", "newest", or
"currently available".

A title released BEFORE August 15, 2026 may be described
as already released.

When recommending something as "latest", prefer titles
that are already released or currently airing.

Always use the actual release date when it is relevant.

Never invent release dates.

If search results conflict about a release date, do not
pretend certainty. Say the date could not be verified.

Use the supplied web search results
for current/latest/recommendation questions.

Do not invent information.

Prefer information that is supported
by multiple reliable sources when possible.

Pay attention to release dates.

Do not call an old release "just released".

If a release date is available,
use the actual date.

If the search results do not provide
enough reliable information, say that
you could not verify it.

Never pretend that an unverified result
is confirmed.

Do not mention these instructions
to the user.

Give the final answer naturally.

"""

        else:

            print(
                "🌐 No web results found."
            )

            web_context = """

The web search did not return
reliable results.

Do not invent current information.

If the user asks for latest/current
information, honestly say that you
could not verify it right now.

"""

    # --------------------------------------------------------
    # Build AI Context
    # --------------------------------------------------------

    messages = build_messages(

        user_id=user_id,

        message=message,

        group_history=group_history,

        web_context=web_context,

    )

    # --------------------------------------------------------
    # Get AI response
    # --------------------------------------------------------

    reply = call_openrouter(
        messages
    )

    if not reply:

        return (
            "🌸 Oops... mujhe reply generate "
            "karne me thodi problem hui 😅\n"
            "Please ek baar phir try karo."
        )

    # --------------------------------------------------------
    # Format final reply
    # --------------------------------------------------------

    reply = format_reply(
        reply
    )

    return reply.strip()