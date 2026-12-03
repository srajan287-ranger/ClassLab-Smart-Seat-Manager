# CAMPUS360
### Smart Campus Room & Seat Availability Management System

CAMPUS360 is a Python-based campus management application designed to manage classrooms and laboratories efficiently. It helps users maintain room records, monitor seat availability, search rooms, and generate campus occupancy reports.

## Features

- **Dashboard:** View total rooms, total seats, occupied seats, and available seats.
- **Room Management:** Add, update, and delete classroom or laboratory records.
- **All Rooms:** View all registered rooms and their details.
- **Search Rooms:** Search rooms by name and filter by room type and available seats.
- **Reports:** View campus room statistics and seat occupancy reports.
- **Database:** Store room information using SQLite.
- **Web Interface:** Interactive dashboard built using Streamlit.

## Technology Stack

- Python
- Streamlit
- SQLite
- Pandas
- Git & GitHub

## Project Structure

```text
CAMPUS360/
│
├── app.py
├── main.py
├── database.py
├── rooms.py
├── search.py
├── reports.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/srajan287-ranger/ClassLab-Smart-Seat-Manager.git
```

### 2. Open the Project Folder

```bash
cd ClassLab-Smart-Seat-Manager
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

### 5. Open in Browser

```text
http://localhost:8501
```

## Database

CAMPUS360 uses SQLite to store classroom and laboratory information.

The database stores:
- Room ID
- Room Name
- Room Type
- Total Seats
- Occupied Seats

The database is created automatically when the application initializes.

## Project Goal

The main goal of CAMPUS360 is to make classroom and laboratory seat management easier, organized, and more efficient through a simple digital platform.

## Future Enhancements

- User authentication and role-based access.
- PDF and CSV report downloads.
- Improved dashboard and analytics.
- Advanced room availability management.

## Contributors

Developed as a collaborative academic project.

## License

This project is developed for educational and academic purposes.
