"""Contact Book
Create a menu-driven contact management system:
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. Display All Contacts
6. Exit
Use a dictionary to store:
Name > Phone Number
"""
# With dictionary
contact_book = {}

def display_menu():
    print("1.Add Contact")
    print("2.Search Contact")
    print("3.Update Contact")
    print("4.Delete Contact")
    print("5.Display All Contacts")
    print("6.Exit")

def add_contact():
    name = input("Enter the name:")
    phone_number = int(input("Enter the 10 digit number:"))
    contact_book[name] = phone_number
    print(f"Contacts {contact_book[name]} added sucessfully")
    
def search_contact():
    name = input("Enter the name:")
    if name in contact_book:
        print(f"Contact with the {name} is present in the contact book.")
    else:
        print("No such contacts")
        
def update_contact():
    name = input("Enter the name:")
    phone_number = int(input(f"Enter the number to update at {name}:"))
    if name in contact_book:
        contact_book[name] = phone_number
        print(f"Contact at {name} updated with {phone_number}")
    else:
        print(f"No names found with {name}")
        
def delete_contact():
    name = input("Enter the name:")
    if name in contact_book:
        del contact_book[name]
        print("Contact deleted successfully")
    else:
        print("No such contacts to delete")
        
def display_contact():
    print(contact_book)
    
while(True):
    display_menu()
    choice = int(input("Enter your choice:"))
    if choice == 1:
        add_contact()
    elif choice == 2:
        search_contact()
    elif choice == 3:
        update_contact()
    elif choice == 4:
        delete_contact()
    elif choice == 5:
        display_contact()
    elif choice == 6:
        exit()
    else:
        print("Invalid choice selection")


# With the List
# contact_book = []
# def menu():
#     print("1.Add Contact")
#     print("2.Search Contact")
#     print("3.Update Contact")
#     print("4.Delete Contact")
#     print("5.Display All Contacts")
#     print("6.Exit")
    
# def add_contact(): # Add Contact
#     Phone_Number = int(input("Enter 10 Digit Number:"))
#     contact_book.append(Phone_Number)
#     print("Contact Added Sucessfully")
    
# def search_contact():
#     search = int(input("Enter the contact to Search:"))
#     if search in contact_book:
#         print(f"Search compelete the number is {search}")
#     else:
#         print("No such contacts")
        
# def update_contact():
#     search = int(input("Enter the contact to update:"))
#     update = int(input("Enter the updating phone number:"))
#     if search in contact_book:
#         ind = contact_book.index(search)
#         contact_book[ind] = update
#     print(f"The number {search} updated to {update}")
            
# def delete_contact():
#     delete = int(input("Enter the number to delete:"))
#     if delete in contact_book:
#         contact_book.remove(delete)
#     else:
#         print("No such numbers in list")
#     print(f"The number {delete} is deleted.")
    
# def display_contact():
#     print(contact_book)
    
# while(True):
#     menu()
#     choice = int(input("Enter your choice:"))
#     if choice == 1:
#         add_contact()
#     elif choice == 2:
#         search_contact()
#     elif choice == 3:
#         update_contact()
#     elif choice == 4:
#         delete_contact()
#     elif choice == 5:
#         display_contact()
#     else:
#         exit()
