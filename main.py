
from database import create_table
from rooms import add_room, view_rooms, update_room, delete_room, view_room_details
from search import search_room, filter_available_rooms, filter_by_room_type
from reports import generate_report

# Create database table
create_table()

# Main menu
while True:

    print("\n================================")
    print("       WELCOME TO CAMPUS360")
    print("================================")

    print("1. View All Rooms")
    print("2. Add New Room")
    print("3. Search Room")
    print("4. Find Available Rooms")
    print("5. Generate Campus Report")
    print("6. Update Room")
    print("7. Delete Room")
    print("8. Filter Rooms by Type")
    print("9. View Room Details by ID")
    print("10. Exit")
    
    
    choice = input("\nEnter your choice: ")

    if choice == "1":
        view_rooms()
    elif choice == "2":
        add_room()
    elif choice == "3":
        search_room()
    elif choice == "4":
        filter_available_rooms()
    elif choice == "5":
        generate_report()
    elif choice == "6":
        update_room()
    elif choice == "7":
        delete_room()
    elif choice == "8":
        filter_by_room_type()
    elif choice == "9":
        view_room_details()
    elif choice == "10":
        print("Thank you for using CAMPUS360!")
        break
    else:
        print("Invalid choice! Try again.")
