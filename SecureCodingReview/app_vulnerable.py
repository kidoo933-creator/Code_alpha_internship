"""Intentionally vulnerable training app. LOCAL LAB ONLY.

Do not deploy, expose, or use with real users or real data.
Run only on 127.0.0.1.
"""

from flask import Flask, request

app = Flask(__name__)
PRODUCTS = [
    {"id": 1, "name": "Keyboard", "category": "accessories"},
    {"id": 2, "name": "Monitor", "category": "display"},
    {"id": 3, "name": "Mouse", "category": "accessories"},
]


@app.get("/")
def index():
    term = request.args.get("q", "")
    # FINDING: user input is interpolated into HTML without contextual escaping.
    return f"<h1>Training Store</h1><p>Search term: {term}</p>"


@app.get("/search")
def search():
    category = request.args.get("category", "")
    # FINDING: unsafe string construction illustrates SQL injection risk.
    # This is a deliberately simplified example; no real database is connected.
    simulated_query = "SELECT * FROM products WHERE category = '" + category + "'"
    return {"query_for_review": simulated_query, "training_data": PRODUCTS}


if __name__ == "__main__":
    # Localhost binding is intentional; do not change to 0.0.0.0.
    app.run(host="127.0.0.1", port=5001, debug=False)
