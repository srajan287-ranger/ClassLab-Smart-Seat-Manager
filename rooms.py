
from database import connect_db


# Add a new classroom or lab
def add_room():
    print("\n--- ADD NEW ROOM ---")

    name = input("Enter room name: ")
    room_type = input("Enter type (Classroom/Lab): ").title()

    if room_type not in ["Classroom", "Lab"]:
        print("Invalid room type!")
        return

    try:
        total = int(input("Enter total seats: "))
        occupied = int(input("Enter occupied seats: "))

        if total <= 0 or occupied < 0 or occupied > total:
            print("Invalid seat values!")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO rooms
            (room_name, room_type, total_seats, occupied_seats)
            VALUES (?, ?, ?, ?)
        """, (name, room_type, total, occupied))

        conn.commit()
        conn.close()

        print("Room added successfully!")

    except ValueError:
        print("Please enter valid numbers!")

    except Exception as e:
        print("Error:", e)


# View all rooms
def view_rooms():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM rooms")
    rooms = cursor.fetchall()

    conn.close()

    print("\n--- CAMPUS360 ROOM DETAILS ---")

    if not rooms:
        print("No rooms found!")
        return

    for room in rooms:
        available = room[3] - room[4]

        print("\nRoom ID:", room[0])
        print("Room Name:", room[1])
        print("Room Type:", room[2])
        print("Total Seats:", room[3])
        print("Occupied Seats:", room[4])
        print("Available Seats:", available)
