import sqlite3
conn = sqlite3.connect("contact_master.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS contacts(name TEXT, number TEXT)''')
conn.commit()

def add_contact():
    # 1. GET AND VALIDATE INPUT
    name = input("Enter the contact name: ").title()
    while not name.strip() or any(char.isdigit() for char in name):
        print("Invalid contact name. Please enter a valid name.")
        name = input("Enter the contact name: ").title()

    number = input("Enter the contact number: ")
    while not number.isdigit() or len(number) != 10:
        print("Invalid contact number. Please enter a valid 10-digit number.")
        number = input("Enter the contact number: ")

    # 2. CHECK FOR DUPLICATES IN THE DATABASE
    # Notice we pass (name,) as a tuple. Python requires the comma if there is only one item.
    cursor.execute("SELECT * FROM contacts WHERE name = ?", (name,))
    if cursor.fetchone():
        print(f"Contact '{name}' already exists. Use the Update option.")
        return # Stop the function here

    # 3. INSERT INTO THE DATABASE
    cursor.execute("INSERT INTO contacts (name, number) VALUES (?, ?)", (name, number))
    
    # 4. SAVE THE CHANGES
    conn.commit()
    print(f"Contact '{name}' added successfully!")     
def view_contacts():
    cursor.execute("SELECT * FROM contacts")
    contacts = cursor.fetchall()
    if contacts:
        print("\nContacts:")
        for name, number in contacts:
            print(f"Name: {name}, Number: {number}")
    else:
        print("No contacts found.")
   

def delete_contact():
    name = input("Enter the contact name to delete: ").title()
    cursor.execute("DELETE FROM contacts WHERE name = ?", (name,))
    if cursor.rowcount == 0:
        print(f"Contact '{name}' not found.")
    else:
        conn.commit()
        print(f"Contact '{name}' deleted successfully!")
    
    
def update_contact():
    name = input("Enter the contact name to update: ").title()
    new_number = input("Enter the new contact number: ")
    
    # 1. Validate the new number
    while not new_number.isdigit() or len(new_number) != 10:
        print("Invalid contact number. Please enter a valid 10-digit number.")
        new_number = input("Enter the new contact number: ")
        
    # 2. Give the order to UPDATE directly! No SELECT needed.
    cursor.execute("UPDATE contacts SET number = ? WHERE name = ?", (new_number, name))
    
    # 3. Ask the database if it actually found and updated anyone
    if cursor.rowcount == 0:
        print(f"Contact '{name}' not found.")
    else:
        conn.commit()
        print(f"Contact '{name}' updated successfully!")

    
while True :

    print("\nContact Management System")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Delete Contact")
    print("4. Update Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        delete_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        print("Exiting the Contact Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")  
    
                            
