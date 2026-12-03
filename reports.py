
from database import connect_db


def generate_report():

    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM rooms")
        total_rooms = cursor.fetchone()[0]

        cursor.execute("""
            SELECT
                SUM(total_seats),
                SUM(occupied_seats)
            FROM rooms
        """)

        result = cursor.fetchone()
        total_seats = result[0] or 0
        occupied_seats = result[1] or 0

        cursor.execute("""
            SELECT
                SUM(CASE WHEN occupied_seats = 0 THEN 1 ELSE 0 END),
                SUM(CASE WHEN occupied_seats > 0
                    AND occupied_seats < total_seats THEN 1 ELSE 0 END),
                SUM(CASE WHEN occupied_seats = total_seats THEN 1 ELSE 0 END)
            FROM rooms
        """)

        status = cursor.fetchone()

        available_rooms = status[0] or 0
        partial_rooms = status[1] or 0
        full_rooms = status[2] or 0

        cursor.execute("""
            SELECT COUNT(*) FROM rooms
            WHERE room_type = 'Classroom'
        """)
        classrooms = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*) FROM rooms
            WHERE room_type = 'Lab'
        """)
        labs = cursor.fetchone()[0]

    finally:
        conn.close()

    available_seats = total_seats - occupied_seats

    occupancy = 0
    if total_seats > 0:
        occupancy = (occupied_seats / total_seats) * 100

    print("\n========== CAMPUS360 REPORT ==========")
    print("Total Rooms:", total_rooms)
    print("Total Classrooms:", classrooms)
    print("Total Labs:", labs)

    print("\n--- ROOM STATUS ---")
    print("Available Rooms:", available_rooms)
    print("Partially Occupied Rooms:", partial_rooms)
    print("Full Rooms:", full_rooms)

    print("\n--- SEAT SUMMARY ---")
    print("Total Seats:", total_seats)
    print("Occupied Seats:", occupied_seats)
    print("Available Seats:", available_seats)

    print("\nOccupancy Percentage:", round(occupancy, 2), "%")
    print("======================================")
