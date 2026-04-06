from db import query
from utils.email_service import send_emergency_email

def post_emergency_request(blood_group, city, hospital_name, contact):
    query(
        """INSERT INTO blood_requests (blood_group, city, hospital_name, contact, status)
           VALUES (%s, %s, %s, %s, 'pending')""",
        (blood_group, city, hospital_name, contact),
        fetch=False
    )

    donors = query(
        """SELECT full_name, email FROM donors
           WHERE UPPER(blood_group) = UPPER(%s)
           AND LOWER(city) = LOWER(%s)
           AND is_verified = 1
           AND availability = 'available'
           AND role = 'donor'""",
        (blood_group, city)
    )

    notified = 0
    print(f"📢 Found {len(donors)} matching donors for {blood_group} in {city}.")
    
    for donor in donors:
        try:
            sent = send_emergency_email(
                donor["email"],
                donor["full_name"],
                blood_group, city,
                hospital_name or "Not specified",
                contact or "Not provided"
            )
            if sent:
                notified += 1
                print(f"✅ Notification sent to: {donor['email']}")
            else:
                print(f"⚠️ Notification FAILED for: {donor['email']}")
        except Exception as e:
            print(f"❌ Error notifying {donor['email']}: {e}")

    return notified, len(donors)

def get_all_requests():
    return query("SELECT * FROM blood_requests ORDER BY created_at DESC")
