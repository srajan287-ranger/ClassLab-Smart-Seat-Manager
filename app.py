import streamlit as st
import sqlite3
from database import connect_db


# Page Configuration
st.set_page_config(
    page_title="CAMPUS360",
    page_icon="🏫",
    layout="wide"
)


# CAMPUS360 - Premium Hybrid Purple Theme

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #f6f5fb;
    color: #25213a;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Dark purple sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #21143d 0%, #35205b 100%);
    border-right: 1px solid #49336c;
}

[data-testid="stSidebar"] * {
    color: #f5f0ff;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 9px;
    padding: 8px 10px;
    margin-bottom: 5px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #49336c;
}

/* Main headings */
h1 {
    color: #291747 !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #39245c !important;
    font-weight: 650 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e9e3f4;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(48, 26, 78, 0.06);
}

[data-testid="stMetricLabel"] {
    color: #77708b !important;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: #6335a5 !important;
    font-weight: 750;
}

/* Forms and input fields */
[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #e8e0f2;
    border-radius: 15px;
    padding: 22px;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #713fc1, #925fe0);
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 9px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #542a91;
    border: none;
    box-shadow: 0 4px 12px rgba(113, 63, 193, 0.25);
}

/* Data tables */
[data-testid="stDataFrame"] {
    background: white;
    border: 1px solid #e8e0f2;
    border-radius: 12px;
    overflow: hidden;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Horizontal dividers */
hr {
    border-color: #e6def0;
}

/* Progress bars */
.stProgress > div > div > div {
    background-color: #8553ce;
}

</style>
""", unsafe_allow_html=True)


# Main Heading


st.markdown("""
<div style="background:linear-gradient(110deg,#281746,#603b91);padding:25px 30px;border-radius:17px;margin-bottom:25px;">
<div style="color:#d8c1ff;font-size:13px;letter-spacing:2px;font-weight:600;">CAMPUS MANAGEMENT SYSTEM</div>
<div style="color:white;font-size:32px;font-weight:750;margin-top:7px;">🏫 CAMPUS360</div>
<div style="color:#e5d9f5;font-size:15px;margin-top:5px;">Smart Room &amp; Seat Availability Management</div>
</div>
""", unsafe_allow_html=True)


st.divider()

# Sidebar
st.sidebar.title("CAMPUS360")
st.sidebar.write("Campus Management")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Room Management",
        "All Rooms",
        "Search Rooms",
        "Reports"
    ]
)

# Dashboard Page


if menu == "Dashboard":
    st.header("Dashboard")
    st.write("Welcome to CAMPUS360!")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            COALESCE(SUM(total_seats), 0),
            COALESCE(SUM(occupied_seats), 0)
        FROM rooms
    """)

    total_rooms, total_seats, occupied_seats = cursor.fetchone()
    conn.close()

    available_seats = total_seats - occupied_seats

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rooms", total_rooms)
    col2.metric("Total Seats", total_seats)
    col3.metric("Occupied Seats", occupied_seats)
    col4.metric("Available Seats", available_seats)

    st.divider()
    st.subheader("Campus Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Seat Occupancy")

        if total_seats > 0:
            occupancy = occupied_seats / total_seats
            st.progress(occupancy)
            st.write(f"Occupied: {occupancy * 100:.1f}%")
        else:
            st.info("No seat data available.")

    with col2:
        st.markdown("### Seat Availability")

        if total_seats > 0:
            availability = available_seats / total_seats
            st.progress(availability)
            st.write(f"Available: {availability * 100:.1f}%")
        else:
            st.info("No seat data available.")

    st.divider()
    st.subheader("Quick Information")
    st.write("Manage classrooms, laboratories and campus seat availability from one place.")


# Room Management Page


