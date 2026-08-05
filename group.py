from telegram import Update


def is_group(update: Update):

    if update.effective_chat is None:
        return False

    return update.effective_chat.type in (
        "group",
        "supergroup",
    )


def should_reply(update: Update):

    # V3 Active Mode
    # Reply to every message in group

    return True