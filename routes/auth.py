from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from extensions import db
from models import User

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        name = request.form.get("name", "").strip()

        if len(password) < 6:
            flash("Password must be at least 6 characters", "danger")
        elif User.query.filter_by(email=email).first():
            flash("Email already registered", "danger")
        else:
            user = User(email=email, name=name, role="student")
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            flash("Account created. Please log in.", "success")
            return redirect(url_for("auth.login"))

    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            session["user_id"] = user.id
            session["user_email"] = user.email
            session["user_name"] = user.name
            session.permanent = True

            # JS fetch vazhi login cheythal JSON thirichu kodukku
            if request.headers.get("X-Requested-With") == "fetch":
                return jsonify({"success": True, "name": user.name, "email": user.email})

            return redirect(url_for("main.index"))

        flash("Invalid email or password", "danger")

        if request.headers.get("X-Requested-With") == "fetch":
            return jsonify({"success": False, "message": "Invalid email or password"}), 401

    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("main.index"))

@auth_bp.route("/api/me")
def me():
    if "user_id" in session:
        return jsonify({
            "logged_in": True,
            "name": session.get("user_name"),
            "email": session.get("user_email")
        })
    return jsonify({"logged_in": False})