elif menu == "Room Management":
    st.header("Room Management")

    # ADD NEW ROOM
    st.subheader("Add New Room")

    with st.form("add_room_form"):
        room_name = st.text_input("Room Name")

        room_type = st.selectbox(
            "Room Type",
            ["Classroom", "Lab"]
        )

        total_seats = st.number_input(
            "Total Seats",
            min_value=1,
            step=1
        )

        occupied_seats = st.number_input(
            "Occupied Seats",
            min_value=0,
            step=1
        )

        submit = st.form_submit_button("Add Room")

        if submit:
            if not room_name.strip():
                st.error("Room name cannot be empty!")

            elif occupied_seats > total_seats:
                st.error("Occupied seats cannot exceed total seats!")

            else:
                conn = connect_db()
                cursor = conn.cursor()

                try:
                    cursor.execute("""
                        INSERT INTO rooms
                        (room_name, room_type, total_seats, occupied_seats)
                        VALUES (?, ?, ?, ?)
                    """, (
                        room_name.strip(),
                        room_type,
                        total_seats,
                        occupied_seats
                    ))

                    conn.commit()
                    st.success("Room added successfully!")

                except sqlite3.IntegrityError:
                    st.error("Room name already exists!")

                except Exception as e:
                    st.error(f"Error: {e}")

                finally:
                    conn.close()

    # UPDATE EXISTING ROOM
    st.divider()
    st.subheader("Update Existing Room")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, room_name, room_type, total_seats, occupied_seats
        FROM rooms
        ORDER BY id
    """)

    rooms = cursor.fetchall()
    conn.close()

    if rooms:
        selected_room = st.selectbox(
            "Select Room to Update",
            rooms,
            format_func=lambda room: f"{room[0]} - {room[1]}"
        )

        with st.form("update_room_form"):
            new_name = st.text_input(
                "Room Name",
                value=selected_room[1]
            )

            new_type = st.selectbox(
                "Room Type",
                ["Classroom", "Lab"],
                index=0 if selected_room[2] == "Classroom" else 1
            )

            new_total = st.number_input(
                "Total Seats",
                min_value=1,
                value=selected_room[3]
            )

            new_occupied = st.number_input(
                "Occupied Seats",
                min_value=0,
                value=selected_room[4]
            )

            update_button = st.form_submit_button("Update Room")

            if update_button:
                if not new_name.strip():
                    st.error("Room name cannot be empty!")

                elif new_occupied > new_total:
                    st.error("Occupied seats cannot exceed total seats!")

                else:
                    conn = connect_db()
                    cursor = conn.cursor()

                    try:
                        cursor.execute("""
                            UPDATE rooms
                            SET room_name = ?,
                                room_type = ?,
                                total_seats = ?,
                                occupied_seats = ?
                            WHERE id = ?
                        """, (
                            new_name.strip(),
                            new_type,
                            new_total,
                            new_occupied,
                            selected_room[0]
                        ))

                        conn.commit()
                        st.success("Room updated successfully!")

                    except sqlite3.IntegrityError:
                        st.error("Room name already exists!")

                    except Exception as e:
                        st.error(f"Error: {e}")

                    finally:
                        conn.close()

    else:
        st.info("No rooms available to update.")

    # DELETE EXISTING ROOM
    st.divider()
    st.subheader("Delete Existing Room")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, room_name, room_type
        FROM rooms
        ORDER BY id
    """)

    delete_rooms = cursor.fetchall()
    conn.close()

    if delete_rooms:
        selected_delete_room = st.selectbox(
            "Select Room to Delete",
            delete_rooms,
            format_func=lambda room: f"{room[0]} - {room[1]} ({room[2]})",
            key="delete_room_select"
        )

        with st.form("delete_room_form"):
            confirm_delete = st.checkbox(
                "I confirm that I want to delete this room."
            )

            delete_button = st.form_submit_button("Delete Room")

            if delete_button:
                if confirm_delete:
                    conn = connect_db()
                    cursor = conn.cursor()

                    try:
                        cursor.execute(
                            "DELETE FROM rooms WHERE id = ?",
                            (selected_delete_room[0],)
                        )

                        conn.commit()
                        st.success("Room deleted successfully!")

                    except Exception as e:
                        st.error(f"Error: {e}")

                    finally:
                        conn.close()

                else:
                    st.warning("Please confirm before deleting.")

    else:
        st.info("No rooms available to delete.")


# All Rooms Page

elif menu == "All Rooms":
    st.header("All Campus Rooms")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, room_name, room_type,
               total_seats, occupied_seats
        FROM rooms
        ORDER BY id
    """)

    rooms = cursor.fetchall()
    conn.close()

    if rooms:
        room_data = []

        for room in rooms:
            available = room[3] - room[4]

            if room[4] == 0:
                status = "Available"
            elif room[4] == room[3]:
                status = "Full"
            else:
                status = "Partially Occupied"

            room_data.append({
                "Room ID": room[0],
                "Room Name": room[1],
                "Room Type": room[2],
                "Total Seats": room[3],
                "Occupied Seats": room[4],
                "Available Seats": available,
                "Status": status
            })

        st.dataframe(
            room_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No rooms found. Please add a room first.")


# Search Rooms Page

elif menu == "Search Rooms":
    st.header("🔎 Search & Filter Rooms")

    search_name = st.text_input("Search by Room Name")

    col1, col2 = st.columns(2)

    with col1:
        selected_type = st.selectbox(
            "Filter by Room Type",
            ["All", "Classroom", "Lab"]
        )

    with col2:
        min_available = st.number_input(
            "Minimum Available Seats",
            min_value=0,
            value=0,
            step=1
        )

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, room_name, room_type, total_seats, occupied_seats
        FROM rooms
        ORDER BY id
    """)

    rooms = cursor.fetchall()
    conn.close()

    filtered_rooms = []

    for room in rooms:
        available = room[3] - room[4]

        if search_name.lower() not in room[1].lower():
            continue

        if selected_type != "All" and room[2] != selected_type:
            continue

        if available < min_available:
            continue

        filtered_rooms.append({
            "Room ID": room[0],
            "Room Name": room[1],
            "Room Type": room[2],
            "Total Seats": room[3],
            "Occupied Seats": room[4],
            "Available Seats": available
        })

    st.write("Matching Rooms:", len(filtered_rooms))

    if filtered_rooms:
        st.dataframe(
            filtered_rooms,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No matching rooms found!")

# Reports Page

elif menu == "Reports":
    st.header("📊 Campus Reports")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            COALESCE(SUM(total_seats), 0),
            COALESCE(SUM(occupied_seats), 0)
        FROM rooms
    """)

    total_rooms, total_seats, occupied = cursor.fetchone()
    conn.close()

    available = total_seats - occupied

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Rooms", total_rooms)
    col2.metric("Occupied Seats", occupied)
    col3.metric("Available Seats", available)

    st.divider()

    st.subheader("Seat Occupancy Overview")

    if total_seats > 0:
        chart_data = {
            "Seat Status": ["Occupied", "Available"],
            "Seats": [occupied, available]
        }

        st.bar_chart(
            chart_data,
            x="Seat Status",
            y="Seats"
        )

        percentage = (occupied / total_seats) * 100
        st.metric("Occupancy Percentage", f"{percentage:.2f}%")
    else:
        st.info("No seat data available yet.")


   