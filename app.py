import sqlite3

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from database.db import create_user, get_db, get_user_by_email, get_user_by_id, init_db, seed_db

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"

with app.app_context():
    init_db()
    seed_db()


@app.context_processor
def inject_current_user():
    user_id = session.get("user_id")
    return {"current_user": get_user_by_id(user_id) if user_id else None}


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not name or not email or not password or not confirm_password:
        flash("All fields are required.", "error")
        return render_template("register.html")

    if password != confirm_password:
        flash("Passwords do not match.", "error")
        return render_template("register.html")

    try:
        create_user(name, email, password)
    except sqlite3.IntegrityError:
        flash("Email already registered.", "error")
        return render_template("register.html")

    flash("Account created. Please sign in.", "success")
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    user = get_user_by_email(email)
    if user is None or not check_password_hash(user["password_hash"], password):
        flash("Invalid email or password.", "error")
        return render_template("login.html")

    session["user_id"] = user["id"]
    return redirect(url_for("landing"))


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("landing"))


@app.route("/profile")
def profile():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    profile_user = {
        "initials": "DU",
        "name": "Demo User",
        "email": "demo@spendly.com",
        "member_since": "August 2026",
    }
    stats = {
        "total_spent": 280.78,
        "transaction_count": 8,
        "top_category": "Food",
    }
    transactions = [
        {"date": "2026-08-08", "description": "Lunch", "category": "Food", "amount": 22.30},
        {"date": "2026-08-07", "description": "Misc", "category": "Other", "amount": 10.00},
        {"date": "2026-08-06", "description": "New shoes", "category": "Shopping", "amount": 60.00},
        {"date": "2026-08-05", "description": "Movie ticket", "category": "Entertainment", "amount": 15.99},
        {"date": "2026-08-04", "description": "Pharmacy", "category": "Health", "amount": 25.00},
    ]
    categories = [
        {"name": "Food", "total": 67.80, "percent": 24},
        {"name": "Bills", "total": 89.99, "percent": 32},
        {"name": "Transport", "total": 12.00, "percent": 4},
        {"name": "Health", "total": 25.00, "percent": 9},
        {"name": "Entertainment", "total": 15.99, "percent": 6},
        {"name": "Shopping", "total": 60.00, "percent": 21},
        {"name": "Other", "total": 10.00, "percent": 4},
    ]
    return render_template(
        "profile.html",
        profile_user=profile_user,
        stats=stats,
        transactions=transactions,
        categories=categories,
    )


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
