from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from middleware.auth_middleware import login_required
from controllers.donor_controller import (
    search_donors, get_donor_profile, update_availability, get_stats
)
from controllers.emergency_controller import get_all_requests

donor_bp = Blueprint("donor", __name__)

@donor_bp.route("/dashboard")
@login_required
def dashboard():
    profile = None
    if session.get("role") == "donor":
        profile = get_donor_profile(session["user_id"])
    stats = get_stats()
    requests = get_all_requests()
    return render_template("dashboard.html", profile=profile, stats=stats, requests=requests)

@donor_bp.route("/search")
@login_required
def search():
    blood_group = request.args.get("blood_group", "").strip()
    city = request.args.get("city", "").strip()
    results = []
    if blood_group or city:
        results = search_donors(blood_group or None, city or None)
    return render_template("search.html", results=results, blood_group=blood_group, city=city)

@donor_bp.route("/api/search")
@login_required
def api_search():
    blood_group = request.args.get("blood_group", "").strip()
    city = request.args.get("city", "").strip()
    results = search_donors(blood_group or None, city or None)
    return jsonify(results)

@donor_bp.route("/availability", methods=["POST"])
@login_required
def toggle_availability():
    av = request.form.get("availability", "available")
    update_availability(session["user_id"], av)
    flash("Availability updated!", "success")
    return redirect(url_for("donor.dashboard"))
