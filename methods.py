import json
import os

class ContactsBook:
    def __init__(self):
        self.contacts = self.load_contacts()

    def load_contacts(self):
        if os.path.exists('contacts.json'):
            with open('contacts.json', 'r') as file:
                return json.load(file)
        return {}

    def save_contacts(self):
        with open('contacts.json', 'w') as file:
            json.dump(self.contacts, file, indent=4)

    def add_contact(self):
        while True:
            firstname = input("Enter contact firstname: ").capitalize().strip()
            if firstname:
                break
            print("Firstname cannot be empty. Please enter a valid firstname.")

        while True:
            lastname = input("Enter contact lastname: ").capitalize().strip()
            if lastname:
                break
            print("Lastname cannot be empty. Please enter a valid lastname.")

        while True:
            phone = input("Enter contact phone: ").strip()
            if phone.isdigit() and len(phone) == 11 and phone.startswith("07"):
                break
            print("Invalid phone number. Please enter a valid 11-digit phone number starting with '07'.")

        while True:
            email = input("Enter contact email: ").strip()
            if "@" in email and "." in email:
                break
            print("Invalid email address. Please enter a valid email.")

        name = (f"{firstname} {lastname}")
        self.contacts[name] = {
            "phone": phone,
            "email": email
        }

        self.save_contacts()
        print(f"Contact '{name}' added successfully.")

    def view_contacts(self):
        if not self.contacts:
            print("No contacts found.")
            return
        
        for name, details in sorted(self.contacts.items(), key=lambda x: x[0].casefold()):
            print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")

    def search_contact(self):
        choice = input("Would you like to search by name, phone number, or email?) ").strip().lower()

        if choice == "name":
            search = input("Enter the name of the contact you would like to search for: ").strip().casefold()
            for name, details in self.contacts.items():
                if name.casefold() == search:
                    print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")
                    return
            print(f"Contact '{search}' not found.")

        elif choice == "phone number":
            search = input("Enter the phone number of the contact you would like to search for: ").strip()
            for name, details in self.contacts.items():
                if details["phone"] == search:
                    print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")
                    return
            print(f"Contact with phone number '{search}' not found.")

        elif choice == "email":
            search = input("Enter the email of the contact you would like to search for: ").strip()
            for name, details in self.contacts.items():
                if details["email"] == search:
                    print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")
                    return
            print(f"Contact with email '{search}' not found.")

        else:
            print("Invalid choice. Please try again.")
            return

    def delete_contact(self):
        delete = input("Enter the name of the contact you would like to delete: ").strip().casefold()

        for name in self.contacts.items():
            if name.casefold() == delete:
                del self.contacts[name]
                self.save_contacts()
                print(f"Contact '{name}' deleted successfully.")
                return
        print(f"Contact '{delete}' not found.")

    def edit_contact(self):
        edit = input("Enter the name of the contact you would like to edit: ").strip().casefold()
        for name in self.contacts.items():
            if name.casefold() == edit:
                print(f"Editing contact '{edit}'. Leave fields blank to keep current values.")
            else:
                print(f"Contact '{edit}' not found.")
                return

            firstname = input("Enter new firstname: ").capitalize().strip()
            lastname = input("Enter new lastname: ").capitalize().strip()
            phone = input("Enter new phone: ").strip()
            email = input("Enter new email: ").strip()

            if firstname:
                self.contacts[edit]['firstname'] = firstname

            elif lastname:
                self.contacts[edit]['lastname'] = lastname

            elif phone:
                self.contacts[edit]['phone'] = phone

            elif email:
                self.contacts[edit]['email'] = email

        self.save_contacts()
        print(f"Contact '{edit}' updated successfully.")

    def main(self):
        while True:
            print("""Contact Book
            1. Add Contact
            2. View Contacts
            3. Search Contact
            4. Delete Contact
            5. Edit Contact
            6. Exit""")
            choice = input("Enter your choice: ")

            if choice == '1':
                self.add_contact()
            elif choice == '2':
                self.view_contacts()
            elif choice == '3':
                self.search_contact()
            elif choice == '4':
                self.delete_contact()
            elif choice == '5':
                self.edit_contact()
            elif choice == '6':
                self.save_contacts()
                print("Exiting the program,,,")
                break
            else: 
                print("Invalid choice. Please try again.")