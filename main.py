
import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            return []
    except (FileNotFoundError, json.JSONDecodeError):
        return []

contacts = load_contacts()


def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("Name and phone are required!")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts()
    print("Contact added successfully!")


def list_contacts():
    if not contacts:
        print("No contacts found!")
        return

    for i, contact in enumerate(contacts, 1):
        print(f"\n{i}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")


def search_contact():
    search = input("Enter name to search: ").strip().lower()

    found = [
        contact for contact in contacts
        if search in contact["name"].lower()
    ]

    if found:
        for contact in found:
            print(contact)
    else:
        print("Contact not found!")


def edit_contact():
    name = input("Enter name to edit: ").strip().lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            new_name = input("Enter new name: ").strip()
            new_phone = input("Enter new phone: ").strip()
            new_email = input("Enter new email: ").strip()

            if new_name:
                contact["name"] = new_name
            if new_phone:
                contact["phone"] = new_phone
            if new_email:
                contact["email"] = new_email

            save_contacts()
            print("Contact updated!")
            return

    print("Contact not found!")


def delete_contact():
    name = input("Enter name to delete: ").strip().lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            save_contacts()
            print("Contact deleted!")
            return

    print("Contact not found!")


while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        list_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        edit_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
