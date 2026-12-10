
import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    print("\n===== ADD CONTACT =====")

    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    if not name.strip():
        print("Name cannot be empty!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


def view_contacts(contacts):
    print("\n===== CONTACT LIST =====")

    if not contacts:
        print("No contacts found.")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} - {contact['phone']}")


def search_contact(contacts):
    print("\n===== SEARCH CONTACT =====")

    keyword = input("Enter name or phone number: ").strip().lower()

    results = [
        contact for contact in contacts
        if keyword in contact["name"].lower()
        or keyword in contact["phone"].lower()
    ]

    if results:
        for contact in results:
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])
    else:
        print("Contact not found.")


def select_contact(contacts):
    view_contacts(contacts)

    if not contacts:
        return None

    try:
        number = int(input("Enter contact number: "))

        if 1 <= number <= len(contacts):
            return number - 1

        print("Invalid contact number!")

    except ValueError:
        print("Please enter a valid number.")

    return None


def update_contact(contacts):
    print("\n===== UPDATE CONTACT =====")

    index = select_contact(contacts)

    if index is None:
        return

    contact = contacts[index]

    print("Press Enter to keep the current value.")

    name = input(f"New name ({contact['name']}): ")
    phone = input(f"New phone ({contact['phone']}): ")
    email = input(f"New email ({contact['email']}): ")
    address = input(f"New address ({contact['address']}): ")

    if name.strip():
        contact["name"] = name

    if phone.strip():
        contact["phone"] = phone

    if email.strip():
        contact["email"] = email

    if address.strip():
        contact["address"] = address

    save_contacts(contacts)
    print("Contact updated successfully!")


def delete_contact(contacts):
    print("\n===== DELETE CONTACT =====")

    index = select_contact(contacts)

    if index is None:
        return

    deleted_contact = contacts.pop(index)
    save_contacts(contacts)

    print(deleted_contact["name"], "deleted successfully!")


def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
