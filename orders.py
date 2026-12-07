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


def create_order(db, request_id, items):
    cursor = db.execute("INSERT INTO orders(request_id) VALUES (?)", (request_id,))
    order_id = cursor.lastrowid
    db.commit()
    for sku, quantity in items:
        db.execute(
            "INSERT INTO lines VALUES (?, ?, ?)", (order_id, sku, quantity)
        )
        db.commit()
    return order_id


def list_orders(db):
    result = []
    for (order_id,) in db.execute("SELECT id FROM orders ORDER BY id"):
        result.append((order_id, get_order(db, order_id)))
    return result
