from telegram import Update


def get_group_context(update: Update):

    chat = update.effective_chat

    user = update.effective_user

    return {

        "chat_id": chat.id,

        "chat_type": chat.type,

        "chat_title": getattr(chat, "title", None),

        "user_id": user.id,

        "username": user.username,

        "first_name": user.first_name,

    }


def is_group(update: Update):

    return update.effective_chat.type in (
        "group",
        "supergroup",
    )
