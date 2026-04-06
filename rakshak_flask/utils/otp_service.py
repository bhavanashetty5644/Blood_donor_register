import random
import string
from db import query

def generate_otp(length=6):
    return ''.join(random.choices(string.digits, k=length))

def save_otp(email: str, otp: str):
    query("DELETE FROM otp_verification WHERE email = %s", (email,), fetch=False)
    query(
        "INSERT INTO otp_verification (email, otp, created_at) VALUES (%s, %s, NOW())",
        (email, otp),
        fetch=False
    )

def verify_otp(email: str, otp: str) -> bool:
    rows = query(
        """SELECT * FROM otp_verification
           WHERE email = %s AND otp = %s
           AND created_at >= NOW() - INTERVAL 10 MINUTE""",
        (email, otp)
    )
    if rows:
        query("DELETE FROM otp_verification WHERE email = %s", (email,), fetch=False)
        return True
    return False
