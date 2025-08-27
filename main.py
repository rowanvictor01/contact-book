from pathlib import Path


# file I/O operations
def create_new_contact():
    user_file_name = input("Enter filename for new contact >> ")

    contact_file = Path(f"contacts/{user_file_name.strip()}.txt")
    contact_file.touch()

    name, phone, email = enter_contact_info()
    contact_file.write_text(f"Name: {name}\nPhone Number: {phone}\nEmail Address: {email}")


def enter_contact_info():
    name = input("Enter contact name >> ")
    phone = input("Enter contact number >> ")
    email = input("Enter contact email >> ")
    return name, phone, email


# program start
print("Contact Book Program")

# menu displya
print("[1]Create New Contact")
print("[2]View All Contacts")
print("[3]Edit Contact")
print("[4]Search Contact By Name")
print("[5]Delete Contact")

# get user input
user_selection = input("Enter the number of your selected action >> ")

if user_selection.isdigit():
    parsed_selection = int(user_selection)
else:
    print("Error: Invalid input. Input should only be numbers from 1 to 5!")

match parsed_selection:
    case 1:
        create_new_contact()
        print("Contact created!")
    case _:
        print("Error: Input not included from the options!")
