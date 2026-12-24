import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required

# Configure application
app = Flask(__name__)



# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///final.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    cards =db.execute("SELECT * FROM cards WHERE user_id=?",session["user_id"])
    return render_template("index.html",cards=cards)

@app.route("/add", methods=["POST","GET"])
@login_required
def add():
    if request.method=="POST":
        term=request.form.get("term")
        definition=request.form.get("definition")
        if not term or not definition:
            return apology("missing input")
        db.execute("INSERT INTO cards (term,definition,user_id) VALUES (?,?,?)",term,definition,session["user_id"])
        return redirect("/")
    else:
        return render_template("add.html")
@app.route("/delete", methods=["POST","GET"])
@login_required
def delete():
    if request.method=="POST":
        id=request.form.get("id")
        if not id:
            return apology("missing input")
        row = db.execute("SELECT * FROM cards WHERE id = ? AND user_id = ?", id, session["user_id"])
        if len(row) == 0:
            return apology("card not found")
        db.execute("DELETE FROM cards WHERE id =? AND user_id=?",id,session["user_id"])
        return redirect("/")
    else:
        return render_template("delete.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        username = request.form.get("username").strip()
        password = request.form.get("password").strip()
        confirmation = request.form.get("confirmation").strip()
        if not username:
            return apology("must provide username", 400)
        # Ensure password was submitted
        elif not password:
            return apology("must provide password", 400)
        elif not confirmation:
            return apology("re-enter the password", 400)
        elif confirmation != password:
            return apology("passwords don't match", 400)
        try:
            db.execute("INSERT INTO users (username,hash) VALUES (?,?)",
                       username, generate_password_hash(password))
        except Exception:
            return apology("must provide unique username", 400)

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("register.html")
@app.route("/changepassword", methods=["GET", "POST"])
@login_required
def change_password():
    if request.method == "POST":
        old = request.form.get("oldpassword").strip()
        new = request.form.get("newpassword").strip()
        confirmation = request.form.get("confirmation").strip()
        if not old:
            return apology("must provide old password", 403)
        elif not new:
            return apology("must provide new password", 403)
        elif not confirmation:
            return apology("re-enter the new password", 403)
        elif confirmation != new:
            return apology("passwords don't match", 403)
        rows = db.execute("SELECT * FROM users WHERE id = ?", session["user_id"])

        if not check_password_hash(rows[0]["hash"], old):
            return apology("must provide your old password", 403)
        db.execute("UPDATE users SET hash =? WHERE id=?",
                   generate_password_hash(new), session["user_id"])

        return redirect("/")
    else:
        return render_template("changepassword.html")
