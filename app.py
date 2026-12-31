
import os
import time

import psycopg
from flask import Flask, jsonify, request
from psycopg.rows import dict_row

app = Flask(__name__)

# Read database connection from environment variables
DATABASE_URL = os.getenv("DATABASE_URL")


# Connect to PostgreSQL
def get_connection():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not configured")

    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row
    )


# Create the notes table if it does not exist
def init_db():
    max_retries = 10

    for attempt in range(1, max_retries + 1):
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute("""
                        CREATE TABLE IF NOT EXISTS notes (
                            id SERIAL PRIMARY KEY,
                            content TEXT NOT NULL,
                            created_at TIMESTAMPTZ DEFAULT NOW()
                        )
                    """)

            print("Database connected. Notes table is ready.")
            return

        except psycopg.OperationalError as error:
            print(
                f"Database not ready. Attempt "
                f"{attempt}/{max_retries}: {error}"
            )

            if attempt == max_retries:
                raise RuntimeError(
                    "Could not connect to PostgreSQL"
                ) from error

            time.sleep(3)


# Route 1: Welcome message
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Tiny Notes App!"
    })


# Route 2: Retrieve notes from PostgreSQL
@app.route("/notes", methods=["GET"])
def get_notes():
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(
            "SELECT id, content FROM notes ORDER BY id"
        )
        notes = cursor.fetchall()

    return jsonify(notes)


# Route 3: Create a new note
@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True)

    # Reject invalid or missing JSON
    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must contain valid JSON"
        }), 400

    # Check that content exists
    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify({
            "error": "Note content is required and cannot be empty"
        }), 400

    # Save valid note to PostgreSQL
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(
            """
                INSERT INTO notes (content)
                VALUES (%s)
                RETURNING id, content
                """,
            (content.strip(),)
        )

        note = cursor.fetchone()

    return jsonify(note), 201


# Route 4: Health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok"
    })


if __name__ == "__main__":
    # Wait for PostgreSQL and initialize the database
    init_db()

    # Listen on all network interfaces
    app.run(host="0.0.0.0", port=8000)
