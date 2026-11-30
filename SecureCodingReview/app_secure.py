"""Remediated version of the local training app."""

import os
import re
import sqlite3
from pathlib import Path

from flask import Flask, abort, g, request

app = Flask(__name__)
DATABASE = Path(__file__).with_name("products.db")
ALLOWED_CATEGORIES = {"accessories", "display"}


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DATABASE) as db:
        db.execute(
            """CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL
            )"""
        )
        count = db.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count == 0:
            db.executemany(
                "INSERT INTO products (name, category) VALUES (?, ?)",
                [
                    ("Keyboard", "accessories"),
                    ("Monitor", "display"),
                    ("Mouse", "accessories"),
                ],
            )


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Content-Security-Policy"] = "default-src 'self'; object-src 'none'; frame-ancestors 'none'"
    return response


@app.get("/")
def index():
    # Flask/Jinja autoescaping is enabled for HTML templates. This endpoint
    # returns JSON, so the user-controlled value is encoded as JSON data.
    from flask import jsonify
    term = request.args.get("q", "")
    if len(term) > 100:
        abort(400, description="Search term is too long")
    return jsonify({"message": "Training Store", "search_term": term})


@app.get("/search")
def search():
    from flask import jsonify
    category = request.args.get("category", "")
    if not re.fullmatch(r"[a-z]{3,20}", category):
        abort(400, description="Invalid category")
    if category not in ALLOWED_CATEGORIES:
        abort(400, description="Unsupported category")

    # Parameterized SQL keeps user input separate from the SQL statement.
    rows = get_db().execute(
        "SELECT id, name, category FROM products WHERE category = ?",
        (category,),
    ).fetchall()
    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    init_db()
    # Localhost only. Debug mode is disabled.
    app.run(host="127.0.0.1", port=5002, debug=False)
