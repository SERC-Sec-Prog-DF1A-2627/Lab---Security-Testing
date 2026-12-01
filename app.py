"""Routes for Secure Support Desk. Run with the Flask CLI in a private workspace."""

import os
import random
import secrets
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, session, url_for
from flask_wtf.csrf import CSRFError, CSRFProtect
from werkzeug.security import check_password_hash

import database
from validation import MAX_QUERY_LENGTH, validate_description, validate_title


def can_view_ticket(ticket, viewer_id):
    """Apply the ticket ownership policy before rendering any ticket content."""
    # Exercise 1: deny by default until the comparison is implemented.
    return False


def create_app(test_config=None):
    app = Flask(__name__)
    demo_path = Path(app.instance_path) / "support-desk.sqlite3"
    app.config.from_mapping(
        DATABASE=demo_path,
        # Each launch has a fresh development key. Existing sessions then expire.
        SECRET_KEY=secrets.token_hex(32),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        # Codespaces previews use HTTPS. Loopback development uses HTTP.
        SESSION_COOKIE_SECURE=os.environ.get("CODESPACES") == "true",
        MAX_CONTENT_LENGTH=16_384,
    )
    if test_config is not None:
        app.config.update(test_config)
    path = Path(app.config["DATABASE"])
    database.initialise(path)
    CSRFProtect(app)

    @app.after_request
    def response_headers(response):
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'none'; style-src 'self'; form-action 'self'; "
            "base-uri 'none'; frame-ancestors 'none'"
        )
        return response

    @app.get("/")
    def index():
        return redirect(url_for("tickets"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "GET":
            return render_template("login.html")

        name = request.form.get("username", "").strip().lower()
        value = request.form.get("password", "")
        session.clear()
        user = database.get_user(path, name) if 0 < len(name) <= 64 else None
        if user is None or len(value) > 128 or not check_password_hash(
            user["password_hash"], value
        ):
            return render_template("login.html", error="Invalid username or password."), 401

        # Flask signs the session cookie; store only the fictional account ID.
        session["user_id"] = user["id"]
        return redirect(url_for("tickets"))

    @app.post("/logout")
    def logout():
        if session.get("user_id") is None:
            return redirect(url_for("login"))
        session.clear()
        return redirect(url_for("login"))

    @app.get("/tickets")
    def tickets():
        viewer_id = session.get("user_id")
        if viewer_id is None:
            return redirect(url_for("login"))

        query = request.args.get("q", "").strip()
        if len(query) > MAX_QUERY_LENGTH:
            return render_template(
                "tickets.html", tickets=[], query="", error="Search is limited to 80 characters."
            ), 400
        rows = database.search_tickets(path, viewer_id, query)
        # Decorative copy only. This choice has no role in authorisation.
        greeting = random.choice(("Select a ticket to read it.", "Use search to find a ticket."))
        return render_template("tickets.html", tickets=rows, query=query, greeting=greeting)

    @app.get("/tickets/<int:ticket_id>")
    def ticket_detail(ticket_id):
        viewer_id = session.get("user_id")
        if viewer_id is None:
            return redirect(url_for("login"))

        ticket = database.get_ticket(path, ticket_id)
        if ticket is None:
            abort(404)
        if not can_view_ticket(ticket, viewer_id):
            abort(403)
        return render_template("ticket.html", ticket=ticket)

    @app.route("/tickets/new", methods=["GET", "POST"])
    def create_ticket():
        viewer_id = session.get("user_id")
        if viewer_id is None:
            return redirect(url_for("login"))
        if request.method == "GET":
            return render_template("create_ticket.html")

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        if not (validate_title(title) and validate_description(description)):
            return render_template(
                "create_ticket.html",
                error="Enter a title of 1–60 characters and a description of 1–500 characters.",
            ), 400

        # The session supplies owner_id. The form supplies only title and description.
        ticket_id = database.add_ticket(path, viewer_id, title, description)
        return redirect(url_for("ticket_detail", ticket_id=ticket_id), code=303)

    @app.errorhandler(CSRFError)
    def form_error(_error):
        return render_template(
            "error.html", message="Form verification failed. Reload the form and try again."
        ), 400

    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("error.html", message="Access denied."), 403

    @app.errorhandler(404)
    def missing(_error):
        return render_template("error.html", message="Page not found."), 404

    @app.errorhandler(413)
    def too_large(_error):
        return render_template("error.html", message="Request too large."), 413

    @app.errorhandler(500)
    def internal_error(_error):
        return render_template("error.html", message="Something went wrong."), 500

    @app.cli.command("reset-demo")
    def reset_demo():
        """Restore the seed records in the marked local teaching database."""
        database.initialise(path, reset=True)
        print("Restored fictional users and tickets 1–3.")

    return app
