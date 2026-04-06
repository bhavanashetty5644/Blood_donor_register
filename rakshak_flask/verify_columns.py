import mysql.connector
from config import Config

def verify():
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = conn.cursor()
        cursor.execute("DESCRIBE donors")
        columns = [col[0] for col in cursor.fetchall()]
        print("Columns in 'donors' table:")
        for col in columns:
            print(f"- {col}")
        
        required = ['id', 'full_name', 'email', 'phone', 'password', 'blood_group', 'city', 'state', 'availability', 'is_verified', 'role', 'created_at']
        missing = [r for r in required if r not in columns]
        
        if not missing:
            print("✅ All required columns are present!")
        else:
            print(f"❌ Missing columns: {missing}")
            
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"❌ Verification failed: {e}")

if __name__ == "__main__":
    verify()
