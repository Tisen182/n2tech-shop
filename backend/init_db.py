<<<<<<< HEAD
"""
Initialize MySQL database for N2TECH SHOP
"""
import subprocess
import sys
import os
from pathlib import Path

# Try to import mysql connector
try:
    import mysql.connector
except ImportError:
    print("Installing mysql-connector-python...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "mysql-connector-python"])
    import mysql.connector

from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "admin")
DB_NAME = os.getenv("DB_NAME", "n2tech_db")


def init_database():
    """Create MySQL database if it doesn't exist"""
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD
        )

        cursor = connection.cursor()

        # Create database
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"[+] Database '{DB_NAME}' created/verified")

        cursor.close()
        connection.close()

        print(f"[+] Successfully initialized database: {DB_NAME}")
        print(f"  Host: {DB_HOST}:{DB_PORT}")
        print(f"  User: {DB_USER}")

    except Exception as e:
        print(f"[!] Error initializing database: {e}")
        print("Make sure MySQL is running and credentials are correct in .env file")
        sys.exit(1)


if __name__ == "__main__":
    init_database()
=======
"""
Initialize MySQL database for N2TECH SHOP
"""
import subprocess
import sys
import os
from pathlib import Path

# Try to import mysql connector
try:
    import mysql.connector
except ImportError:
    print("Installing mysql-connector-python...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "mysql-connector-python"])
    import mysql.connector

from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "admin")
DB_NAME = os.getenv("DB_NAME", "n2tech_db")


def init_database():
    """Create MySQL database if it doesn't exist"""
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD
        )

        cursor = connection.cursor()

        # Create database
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"[+] Database '{DB_NAME}' created/verified")

        cursor.close()
        connection.close()

        print(f"[+] Successfully initialized database: {DB_NAME}")
        print(f"  Host: {DB_HOST}:{DB_PORT}")
        print(f"  User: {DB_USER}")

    except Exception as e:
        print(f"[!] Error initializing database: {e}")
        print("Make sure MySQL is running and credentials are correct in .env file")
        sys.exit(1)


if __name__ == "__main__":
    init_database()
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
