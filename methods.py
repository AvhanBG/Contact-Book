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
        firstname = input("Enter contact firstname: ").capitalize().strip()
        
        lastname = input("Enter contact lastname: ").capitalize().strip()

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

        name = f"{firstname} {lastname}"
        self.contacts[name] = {
            "phone": phone,
            "email": email
        }
        self.save_contacts()
        print(f"Contact {name} added successfully.")

    def view_contacts(self):
        if not self.contacts:
            print("No contacts found.")
            return
        
        for name, details in self.contacts.items():
            print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")

    def search_contact(self):
        search = input("Enter the name of the contact you would like to search for: ").capitalize().strip()
        if not os.path.exists('contacts.json'):
            print("No contacts found.")
            return

        if search in self.contacts:
            print(f"Name: {search}, Phone: {self.contacts[search]['phone']}, Email: {self.contacts[search]['email']}")
        else:
            print(f"Contact {search} not found.")

    def delete_contact(self):
        delete = input("Enter the name of the contact you would like to delete: ").capitalize().strip()

        if delete in self.contacts:
            del self.contacts[delete]
            self.save_contacts()
            print(f"Contact {delete} deleted successfully.")
        else:
            print(f"Contact {delete} not found.")

    def main(self):
        while True:
            print("""Contact Book
            1. Add Contact
            2. View Contacts
            3. Search Contact
            4. Delete Contact
            5. Exit""")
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
                self.save_contacts()
                print("Exiting the program,,,")
                break
            else: 
                print("Invalid choice. Please try again.")