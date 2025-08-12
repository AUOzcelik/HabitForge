from flask import Flask, render_template, request, redirect, session, url_for
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from cs50 import SQL
from datetime import date, timedelta

from helpers import apology, login_required

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///habits.db")


@app.route("/")
@login_required
def index():
    """
    Displays all habits for the logged-in user

    """
    habits = db.execute("""
        SELECT id, name, priority, streak, last_completed
        FROM habits
        WHERE user_id = ?
        ORDER BY
            CASE priority
                WHEN 'High' THEN 1
                WHEN 'Medium' THEN 2
                WHEN 'Low' THEN 3
            END,
            name
    """, session["user_id"])

    today = str(date.today())

    for habit in habits:
        habit["completed"] = (habit["last_completed"] == today)

    return render_template("index.html", habits=habits)


@app.route("/register", methods=["GET", "POST"])
def register():
    """
    Handle registration form and insert into users table

    """
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')
        confirmation = request.form.get('confirmation')

        if not username:
            return apology("Username cannot be empty")

        if not password:
            return apology("Password cannot be empty")

        if not confirmation:
            return apology("Confirmation cannot be empty")

        if password != confirmation:
            return apology("Password and confirmation should be the same")

        try:
            db.execute('INSERT INTO users (username, hash) VALUES (?, ?)',
                       username, generate_password_hash(password))
            return redirect("/")
        except:
            return apology("Username already exists")

    else:
        return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """
    Logic for this route function was inspired from cs50 finance problem
    However, it is still written by hand

    """
    """
    Handles login authentication

    """
    session.clear()

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if not username:
            return apology("must provide username")

        elif not password:
            return apology("must provide password")

        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", username
        )

        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], password
        ):
            return apology("invalid username and/or password")

        session["user_id"] = rows[0]["id"]

        return redirect("/")
    else:
        return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    """
    Clear session and redirect to login

    """
    session.clear()
    return redirect("/")


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    """
    Add new habit with color tag

    """
    if request.method == "POST":
        name = request.form.get("name")
        priority = request.form.get("priority")

        if not name:
            return apology("Habit name cannot be empty")

        db.execute(
            "INSERT INTO habits (user_id, name, priority) VALUES (?, ?, ?)",
            session["user_id"], name, priority
        )

        return redirect("/")

    else:
        return render_template("add.html")


@app.route("/edit/<int:habit_id>", methods=["GET", "POST"])
@login_required
def edit(habit_id):
    """
    Edit habit name/color

    """
    if request.method == "POST":
        name = request.form.get("name")
        priority = request.form.get("priority")

        if not name or not priority:
            return apology("All fields are required")

        db.execute(
            "UPDATE habits SET name = ?, priority = ? WHERE id = ? AND user_id = ?",
            name, priority, habit_id, session["user_id"]
        )

        return redirect("/")

    else:
        habit = db.execute(
            "SELECT * FROM habits WHERE id = ? AND user_id = ?",
            habit_id, session["user_id"]
        )
        if not habit:
            return apology("Habit not found")
        return render_template("edit.html", habit=habit[0])



@app.route("/delete/<int:habit_id>", methods=["POST"])
@login_required
def delete(habit_id):
    """
    Delete habit and its completions

    """
    if request.method == "POST":
        db.execute("DELETE FROM completions WHERE habit_id = ? AND user_id = ?",
                   habit_id, session["user_id"])
        db.execute("DELETE FROM habits WHERE id = ? AND user_id = ?",
                   habit_id, session["user_id"])
        return redirect("/")

    else:
        habit = db.execute("SELECT * FROM habits WHERE id = ? AND user_id = ?",
                           habit_id, session["user_id"])
        if not habit:
            return apology("Habit not found")
        return render_template("delete.html", habit=habit[0])


@app.route("/complete/<int:habit_id>", methods=["POST"])
@login_required
def complete(habit_id):
    """
    Mark habit as completed for today

    """
    habit = db.execute("SELECT * FROM habits WHERE id = ? AND user_id = ?",
                       habit_id, session["user_id"])[0]
    today = date.today()

    if not habit["last_completed"] == str(today):
        if habit["last_completed"] == str(today - timedelta(days=1)):
            new_streak = habit["streak"] + 1
        else:
            new_streak = 1

        db.execute(
            "UPDATE habits SET streak = ?, last_completed = ? WHERE id = ? AND user_id = ?",
            new_streak, today, habit_id, session["user_id"]
        )

        db.execute(
            "INSERT INTO completions (habit_id, user_id, date) VALUES (?, ?, ?)",
            habit_id, session["user_id"], today
        )

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
