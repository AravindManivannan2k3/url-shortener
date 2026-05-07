import string
import random
from flask import Flask, request, jsonify, redirect, abort
from database import init_db, get_db

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "URL Shortener API",
        "endpoints": {
            "POST /shorten": "Shorten a URL",
            "GET /<code>": "Redirect to original URL",
            "GET /info/<code>": "Get link info",
            "GET /urls": "List all links",
            "DELETE /<code>": "Delete a link"
        }
    })

def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))

# ... rest of the file unchanged


@app.route("/shorten", methods=["POST"])
def shorten():
    data = request.get_json()
    if not data or "url" not in data:
        return jsonify({"error": "Missing 'url' in request body"}), 400

    original_url = data["url"]
    custom_code = data.get("code")

    db = get_db()

    if custom_code:
        existing = db.execute(
            "SELECT code FROM urls WHERE code = ?", (custom_code,)
        ).fetchone()
        if existing:
            return jsonify({"error": "Custom code already taken"}), 409
        code = custom_code
    else:
        # Check if this URL was already shortened
        row = db.execute(
            "SELECT code FROM urls WHERE original_url = ?", (original_url,)
        ).fetchone()
        if row:
            code = row["code"]
        else:
            code = generate_code()
            while db.execute("SELECT code FROM urls WHERE code = ?", (code,)).fetchone():
                code = generate_code()

    db.execute(
        "INSERT OR IGNORE INTO urls (code, original_url) VALUES (?, ?)",
        (code, original_url),
    )
    db.commit()

    short_url = request.host_url + code
    return jsonify({"short_url": short_url, "code": code, "original_url": original_url}), 201


@app.route("/<code>", methods=["GET"])
def redirect_to_url(code):
    db = get_db()
    row = db.execute(
        "SELECT original_url FROM urls WHERE code = ?", (code,)
    ).fetchone()
    if not row:
        abort(404)
    return redirect(row["original_url"], code=302)


@app.route("/info/<code>", methods=["GET"])
def get_info(code):
    db = get_db()
    row = db.execute(
        "SELECT code, original_url, created_at FROM urls WHERE code = ?", (code,)
    ).fetchone()
    if not row:
        return jsonify({"error": "Short code not found"}), 404
    return jsonify(dict(row))


@app.route("/urls", methods=["GET"])
def list_urls():
    db = get_db()
    rows = db.execute(
        "SELECT code, original_url, created_at FROM urls ORDER BY created_at DESC"
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/<code>", methods=["DELETE"])
def delete_url(code):
    db = get_db()
    result = db.execute("DELETE FROM urls WHERE code = ?", (code,))
    db.commit()
    if result.rowcount == 0:
        return jsonify({"error": "Short code not found"}), 404
    return jsonify({"message": f"Code '{code}' deleted successfully"})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
