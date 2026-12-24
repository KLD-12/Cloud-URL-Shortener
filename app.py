import os
import secrets
import socket
import sqlite3
import string
from urllib.parse import urlparse

from flask import Flask, abort, redirect, render_template, request

app = Flask(__name__, template_folder=".")
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "links.db")
ALPHABET = string.ascii_letters + string.digits


def query(sql, args=()):
    """Run one SQL statement, commit it and return the rows."""
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    try:
        with con:
            return con.execute(sql, args).fetchall()
    finally:
        con.close()


query("""CREATE TABLE IF NOT EXISTS links (
    code TEXT PRIMARY KEY,
    url TEXT NOT NULL,
    clicks INTEGER NOT NULL DEFAULT 0,
    created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")


def is_valid(url):
    try:
        parts = urlparse(url)
    except ValueError:
        return False
    return parts.scheme in ("http", "https") and bool(parts.netloc)


def save(url):
    """Store the URL under a new random 6-character code."""
    while True:
        code = "".join(secrets.choice(ALPHABET) for _ in range(6))
        try:
            query("INSERT INTO links (code, url) VALUES (?, ?)", (code, url))
            return code
        except sqlite3.IntegrityError:
            continue  # code already taken, try another


@app.route("/", methods=["GET", "POST"])
def home():
    short = error = None
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if is_valid(url):
            short = request.host_url + save(url)
        else:
            error = "Enter a full link that starts with http:// or https://"
    links = query("SELECT * FROM links ORDER BY created DESC, rowid DESC LIMIT 20")
    return render_template("index.html", short=short, error=error, links=links)


@app.route("/<code>")
def follow(code):
    rows = query("SELECT url FROM links WHERE code = ?", (code,))
    if not rows:
        abort(404)
    query("UPDATE links SET clicks = clicks + 1 WHERE code = ?", (code,))
    return redirect(rows[0]["url"])


def free_port():
    """Return the first port this computer allows the app to use."""
    for port in (5000, 8000, 8080, 8765, 0):  # 0 = let the system pick one
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", port))
                return s.getsockname()[1]
            except OSError:
                continue
    raise SystemExit("No free port found.")


if __name__ == "__main__":
    port = 8765
    print(f"Open http://127.0.0.1:{port} in your browser")
    app.run(port=port)
