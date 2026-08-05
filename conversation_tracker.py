from collections import defaultdict, deque

# Har group ki last 20 messages
GROUP_HISTORY = defaultdict(lambda: deque(maxlen=20))


def add_group_message(chat_id, username, message):

    GROUP_HISTORY[chat_id].append(
        {
            "user": username,
            "message": message,
        }
    )


def get_group_history(chat_id):

    return list(
        GROUP_HISTORY[chat_id]
    )


def clear_group(chat_id):

    GROUP_HISTORY.pop(chat_id, None)