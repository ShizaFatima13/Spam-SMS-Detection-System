
import sqlite3
import hashlib
import secrets

from database import DatabaseManager


class AuthManager:

    def __init__(self):
        self.db = DatabaseManager()

    def hash_password(self, password):

        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            200000
        )

        return salt + ":" + password_hash.hex()

    def verify_password(self, password, stored_hash):

        salt, original_hash = stored_hash.split(":")

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            200000
        )

        return secrets.compare_digest(
            new_hash.hex(),
            original_hash
        )

    def signup(self, username, email, password):

        connection = self.db.connect()
        cursor = connection.cursor()

        password_hash = self.hash_password(password)

        try:
            cursor.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                (username, email, password_hash)
            )

            connection.commit()
            return True, "Account created successfully!"

        except sqlite3.IntegrityError:
            return False, "Username or email already exists."

        finally:
            connection.close()

    def login(self, email, password):

        connection = self.db.connect()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, username, password_hash FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()
        connection.close()

        if user is None:
            return None

        user_id, username, stored_hash = user

        if self.verify_password(password, stored_hash):
            return {"id": user_id, "username": username}

        return None
