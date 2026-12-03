
import sqlite3
from database import connect_db



# Add a new classroom or lab
def add_room():
    print("\n--- ADD NEW ROOM ---")

    name = input("Enter room name: ").strip()

    if not name:
        print("Room name cannot be empty!")
        return

    room_type = input("Enter type (Classroom/Lab): ").strip().title()

    if room_type not in ["Classroom", "Lab"]:
        print("Invalid room type!")
        return

    try:
        total = int(input("Enter total seats: "))
        occupied = int(input("Enter occupied seats: "))

        if total <= 0:
            print("Total seats must be greater than zero!")
            return

        if occupied < 0 or occupied > total:
            print("Invalid occupied seats!")
            return

        conn = connect_db()

        try:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO rooms
                (room_name, room_type, total_seats, occupied_seats)
                VALUES (?, ?, ?, ?)
            """, (name, room_type, total, occupied))

            conn.commit()
            print("Room added successfully!")

        finally:
            conn.close()

    except ValueError:
        print("Please enter valid numbers!")

    except sqlite3.IntegrityError:
        print("Room name already exists! Please use a different name.")

    except Exception as e:
        print("Error:", e)




# View all rooms with occupancy status and percentage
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

        total = room[3]
        occupied = room[4]
        available = total - occupied

        if occupied == 0:
            status = "Available"

        elif occupied == total:
            status = "Full"

        else:
            status = "Partially Occupied"

        if total > 0:
            percentage = (occupied / total) * 100
        else:
            percentage = 0

        print("\nRoom ID:", room[0])
        print("Room Name:", room[1])
        print("Room Type:", room[2])
        print("Total Seats:", total)
        print("Occupied Seats:", occupied)
        print("Available Seats:", available)
        print("Occupancy Status:", status)
        print("Occupancy Percentage:", round(percentage, 2), "%")



# Update existing room
def update_room():
    view_rooms()

    conn = None

    try:
        room_id = int(input("\nEnter Room ID to update: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM rooms WHERE id = ?", (room_id,)
        )

        room = cursor.fetchone()
        cursor.close()

        if room is None:
            print("Room not found!")
            return

        print("\nEnter new details:")

        name = input("New room name: ")
        room_type = input("Room type (Classroom/Lab): ").title()

        if room_type not in ["Classroom", "Lab"]:
            print("Invalid room type!")
            return

        total = int(input("New total seats: "))
        occupied = int(input("New occupied seats: "))

        if total <= 0 or occupied < 0 or occupied > total:
            print("Invalid seat values!")
            return

        cursor = conn.cursor()

        cursor.execute("""
            UPDATE rooms
            SET room_name = ?, room_type = ?,
                total_seats = ?, occupied_seats = ?
            WHERE id = ?
        """, (name, room_type, total, occupied, room_id))

        conn.commit()
        print("Room updated successfully!")

    except ValueError:
        print("Please enter valid numbers!")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn is not None:
            conn.close()


# Delete existing room
def delete_room():
    view_rooms()

    conn = None

    try:
        room_id = int(input("\nEnter Room ID to delete: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT room_name FROM rooms WHERE id = ?",
            (room_id,)
        )

        room = cursor.fetchone()
        cursor.close()

        if room is None:
            print("Room not found!")
            return

        confirm = input(
            "Are you sure you want to delete "
            + room[0] + "? (yes/no): "
        ).lower()

        if confirm == "yes":
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM rooms WHERE id = ?",
                (room_id,)
            )

            conn.commit()
            cursor.close()

            print("Room deleted successfully!")

        else:
            print("Deletion cancelled!")

    except ValueError:
        print("Please enter a valid Room ID!")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn is not None:
            conn.close()

# View details of a specific room by ID
def view_room_details():

    print("\n--- SEARCH ROOM BY ID ---")

    try:
        room_id = int(input("Enter Room ID: "))

        conn = connect_db()

        try:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM rooms WHERE id = ?",
                (room_id,)
            )

            room = cursor.fetchone()

            if room is None:
                print("Room not found!")
                return

            total = room[3]
            occupied = room[4]
            available = total - occupied
            percentage = (occupied / total) * 100 if total > 0 else 0

            if occupied == 0:
                status = "Available"
            elif occupied == total:
                status = "Full"
            else:
                status = "Partially Occupied"

            print("\n========== ROOM DETAILS ==========")
            print("Room ID:", room[0])
            print("Room Name:", room[1])
            print("Room Type:", room[2])
            print("Total Seats:", total)
            print("Occupied Seats:", occupied)
            print("Available Seats:", available)
            print("Occupancy Status:", status)
            print("Occupancy Percentage:", round(percentage, 2), "%")
            print("==================================")

        finally:
            conn.close()

    except ValueError:
        print("Please enter a valid Room ID!")

    except Exception as e:
        print("Error:", e)
