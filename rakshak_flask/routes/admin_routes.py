from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from middleware.auth_middleware import admin_required
from controllers.donor_controller import get_all_donors, delete_donor, get_stats
from controllers.emergency_controller import get_all_requests
from controllers.auth_controller import login_user

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin/login", methods=["GET", "POST"])
def login():
    if session.get("role") == "admin":
        return redirect(url_for("admin.admin_panel"))
        
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        
        ok, result = login_user(email, password)
        if ok and result == "admin":
            return redirect(url_for("admin.admin_panel"))
        else:
            flash("Invalid admin credentials.", "danger")
            
    return render_template("admin_login.html")

@admin_bp.route("/admin")
@admin_required
def admin_panel():
    donors = get_all_donors()
    stats = get_stats()
    requests = get_all_requests()
    return render_template("admin.html", donors=donors, stats=stats, requests=requests)

@admin_bp.route("/admin/delete/<int:donor_id>", methods=["POST"])
@admin_required
def delete(donor_id):
    delete_donor(donor_id)
    flash("Donor deleted successfully.", "success")
    return redirect(url_for("admin.admin_panel"))

@admin_bp.route("/admin/logout")
def logout():
    session.clear()
    flash("Admin logged out.", "info")
    return redirect(url_for("index"))

@admin_bp.route("/admin/api/donors")
@admin_required
def api_donors():
    donors = get_all_donors()
    return jsonify(donors)
