import os
from datetime import datetime


class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        entry = input("Enter Journal: ")
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.filename, "a") as f:
            f.write(f"[{date}]\n{entry}\n\n")

        print("Entry Added Successfully!")

    def view_entries(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = f.read()
                print(data if data else "No Entries Found!")
        else:
            print("No Entries Found!")

    def search_entries(self):
        key = input("Enter Keyword: ").lower()

        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = f.read()

            if key in data.lower():
                for entry in data.split("\n\n"):
                    if key in entry.lower():
                        print(entry)
            else:
                print("Entry Not Found!")
        else:
            print("Journal File Not Found!")

    def delete_entries(self):
        if os.path.exists(self.filename):
            confirm = input("Delete All Entries? (yes/no): ")

            if confirm.lower() == "yes":
                os.remove(self.filename)
                print("All Entries Deleted!")
            else:
                print("Deletion Cancelled!")
        else:
            print("No Entries Found!")


def main():
    journal = JournalManager()

    while True:
        print("\n--- PERSONAL JOURNAL MANAGER ---")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Search Entry")
        print("4. Delete Entries")
        print("5. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            journal.add_entry()
        elif choice == "2":
            journal.view_entries()
        elif choice == "3":
            journal.search_entries()
        elif choice == "4":
            journal.delete_entries()
        elif choice == "5":
            print("Thank You! Goodbye!")
            break
        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    main()