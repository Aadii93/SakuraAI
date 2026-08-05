from database import get_connection


ALLOWED_FIELDS = {
    "name",
    "favourite_anime",
    "favourite_color",
    "goal",
    "language",
}


def create_user(user_id, username=None, first_name=None, last_name=None):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT OR IGNORE INTO users
        (user_id, username, first_name, last_name)
        VALUES (?, ?, ?, ?)
        """,
        (
            user_id,
            username,
            first_name,
            last_name,
        ),
    )

    conn.commit()
    conn.close()


def update_profile(user_id, key, value):

    if key not in ALLOWED_FIELDS:
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"""
        UPDATE users
        SET {key} = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE user_id = ?
        """,
        (
            value,
            user_id,
        ),
    )

    conn.commit()
    conn.close()


def get_profile(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE user_id = ?
        """,
        (user_id,),
    )

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return {}

    return dict(row)


def profile_exists(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT 1
        FROM users
        WHERE user_id = ?
        LIMIT 1
        """,
        (user_id,),
    )

    exists = cursor.fetchone() is not None

    conn.close()

    return exists


def get_value(user_id, key):

    if key not in ALLOWED_FIELDS:
        return None

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"""
        SELECT {key}
        FROM users
        WHERE user_id = ?
        """,
        (user_id,),
    )

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return None

    return row[key]


def delete_profile(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM users
        WHERE user_id = ?
        """,
        (user_id,),
    )

    conn.commit()
    conn.close()


def get_all_profiles():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return [dict(row) for row in rows]