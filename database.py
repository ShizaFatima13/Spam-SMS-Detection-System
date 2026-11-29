
import sqlite3


class DatabaseManager:

    def __init__(self, db_name="spam_detection.db"):
        self.db_name = db_name

    def connect(self):
        connection = sqlite3.connect(self.db_name)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def create_tables(self):

        connection = self.connect()
        cursor = connection.cursor()

        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

        # Prediction history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                message TEXT NOT NULL,
                result TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT '',
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # Add timestamp column to an existing database if needed
        cursor.execute("PRAGMA table_info(predictions)")
        columns = [column[1] for column in cursor.fetchall()]

        if "created_at" not in columns:

            cursor.execute("""
                ALTER TABLE predictions
                ADD COLUMN created_at TEXT NOT NULL DEFAULT ''
            """)

        # Mark older records whose actual timestamps were not stored
        cursor.execute("""
            UPDATE predictions
            SET created_at = 'Not available'
            WHERE created_at = ''
        """)

        connection.commit()
        connection.close()

    def save_prediction(self, user_id, message, result):

        connection = self.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO predictions
            (user_id, message, result, created_at)
            VALUES (?, ?, ?, datetime('now', 'localtime'))
            """,
            (user_id, message, result)
        )

        connection.commit()
        connection.close()
