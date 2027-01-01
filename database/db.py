import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT    NOT NULL,
    email         TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    created_at  TEXT    DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS expenses (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER NOT NULL,
    amount      REAL    NOT NULL,
    category    TEXT    NOT NULL,
    date        TEXT    NOT NULL,
    description TEXT,
    created_at  TEXT    DEFAULT (datetime('now')),
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);
"""


def get_db():
    """Return a SQLite connection bound to the current app context.

    The connection uses ``sqlite3.Row`` as its row factory and has foreign
    key enforcement enabled.
    """
    if "db" not in g:
        db = sqlite3.connect(current_app.config.get("DATABASE", "database/spendly.db"))
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        g.db = db
    return g.db


def close_db(exception=None):
    """Close the database connection stored in the app context."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create all application tables if they do not already exist."""
    db = get_db()
    db.executescript(SCHEMA)
    db.commit()


def seed_db():
    """Insert a small set of sample data for development."""
    from werkzeug.security import generate_password_hash

    db = get_db()

    existing = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if existing:
        return

    db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", generate_password_hash("demo123")),
    )
    user_id = db.execute("SELECT last_insert_rowid()").fetchone()[0]

    sample_expenses = [
        (user_id, 250.00, "Food", "2025-01-05", "Lunch with colleagues"),
        (user_id, 1200.00, "Transport", "2025-01-08", "Monthly metro pass"),
        (user_id, 800.00, "Shopping", "2025-01-12", "Winter jacket"),
        (user_id, 150.00, "Entertainment", "2025-01-15", "Movie tickets"),
        (user_id, 60.00, "Food", "2025-01-18", "Coffee"),
        (user_id, 450.00, "Bills", "2025-01-20", "Electricity and water"),
        (user_id, 200.00, "Health", "2025-01-22", "Pharmacy and vitamins"),
        (user_id, 95.00, "Other", "2025-01-25", "Misc supplies"),
    ]
    db.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) "
        "VALUES (?, ?, ?, ?, ?)",
        sample_expenses,
    )
    db.commit()
