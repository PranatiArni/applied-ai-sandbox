"""Tiny Flask app — applied-ai-sandbox.

Each task in tasks/ asks you to add or fix one piece. The tests in tests/
describe exactly what "done" means.
"""
from __future__ import annotations

from flask import Flask, render_template, request, redirect, url_for


def parse_tags(raw: str | None) -> list[str]:
    """Turn a comma-separated tag string into a clean list.

    Trims whitespace, drops empties, lowercases, dedupes (first-seen wins).
    """
    if not raw:
        return []
    seen: set[str] = set()
    out: list[str] = []
    for token in raw.split(","):
        tag = token.strip().lower()
        if tag and tag not in seen:
            seen.add(tag)
            out.append(tag)
    return out


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "sandbox-not-a-real-secret"

    # In-memory store for the sandbox. Resets on every restart, which is
    # fine for practice. Real apps use a database.
    app.notes: list[dict] = []  # type: ignore[attr-defined]

    @app.route("/")
    def home():
        return render_template("home.html", notes=app.notes)

    @app.route("/notes")
    def list_notes():
        q = (request.args.get("q") or "").strip()
        if q:
            needle = q.lower()
            notes = [
                n for n in app.notes
                if needle in (n.get("title") or "").lower()
                or needle in (n.get("body") or "").lower()
            ]
        else:
            notes = list(app.notes)
        return render_template("notes_list.html", notes=notes, q=q)

    @app.route("/notes/new", methods=["GET", "POST"])
    def new_note():
        if request.method == "POST":
            title = (request.form.get("title") or "").strip()
            body = (request.form.get("body") or "").strip()
            tags = parse_tags(request.form.get("tags"))
            # TASK 01 will add validation here.
            app.notes.append({"title": title, "body": body, "tags": tags})
            return redirect(url_for("home"))
        return render_template("new_note.html")

    # TASK 02 will add a /notes/<idx>/delete route here.

    return app


if __name__ == "__main__":
    create_app().run(debug=True, port=5000)
