import sqlite3

# Connect to database
def connect_db():
    conn = sqlite3.connect("campus360.db", timeout=30)
    conn.execute("PRAGMA busy_timeout = 30000")
    return conn


# Create rooms table
def create_table():
    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rooms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_name TEXT NOT NULL UNIQUE,
                room_type TEXT NOT NULL,
                total_seats INTEGER NOT NULL,
                occupied_seats INTEGER NOT NULL DEFAULT 0
            )
        """)

        conn.commit()
        print("Database and Rooms Table Created Successfully!")

    finally:
        conn.close()


if __name__ == "__main__":
    create_table()