from collections import defaultdict

# Community memory
COMMUNITY_MEMORY = defaultdict(dict)


def remember(chat_id, key, value):

    COMMUNITY_MEMORY[chat_id][key] = value


def recall(chat_id, key, default=None):

    return COMMUNITY_MEMORY[chat_id].get(
        key,
        default,
    )


def get_memory(chat_id):

    return COMMUNITY_MEMORY[chat_id]


def clear_memory(chat_id):

    COMMUNITY_MEMORY.pop(chat_id, None)