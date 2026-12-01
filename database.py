"""SQLite setup and queries for the fictional Support Desk."""

import sqlite3
from contextlib import closing

from werkzeug.security import generate_password_hash

# Published classroom fixtures. The database stores only password hashes.
DEMO_USERS = (
    (1, "alice", "support-alice-lab"),
    (2, "bob", "support-bob-lab"),
)
DEMO_TICKETS = (
    (1, 1, "Laptop battery", "Battery drains during seminars."),
    (2, 1, "Printer queue", "The shared printer reports a paused queue."),
    (3, 2, "Laptop loan", "A loan device is needed for the lab."),
)

SCHEMA = (
    """CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL
    )""",
    """CREATE TABLE tickets (
        id INTEGER PRIMARY KEY,
        owner_id INTEGER NOT NULL REFERENCES users(id),
        title TEXT NOT NULL,
        description TEXT NOT NULL
    )""",
)
# Marks the SQLite file as belonging to this exercise.
DEMO_DATABASE_ID = 1462841668


def connect(path):
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialise(path, *, reset=False):
    """Seed a new database, or explicitly reset the marked demo database."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(connect(path)) as connection, connection:
        connection.execute("BEGIN IMMEDIATE")
        database_id = connection.execute("PRAGMA application_id").fetchone()[0]
        if database_id == DEMO_DATABASE_ID:
            if not reset:
                return
            connection.execute("DELETE FROM tickets")
            connection.execute("DELETE FROM users")
        else:
            existing = connection.execute(
                "SELECT name FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%'"
            ).fetchone()
            if database_id != 0 or existing is not None:
                raise ValueError("Refusing to replace an unrelated database.")
            for statement in SCHEMA:
                connection.execute(statement)
            connection.execute("PRAGMA application_id = 1462841668")

        connection.executemany(
            "INSERT INTO users (id, username, password_hash) VALUES (?, ?, ?)",
            [(user_id, name, generate_password_hash(value))
             for user_id, name, value in DEMO_USERS],
        )
        connection.executemany(
            "INSERT INTO tickets (id, owner_id, title, description) VALUES (?, ?, ?, ?)",
            DEMO_TICKETS,
        )


def get_user(path, username):
    with closing(connect(path)) as connection:
        return connection.execute(
            "SELECT id, password_hash FROM users WHERE username = ?", (username,)
        ).fetchone()


def get_ticket(path, ticket_id):
    with closing(connect(path)) as connection:
        return connection.execute(
            "SELECT id, owner_id, title, description FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()


def search_tickets(path, owner_id, query):
    # The placeholders bind the two values separately from the SQL statement.
    # An empty query matches every title belonging to this owner.
    statement = """
        SELECT id, title FROM tickets
        WHERE owner_id = ? AND instr(lower(title), lower(?)) > 0
        ORDER BY id
    """
    with closing(connect(path)) as connection:
        return connection.execute(statement, (owner_id, query)).fetchall()


def add_ticket(path, owner_id, title, description):
    with closing(connect(path)) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO tickets (owner_id, title, description) VALUES (?, ?, ?)",
            (owner_id, title, description),
        )
        return cursor.lastrowid
