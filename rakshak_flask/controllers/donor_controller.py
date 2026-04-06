from db import query

def search_donors(blood_group=None, city=None):
    sql = """SELECT id, full_name, email, phone, blood_group, city, state, availability
             FROM donors
             WHERE is_verified = 1 AND role = 'donor'"""
    params = []
    if blood_group:
        sql += " AND UPPER(blood_group) = UPPER(%s)"
        params.append(blood_group)
    if city:
        sql += " AND LOWER(city) = LOWER(%s)"
        params.append(city)
    sql += " AND availability = 'available'"
    return query(sql, params if params else None)

def get_all_donors():
    return query("""
        SELECT id, full_name, email, phone, blood_group, city, state, availability, is_verified, created_at
        FROM donors WHERE role = 'donor'
        ORDER BY created_at DESC
    """)

def delete_donor(donor_id):
    query("DELETE FROM donors WHERE id = %s AND role = 'donor'", (donor_id,), fetch=False)
    return True

def get_donor_profile(user_id):
    rows = query("SELECT * FROM donors WHERE id = %s", (user_id,))
    return rows[0] if rows else None

def update_availability(user_id, availability):
    query("UPDATE donors SET availability = %s WHERE id = %s", (availability, user_id), fetch=False)

def get_stats():
    donors = query("SELECT COUNT(*) as c FROM donors WHERE role='donor'")
    verified = query("SELECT COUNT(*) as c FROM donors WHERE role='donor' AND is_verified=1")
    cities = query("SELECT COUNT(DISTINCT city) as c FROM donors WHERE role='donor'")
    requests = query("SELECT COUNT(*) as c FROM blood_requests")
    return {
        "donors": donors[0]["c"] if donors else 0,
        "verified": verified[0]["c"] if verified else 0,
        "cities": cities[0]["c"] if cities else 0,
        "requests": requests[0]["c"] if requests else 0,
    }
