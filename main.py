
from database import create_table
from rooms import add_room, view_rooms
from search import search_room, filter_available_rooms
from reports import generate_report

def generate_report():

    conn = connect_db()
    cursor = conn.cursor()

    # Get total rooms
    cursor.execute("SELECT COUNT(*) FROM rooms")
    total_rooms = cursor.fetchone()[0]

    # Get total seats
    cursor.execute("SELECT SUM(total_seats) FROM rooms")
    total_seats = cursor.fetchone()[0] or 0

    # Get occupied seats
    cursor.execute("SELECT SUM(occupied_seats) FROM rooms")
    occupied_seats = cursor.fetchone()[0] or 0

    # Get classroom count
    cursor.execute("""
        SELECT COUNT(*) FROM rooms
        WHERE room_type = 'Classroom'
    """)
    classrooms = cursor.fetchone()[0]

    # Get lab count
    cursor.execute("""
        SELECT COUNT(*) FROM rooms
        WHERE room_type = 'Lab'
    """)
    labs = cursor.fetchone()[0]

    conn.close()

    available_seats = total_seats - occupied_seats

    if total_seats > 0:
        occupancy = (occupied_seats / total_seats) * 100
    else:
        occupancy = 0

    # Display report
    print("\n========== CAMPUS360 REPORT ==========")

    print("Total Rooms:", total_rooms)
    print("Total Classrooms:", classrooms)
    print("Total Labs:", labs)

    print("--------------------------------------")

    print("Total Seats:", total_seats)
    print("Occupied Seats:", occupied_seats)
    print("Available Seats:", available_seats)

    print("--------------------------------------")

    print("Occupancy Percentage:", round(occupancy, 2), "%")

    print("======================================")
