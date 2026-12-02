
import sqlite3

# Connect to database
def connect_db():
    conn = sqlite3.connect("campus360.db")
    return conn


# Create rooms table
def create_table():
    conn = connect_db()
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
    conn.close()

    print("Database and Rooms Table Created Successfully!")


if __name__ == "__main__":
    create_table()
