import sqlite3
import re

# Connect to SQLite database
conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()

# Create contacts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

conn.commit()

# Validate email
def valid_email(email):
    pattern = r'^[\w.-]+@[\w.-]+\.\w+$'
    return re.match(pattern, email) is not None

# Add a new contact
def add_contact():
    print("\n--- ADD NEW CONTACT ---")

    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone or not email:
        print("All fields are required!")
        return

    if not phone.isdigit() or len(phone) < 7:
        print("Enter a valid phone number!")
        return

    if not valid_email(email):
        print("Enter a valid email address!")
        return

    cursor.execute(
        "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
        (name, phone, email)
    )

    conn.commit()
    print("Contact added successfully!")

# Display all contacts
def view_contacts():
    print("\n--- SAVED CONTACTS ---")

    cursor.execute("SELECT * FROM contacts")
    contacts = cursor.fetchall()

    if not contacts:
        print("No contacts found.")
        return

    for contact in contacts:
        print("------------------------------")
        print("ID:", contact[0])
        print("Name:", contact[1])
        print("Phone:", contact[2])
        print("Email:", contact[3])

    print("------------------------------")

# Search contact by name
def search_contact():
    print("\n--- SEARCH CONTACT ---")

    name = input("Enter name to search: ").strip()

    cursor.execute(
        "SELECT * FROM contacts WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    results = cursor.fetchall()

    if results:
        for contact in results:
            print("\nContact Found!")
            print("ID:", contact[0])
            print("Name:", contact[1])
            print("Phone:", contact[2])
            print("Email:", contact[3])
    else:
        print("Contact not found.")

# Update an existing contact
def update_contact():
    print("\n--- UPDATE CONTACT ---")

    contact_id = input("Enter contact ID to update: ").strip()

    if not contact_id.isdigit():
        print("Invalid contact ID!")
        return

    cursor.execute(
        "SELECT * FROM contacts WHERE id = ?",
        (int(contact_id),)
    )

    contact = cursor.fetchone()

    if not contact:
        print("Contact not found!")
        return

    print("Leave a field empty to keep its old value.")

    name = input(f"Enter new name [{contact[1]}]: ").strip()
    phone = input(f"Enter new phone [{contact[2]}]: ").strip()
    email = input(f"Enter new email [{contact[3]}]: ").strip()

    name = name or contact[1]
    phone = phone or contact[2]
    email = email or contact[3]

    if not phone.isdigit() or len(phone) < 7:
        print("Invalid phone number!")
        return

    if not valid_email(email):
        print("Invalid email address!")
        return

    cursor.execute("""
        UPDATE contacts
        SET name = ?, phone = ?, email = ?
        WHERE id = ?
    """, (name, phone, email, int(contact_id)))

    conn.commit()
    print("Contact updated successfully!")

# Delete an existing contact
def delete_contact():
    print("\n--- DELETE CONTACT ---")

    contact_id = input("Enter contact ID to delete: ").strip()

    if not contact_id.isdigit():
        print("Invalid contact ID!")
        return

    cursor.execute(
        "SELECT * FROM contacts WHERE id = ?",
        (int(contact_id),)
    )

    contact = cursor.fetchone()

    if not contact:
        print("Contact not found!")
        return

    print("Contact:", contact[1])
    confirm = input("Are you sure you want to delete? (y/n): ").lower()

    if confirm == 'y':
        cursor.execute(
            "DELETE FROM contacts WHERE id = ?",
            (int(contact_id),)
        )
        conn.commit()
        print("Contact deleted successfully!")
    else:
        print("Deletion cancelled.")

# Main menu
def main():
    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("==================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_contact()

        elif choice == '2':
            view_contacts()

        elif choice == '3':
            search_contact()

        elif choice == '4':
            update_contact()

        elif choice == '5':
            delete_contact()

        elif choice == '6':
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    try:
        main()
    finally:
        conn.close()