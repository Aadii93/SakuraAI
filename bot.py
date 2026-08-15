from turtle import update

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)

import asyncio
import signal
import traceback

from config import BOT_TOKEN

from ai import ask_ai

from memory import add_message

from extractor import extract_profile

from profile import (
    create_user,
    update_profile,
)

from decision_engine import should_reply

from conversation_tracker import (
    add_group_message,
    get_group_history,
)

from group_engine import (
    is_group,
)

def should_sakura_reply_in_group(message, group_history):
    """
    Decide whether Sakura should reply to a group message.
    """

    text = message.strip().lower()

    if not text:
        return False

    # Directly talking to Sakura
    direct_keywords = [
        "sakura",
        "sakura ai",
        "hey sakura",
        "hii sakura",
        "hi sakura",
    ]

    if any(keyword in text for keyword in direct_keywords):
        return True

    # Questions should get higher priority
    question_words = [
        "kya",
        "kaise",
        "kyu",
        "kyun",
        "kaun",
        "kab",
        "kahan",
        "batao",
        "suggest",
        "recommend",
        "recommendation",
        "idea",
        "joke",
        "movie",
        "anime",
        "kdrama",
        "horror",
    ]

    if "?" in text:
        return True

    if any(word in text for word in question_words):
        return True

    # Very short / reaction messages
    ignored = {
        "ok",
        "okay",
        "okk",
        "hmm",
        "hm",
        "haan",
        "han",
        "acha",
        "accha",
        "nice",
        "thanks",
        "thank you",
        "👍",
        "👌",
        "😂",
        "🤣",
        "❤️",
        "❤",
    }

    if text in ignored:
        return False

    # Don't automatically answer every ordinary message.
    # For now, let meaningful messages through only when
    # there is recent Sakura-related conversation.
    if group_history:

        recent_text = " ".join(
            item.get("message", "").lower()
            for item in group_history[-5:]
        )

        if any(
            keyword in recent_text
            for keyword in direct_keywords
        ):
            return True

    return False

async def chat(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    if update.message is None:
        return

    if not update.message.text:
        return

    user = update.message.from_user

    user_id = user.id
    username = user.username
    first_name = user.first_name
    last_name = user.last_name

    message = " ".join(
        update.message.text.strip().split()
    )

    # ============================
    # Reply Decision
    # ============================

    group_mode = is_group(update)

    if not group_mode:

    # Private chat
     if not should_reply(message):
        return

    # Create user
    create_user(
        user_id=user_id,
        username=username,
        first_name=first_name,
        last_name=last_name,
    )

    # Save user message
    add_message(
        user_id,
        "user",
        message,
    )

    # Track group conversation
    group_history = None

    if group_mode:

     add_group_message(
        chat_id=update.effective_chat.id,
        username=first_name,
        message=message,
    )

    group_history = get_group_history(
        update.effective_chat.id
    )

    if group_mode:

     if not should_sakura_reply_in_group(
        message,
        group_history,
    ):
        return

    # Extract profile
    profile_data = extract_profile(message)

    for key, value in profile_data.items():

        update_profile(
            user_id,
            key,
            value,
        )

     # Show typing animation
    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action=ChatAction.TYPING,
    )

    try:

        # Generate AI reply
        reply = ask_ai(
    user_id=user_id,
    message=message,
    group_history=group_history,
)

        # Safety check
        if not reply:
            reply = (
                "🌸 Oops... mujhe reply generate karne me problem hui."
            )

        reply = reply.strip()

        # Save AI reply
        add_message(
            user_id,
            "assistant",
            reply,
        )

        # Send reply
        await update.message.reply_text(reply)

    except Exception:

        print("=" * 60)
        traceback.print_exc()
        print("=" * 60)

        await update.message.reply_text(
            "🌸 Oops... mujhe thoda sa issue aa gaya 😅\n"
            "Please ek baar phir try karo."
        )       

async def main():

    app = (
        Application
        .builder()
        .token(BOT_TOKEN)
        .build()
    )

    # Text Messages
    app.add_handler(

        MessageHandler(

            filters.TEXT
            & ~filters.COMMAND,

            chat,

        )

    )

    print("=" * 50)
    print("🌸 Sakura AI V6 Started Successfully")
    print("🚀 Community AI Mode Enabled")
    print("=" * 50)

    stop_event = asyncio.Event()

    loop = asyncio.get_running_loop()

    def _request_stop():
        print("🌸 Shutdown signal received, stopping bot gracefully...")
        stop_event.set()

    for sig in (signal.SIGTERM, signal.SIGINT):
        try:
            loop.add_signal_handler(sig, _request_stop)
        except (NotImplementedError, AttributeError):
            signal.signal(sig, lambda *_: _request_stop())

    async with app:

        await app.updater.start_polling(
            drop_pending_updates=True,
            allowed_updates=Update.ALL_TYPES,
        )

        await app.start()

        try:
            await stop_event.wait()

        finally:
            print("🌸 Stopping updater and application...")
            await app.updater.stop()
            await app.stop()

    print("🌸 Sakura AI stopped cleanly")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        pass
