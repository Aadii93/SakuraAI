from config import MAX_HISTORY
from database import get_connection


def add_message(user_id: int, role: str, message: str):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats (user_id, role, message)
        VALUES (?, ?, ?)
        """,
        (user_id, role, message),
    )

    # Keep only latest MAX_HISTORY messages
    cursor.execute(
        """
        DELETE FROM chats
        WHERE user_id = ?
        AND id NOT IN (
            SELECT id
            FROM chats
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
        )
        """,
        (user_id, user_id, MAX_HISTORY),
    )

    conn.commit()
    conn.close()


def get_history(user_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT role, message
        FROM chats
        WHERE user_id = ?
        ORDER BY id ASC
        """,
        (user_id,),
    )

    rows = cursor.fetchall()

    conn.close()

    history = []

    for row in rows:
        history.append(
            {
                "role": row["role"],
                "content": row["message"],
            }
        )

    return history


def clear_history(user_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM chats
        WHERE user_id = ?
        """,
        (user_id,),
    )

    conn.commit()
    conn.close()


def history_exists(user_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT 1
        FROM chats
        WHERE user_id = ?
        LIMIT 1
        """,
        (user_id,),
    )

    exists = cursor.fetchone() is not None

    conn.close()

    return exists


def delete_history(user_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM chats
        WHERE user_id = ?
        """,
        (user_id,),
    )

    conn.commit()
    conn.close()