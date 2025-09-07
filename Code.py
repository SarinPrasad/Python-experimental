# main.py

import db
import drive_handler
import tree_visualizer

def show_dashboard():
    """Displays the main menu and handles user input."""
    while True:
        print("\n--- Family Tree Dashboard ---")
        print("1. View Full Tree")
        print("2. View Tree From Selected User's Successors")
        print("3. View Tree From Selected User's Predecessors")
        print("4. Add New Member")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            tree_visualizer.view_full_tree()
        elif choice == '2':
            user_id = input("Enter the user's ID: ")
            tree_visualizer.view_successors(user_id)
        elif choice == '3':
            user_id = input("Enter the user's ID: ")
            tree_visualizer.view_predecessors(user_id)
        elif choice == '4':
            add_new_member()
        elif choice == '5':
            print("Exiting application.")
            break
        else:
            print("Invalid choice. Please try again.")

def add_new_member():
    """Prompts for member details and adds them to the system."""
    print("\n--- Add a New Member ---")
    name = input("Name: ")
    age = input("Age: ")
    # ... and so on for all fields

    # Handle dropdown for relation
    relations = ['Father', 'Mother', 'Son', 'Daughter', 'Sibling']
    print("Available Relations:", relations)
    relation = input("Relation: ")

    # Handle photo upload
    photo_path = input("Enter path to member's photo: ")

    # Add member to the database
    member_id = db.add_member({
        'name': name,
        'age': age,
        'relation': relation,
        # ... other fields
    })

    # Integrate with Google Drive
    predecessor_name = "N/A" # Get this from the form input
    successor_name = "N/A" # Get this from the form input
    
    # Create the folder and upload the photo
    folder_name = f"{name}_{successor_name}_{predecessor_name}"
    folder_id = drive_handler.create_member_folder(folder_name)
    photo_link = drive_handler.upload_photo(photo_path, folder_id)

    # Update the database and the master Excel file
    db.update_member(member_id, {'drive_folder_id': folder_id, 'photo_link': photo_link})
    drive_handler.update_master_excel()

    print(f"Member '{name}' added successfully!")

if __name__ == "__main__":
    db.create_database()
    show_dashboard()
