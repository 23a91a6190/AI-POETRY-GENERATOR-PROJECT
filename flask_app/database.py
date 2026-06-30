import sqlite3

DATABASE_NAME = "poems.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS poems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            theme TEXT NOT NULL,
            emotion TEXT NOT NULL,
            style TEXT NOT NULL,
            length TEXT NOT NULL,
            poem TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_poem(theme, emotion, style, length, poem):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO poems
        (
            theme,
            emotion,
            style,
            length,
            poem
        )
        VALUES (?, ?, ?, ?, ?)
    """, (theme, emotion, style, length, poem))

    connection.commit()
    connection.close()


def get_all_poems():

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM poems
        ORDER BY id DESC
    """)

    poems = cursor.fetchall()

    connection.close()

    return poems


def clear_history():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM poems")

    connection.commit()
    connection.close()


def delete_poem(poem_id):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM poems WHERE id = ?",
        (poem_id,)
    )

    connection.commit()
    connection.close()