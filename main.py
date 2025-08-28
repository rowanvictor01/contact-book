import json

path = "contacts/contact.json"


# file I/O operations
def modify_contact_json(data, json_path=path):
    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)


def enter_contact_info():
    name = input("Enter contact name >> ")
    phone = input("Enter contact number >> ")
    email = input("Enter contact email >> ")
    contact = {
        "Name": name,
        "Phone Number": phone,
        "Email Address": email
    }
    return contact


def display_contacts(json):
    if json:
        print("Loading Contacts...\n")
        for contact in json:
            print(f"Name: {contact['Name']}")
            print(f"Phone Number: {contact['Phone Number']}")
            print(f"Email Address: {contact['Email Address']}\n")
    else:
        print("No contacts recorded yet.")


def edit_existing_contact(contact):
    pass


def search_contact(contacts):
    pass


# load contacts.json into memory once program starts
try:
    with open(path, "r") as f:
        contact_data = json.load(f)
except FileNotFoundError:
    print("\nNo contact file yet. Creating one...\n")
    # create file
    modify_contact_json([])
    with open(path, "r") as f:
        contact_data = json.load(f)


# program start
print("Contact Book Program")

while True:
    # menu displya
    print("\n[1]Create New Contact")
    print("[2]View All Contacts")
    print("[3]Edit Contact")
    print("[4]Search Contact By Name")
    print("[5]Delete Contact")

    # get user input
    user_selection = input("\nEnter the number of your selected action >> ")
    if user_selection.isdigit():
        parsed_selection = int(user_selection)
    else:
        print("Error: Invalid input. Input should only be numbers from 1 to 5!")

    match parsed_selection:
        case 1:
            new_contact = enter_contact_info()
            contact_data.append(new_contact)
            print("\nContact created!\n")
        case 2:
            display_contacts(contact_data)
        case 3:
            print("Edit contact")
        case 4:
            print("Search Contact by name")
        case 5:
            modify_contact_json(contact_data)
            print("\nExiting...\n")
            break
        case _:
            print("\nError: Input not included from the options!\n")
