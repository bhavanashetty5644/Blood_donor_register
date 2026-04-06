from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from controllers.auth_controller import register_donor, verify_donor_otp, login_user, logout_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("donor.dashboard"))
    if request.method == "POST":
        data = request.form
        ok, msg = register_donor(
            data.get("full_name", "").strip(),
            data.get("email", "").strip().lower(),
            data.get("phone", "").strip(),
            data.get("password", ""),
            data.get("blood_group", "").strip().upper(),
            data.get("city", "").strip(),
            data.get("state", "").strip(),
        )
        if ok:
            flash(msg, "success")
            session["pending_email"] = data.get("email", "").strip().lower()
            return redirect(url_for("auth.verify_otp"))
        else:
            flash(msg, "danger")
    return render_template("register.html")

@auth_bp.route("/verify-otp", methods=["GET", "POST"])
def verify_otp():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        otp = request.form.get("otp", "").strip()
        ok, msg = verify_donor_otp(email, otp)
        if ok:
            flash(msg, "success")
            session.pop("pending_email", None)
            return redirect(url_for("auth.login"))
        else:
            flash(msg, "danger")
    email = session.get("pending_email", "")
    return render_template("verify_otp.html", email=email)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("donor.dashboard") if session.get("role") != "admin" else url_for("admin.admin_panel"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        ok, result = login_user(email, password)
        if ok:
            if result == "admin":
                return redirect(url_for("admin.admin_panel"))
            return redirect(url_for("donor.dashboard"))
        else:
            flash(result, "danger")
    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("Logged out successfully.", "info")
    return redirect(url_for("index"))
