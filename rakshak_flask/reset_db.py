import mysql.connector
from config import Config

def reset_db():
    print(f"🚀 Resetting database: {Config.DB_NAME}...")
    try:
        # Connect without database first to drop/create
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            charset="utf8mb4",
            collation="utf8mb4_general_ci",
        )
        cursor = conn.cursor()

        # Drop and Recreate Database
        cursor.execute(f"DROP DATABASE IF EXISTS `{Config.DB_NAME}`")
        cursor.execute(f"CREATE DATABASE `{Config.DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci")
        cursor.execute(f"USE `{Config.DB_NAME}`")

        # Create Donors Table
        print("Creating table: donors...")
        cursor.execute("""
            CREATE TABLE donors (
                id INT AUTO_INCREMENT PRIMARY KEY,
                full_name VARCHAR(120) NOT NULL,
                email VARCHAR(180) NOT NULL UNIQUE,
                phone VARCHAR(20),
                password VARCHAR(255) NOT NULL,
                blood_group VARCHAR(10) NOT NULL,
                city VARCHAR(80),
                state VARCHAR(80),
                availability ENUM('available','unavailable') DEFAULT 'available',
                is_verified TINYINT(1) DEFAULT 0,
                role ENUM('donor','admin') DEFAULT 'donor',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create OTP Table
        print("Creating table: otp_verification...")
        cursor.execute("""
            CREATE TABLE otp_verification (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(180) NOT NULL,
                otp VARCHAR(10) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create Blood Requests Table
        print("Creating table: blood_requests...")
        cursor.execute("""
            CREATE TABLE blood_requests (
                id INT AUTO_INCREMENT PRIMARY KEY,
                blood_group VARCHAR(10) NOT NULL,
                city VARCHAR(80) NOT NULL,
                hospital_name VARCHAR(180),
                contact VARCHAR(30),
                status ENUM('pending','active','fulfilled') DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Database reset successfully with all required columns!")
    except Exception as e:
        print(f"❌ Error during final reset: {e}")

if __name__ == "__main__":
    reset_db()
