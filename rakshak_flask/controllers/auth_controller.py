import bcrypt
from flask import session, flash
from db import query
from utils.otp_service import generate_otp, save_otp, verify_otp
from utils.email_service import send_otp_email
from config import Config

def register_donor(full_name, email, phone, password, blood_group, city, state):
    try:
        existing = query("SELECT id FROM donors WHERE email = %s", (email,))
        if existing:
            return False, "Email already registered."

        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        # Insert user first (Auto-verified for testing)
        user_id = query(
            """INSERT INTO donors (full_name, email, phone, password, blood_group, city, state, is_verified, role, availability)
               VALUES (%s, %s, %s, %s, %s, %s, %s, 1, 'donor', 'available')""",
            (full_name, email, phone, hashed, blood_group, city, state),
            fetch=False
        )
        
        if not user_id:
            return False, "Database insertion failed. Please try again."

        # OTP generation and email send (Still run in background, but not blocking)
        try:
            otp = generate_otp()
            save_otp(email, otp)
            send_otp_email(email, otp, full_name)
        except Exception as e:
            print(f"⚠️ OTP/Email ignored: {e}")
            
        return True, "Registration successful! You are now a verified donor."
            
    except Exception as e:
        print(f"❌ Registration process crashed: {e}")
        return False, f"Registration failed due to a system error: {str(e)}"


def verify_donor_otp(email, otp_input):
    valid = verify_otp(email, otp_input)
    if not valid:
        return False, "Invalid or expired OTP."

    query("UPDATE donors SET is_verified = 1 WHERE email = %s", (email,), fetch=False)
    return True, "Email verified! You can now login."


def login_user(email, password):
    # Check admin
    if email == Config.ADMIN_EMAIL and password == Config.ADMIN_PASSWORD:
        session["user_id"] = 0
        session["role"] = "admin"
        session["full_name"] = "Admin"
        session["email"] = email
        return True, "admin"

    rows = query("SELECT * FROM donors WHERE email = %s", (email,))
    if not rows:
        return False, "User not found."

    donor = rows[0]

    if not donor["is_verified"]:
        return False, "Please verify your email before logging in."

    if not bcrypt.checkpw(password.encode(), donor["password"].encode()):
        return False, "Incorrect password."

    session["user_id"] = donor["id"]
    session["role"] = donor["role"]
    session["full_name"] = donor["full_name"]
    session["email"] = donor["email"]
    session["blood_group"] = donor["blood_group"]

    return True, "donor"


def logout_user():
    session.clear()
