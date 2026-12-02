
from database import connect_db


# Search room by name
def search_room():
    name = input("\nEnter room name to search: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM rooms
        WHERE room_name LIKE ?
    """, ('%' + name + '%',))

    rooms = cursor.fetchall()
    conn.close()

    if not rooms:
        print("No matching room found!")
        return

    for room in rooms:
        available = room[3] - room[4]

        print("\nRoom ID:", room[0])
        print("Room Name:", room[1])
        print("Room Type:", room[2])
        print("Total Seats:", room[3])
        print("Occupied Seats:", room[4])
        print("Available Seats:", available)


# Find rooms with minimum available seats
def filter_available_rooms():
    try:
        minimum = int(input("\nMinimum available seats required: "))

        if minimum < 0:
            print("Enter a valid number!")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM rooms
            WHERE total_seats - occupied_seats >= ?
        """, (minimum,))

        rooms = cursor.fetchall()
        conn.close()

        if not rooms:
            print("No rooms available with these requirements!")
            return

        print("\n--- AVAILABLE ROOMS ---")

        for room in rooms:
            available = room[3] - room[4]

            print(
                room[1],
                "| Type:", room[2],
                "| Available Seats:", available
            )

    except ValueError:
        print("Please enter a valid number!")
