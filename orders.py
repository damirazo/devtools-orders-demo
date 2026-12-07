"""Small order service. Data lives only for the lifetime of the connection."""

import sqlite3


def connect():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            request_id TEXT NOT NULL UNIQUE
        );
        CREATE TABLE lines (
            order_id INTEGER NOT NULL REFERENCES orders(id),
            sku TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK (quantity > 0)
        );
    """)
    return db


def get_order(db, order_id):
    return db.execute(
        "SELECT sku, quantity FROM lines WHERE order_id = ? ORDER BY sku", (order_id,)
    ).fetchall()
