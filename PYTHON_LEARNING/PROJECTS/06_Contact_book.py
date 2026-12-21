# CONTACT BOOK

# Step 1: Contact class:
#   - has name
#   - has phone
#   - has email

# Step 2: ContactBook class:
#   - Add a contact
#   - Search by name
#   - Show all contacts
#   - Delete contact
#   - Save to a file
#   - Load contacts

# Step 3: Add menu

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
    
    def __str__(self):
        return f"{self.name} - {self.phone} - {self.email}"
    
class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, name, phone, email):
        if not name.strip():
            print("You must add a name")
        elif "@" not in email or "." not in email or not email.strip():
            print("Enter a valid email")
        elif not phone.isnumeric() or len(phone) != 10:
            print("Enter a valid phone number")
        else:
            contact = Contact(name, phone, email)
            self.contacts.append(contact) 
    
    def show_contacts(self):
        current_letter = ""
        if self.contacts == []:
            print("Contact list is empty")
        else:
            print("Your contacts: ")
            for contact in sorted(self.contacts, key =lambda contact: contact.name):
                if contact.name[0] != current_letter:
                    print(f"{contact.name[0]}")
                    current_letter = contact.name[0] 
                print(f"{contact.name} - {contact.phone} - {contact.email}")
    
    def search_contact(self, name):
        found = False
        for contact in self.contacts:
            if name.lower() in contact.name.lower():
                found = True
                print(f"{contact}")
        if found != True:
                print("Contact not found")

    def delete_contact(self, name):
        found = False
        for contact in self.contacts:
            if name.lower() == contact.name.lower():
                found = True
                self.contacts.remove(contact)
                print("Contact deleted")
                break
        if not found:
                print("Contact not found")

    def save_contacts(self):
        with open("contacts.txt", "w") as file:
            for contact in self.contacts:
                file.write(f"{contact.name}|{contact.phone}|{contact.email}\n")

    def load_contacts(self):
        try:
            with open("contacts.txt", "r") as file:
                for line in file:
                    parts = line.strip().split("|")
                    name = parts[0]
                    phone = parts[1]
                    email = parts[2]
                    contact = Contact(name, phone, email)
                    self.contacts.append(contact)
        except FileNotFoundError:
            pass


book = ContactBook()
book.load_contacts()

while True:
    print("1. Add contact")
    print("2. Show contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Quit")

    your_choice = input("Enter your choice: ")

    if your_choice == "1":
            name = input("Enter your name: ")
            phone = input("Enter your phone number: ")
            email = input("Enter your email: ")
            book.add_contact(name, phone, email)
    elif your_choice == "2":
        book.show_contacts()
    elif your_choice == "3":
        search = input("Enter the name you want to search: ")
        book.search_contact(search)
    elif your_choice == "4":
        delete = input("Enter the name you want to delete: ")
        book.delete_contact(delete)
    elif your_choice == "5":
        book.save_contacts()
        print("Goodbye!")
        break
    else:
        print("Invalid choice")