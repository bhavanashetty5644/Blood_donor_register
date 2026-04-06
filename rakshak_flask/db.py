import mysql.connector
from mysql.connector import pooling
from config import Config

_pool = None

def get_pool():
    global _pool
    if _pool is None:
        # Check if we have a full DATABASE_URL
        if Config.DATABASE_URL:
            # Simple manual parsing for mysql://user:pass@host:port/name
            try:
                # Remove prefix
                url = Config.DATABASE_URL.replace("mysql://", "")
                auth, rest = url.split("@")
                user, password = auth.split(":")
                host_port, db_name = rest.split("/")
                if ":" in host_port:
                    host, port = host_port.split(":")
                else:
                    host, port = host_port, 3306
                
                _pool = pooling.MySQLConnectionPool(
                    pool_name="rakshak_pool",
                    pool_size=5,
                    host=host,
                    port=int(port),
                    user=user,
                    password=password,
                    database=db_name,
                    autocommit=True,
                    charset="utf8mb4",
                    collation="utf8mb4_general_ci",
                )
                print(f"📊 Connected to Cloud DB: {host}")
            except Exception as e:
                print(f"⚠️ Failed to parse DATABASE_URL: {e}, falling back to components.")
        
        # Fallback to individual components
        if _pool is None:
            _pool = pooling.MySQLConnectionPool(
                pool_name="rakshak_pool",
                pool_size=5,
                host=Config.DB_HOST,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME,
                autocommit=True,
                charset="utf8mb4",
                collation="utf8mb4_general_ci",
            )
    return _pool

def get_db():
    return get_pool().get_connection()

def query(sql, params=None, fetch=True):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(sql, params or ())
        if fetch:
            result = cursor.fetchall()
            return result
        else:
            conn.commit()
            return cursor.lastrowid
    except mysql.connector.Error as err:
        print(f"❌ DB Error: {err}")
        print(f"SQL: {sql}")
        if params:
            print(f"Params: {params}")
        raise err
    finally:
        cursor.close()
        conn.close()

def init_db():
    """Create tables if they don't exist."""
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            charset="utf8mb4",
            collation="utf8mb4_general_ci",
        )
        cursor = conn.cursor()

        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{Config.DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci")
        cursor.execute(f"USE `{Config.DB_NAME}`")

        # Donors table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS donors (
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

        # OTP table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS otp_verification (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(180) NOT NULL,
                otp VARCHAR(10) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Blood Requests table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blood_requests (
                id INT AUTO_INCREMENT PRIMARY KEY,
                blood_group VARCHAR(10) NOT NULL,
                city VARCHAR(80) NOT NULL,
                hospital_name VARCHAR(180),
                contact VARCHAR(30),
                status ENUM('pending','active','fulfilled') DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Community Messages table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS community_messages (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES donors(id) ON DELETE CASCADE
            )
        """)

        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Database initialized successfully")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        raise e
