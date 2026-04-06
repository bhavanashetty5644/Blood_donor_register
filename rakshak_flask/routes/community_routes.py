from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from middleware.auth_middleware import login_required
from db import query

community_bp = Blueprint("community", __name__)

@community_bp.route("/community")
@login_required
def feed():
    # Only donors and admin can see the chat
    messages = query("""
        SELECT cm.message, cm.created_at, d.full_name, d.blood_group, d.role
        FROM community_messages cm
        JOIN donors d ON cm.user_id = d.id
        ORDER BY cm.created_at DESC
        LIMIT 50
    """)
    # Reverse to show in chronological order in UI
    messages = messages[::-1] if messages else []
    return render_template("community.html", messages=messages)

@community_bp.route("/community/post", methods=["POST"])
@login_required
def post_message():
    message_text = request.form.get("message", "").strip()
    if not message_text:
        return redirect(url_for("community.feed"))
        
    user_id = session.get("user_id")
    # For hardcoded admin (user_id=0), we might need to handle it if the foreign key fails.
    # Actually, the create_admin.py script creates a real user in the DB.
    # Let's ensure the user exists.
    
    try:
        query(
            "INSERT INTO community_messages (user_id, message) VALUES (%s, %s)",
            (user_id, message_text),
            fetch=False
        )
    except Exception as e:
        flash(f"Error posting message: {e}", "danger")
        
    return redirect(url_for("community.feed"))

@community_bp.route("/api/community/messages")
@login_required
def api_messages():
    messages = query("""
        SELECT cm.message, cm.created_at, d.full_name, d.blood_group, d.role
        FROM community_messages cm
        JOIN donors d ON cm.user_id = d.id
        ORDER BY cm.created_at DESC
        LIMIT 50
    """)
    # Convert datetimes to strings
    for m in messages:
        if m.get("created_at"):
            m["created_at"] = m["created_at"].strftime("%H:%M")
    return jsonify(messages[::-1])
