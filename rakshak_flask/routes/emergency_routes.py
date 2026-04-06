from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from middleware.auth_middleware import login_required
from controllers.emergency_controller import post_emergency_request

emergency_bp = Blueprint("emergency", __name__)

@emergency_bp.route("/emergency", methods=["GET", "POST"])
@login_required
def emergency():
    if request.method == "POST":
        blood_group = request.form.get("blood_group", "").strip().upper()
        city = request.form.get("city", "").strip()
        hospital = request.form.get("hospital_name", "").strip()
        contact = request.form.get("contact", "").strip()

        if not blood_group or not city:
            flash("Blood group and city are required.", "danger")
            return redirect(url_for("emergency.emergency"))

        notified, total = post_emergency_request(blood_group, city, hospital, contact)
        flash(f"Emergency request posted! {notified} of {total} matching donors notified via email.", "success")
        return redirect(url_for("donor.dashboard"))

    return render_template("emergency.html")

@emergency_bp.route("/api/emergency", methods=["POST"])
@login_required
def api_emergency():
    data = request.get_json()
    blood_group = data.get("blood_group", "").strip().upper()
    city = data.get("city", "").strip()
    hospital = data.get("hospital_name", "")
    contact = data.get("contact", "")
    notified, total = post_emergency_request(blood_group, city, hospital, contact)
    return jsonify({"donors_found": total, "notified": notified})
