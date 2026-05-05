try:
    with open("shopping_list push -u origin main.txt", "x") as f:
        f.write("Shopping List Manager\n")
        f.write("Created 4/28/26\n")
        f.write("item\n")
        f.write("No item yet\n")
        
        print("Shopping list initialize")
        
except FileExistsError:
    print("file Already Exist")
 
 import os

def shopping_manager():
    file_name = "shopping_list.txt"

    while True:
        print("\n--- Shopping List Manager ---")
        print("1. Initialize/Reset List (Student A)")
        print("2. Add Items (Student B)")
        print("3. View List & Count (Student C)")
        print("4. Search & Delete (All Members)")
        print("5. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            with open(file_name, "w") as f:
                f.write("ITEM | QUANTITY\n")
            print("File initialized.")

        elif choice == '2':
            item = input("Enter item name: ")
            qty = input("Enter quantity: ")
            with open(file_name, "a") as f:
                f.write(f"{item} | {qty}\n")
    