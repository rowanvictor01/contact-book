import json

path = "contacts/contact.json"


# file I/O operations
def modify_contact_json(data, json_path=path):
    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)


### make sure phone number is unique for each contact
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


def edit_existing_contact(contacts):
    index_list, filtered_search = search_contact(contacts)


    if not index_list or not filtered_search:
        print("\nNo search found!")
        return

    ### continue fixing this code block
    if len(filtered_search) > 1:
        print("\nMultiple search results found!")
        for i in filtered_search:
            print(f"\nName: {i['Name']}\nEmail: {i['Email Address']}\nPhone Number: {i['Phone Number']}")
        specify_contact = input("Enter contact's phone number to specify >> ")

    print("\nPressing enter with empty input does not change property!")
    new_name = input("Enter new name >> ")
    new_number = input("Enter new number >> ")
    new_email = input("Enter new email address >> ")

    print("\nEdit contact successfully\n")

    if new_name:
        contacts[index_list[0]]["Name"] = new_name

    if new_number:
        contacts[index_list[0]]["Phone Number"] = new_number

    if new_email:
        contacts[index_list[0]]["Email Address"] = new_email

    else:
        return


def search_contact(contacts):
    contact = input("Enter the name of phone number of the contact >> ")
    index_list = []
    if contact.strip().isdigit():
        filtered_contacts = list(filter(lambda con: con["Phone Number"] == contact, contacts))
        for i in filtered_contacts:
            index = contacts.index(i)
            index_list.append(index)
        return index_list, filtered_contacts
    else:
        filtered_contacts = list(filter(lambda con: con["Name"] == contact, contacts))
        for i in filtered_contacts:
            index = contacts.index(i)  # get index in contacts, not the filtered one, to configure the contact that's stored in memory
            index_list.append(index)
        return index_list, filtered_contacts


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
    # menu display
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
            modify_contact_json(contact_data)
            print("\nContact created!\n")
        case 2:
            display_contacts(contact_data)
        case 3:
            edit_existing_contact(contact_data)
            modify_contact_json(contact_data)
        case 4:
            print("Search Contact by name")
        case 5:
            modify_contact_json(contact_data)
            print("\nExiting...\n")
            break
        case _:
            print("\nError: Input not included from the options!\n")