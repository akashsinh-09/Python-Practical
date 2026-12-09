
from datetime import datetime
import os


class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):

        try:
            entry = input("\nEnter your journal entry: ").strip()

            if not entry:
                print("Error: Journal entry cannot be empty.")
                return

            current_time = datetime.now()
            formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")

            if os.path.exists(self.filename):
                with open(self.filename, "a") as file:
                    file.write(f"[{formatted_time}]\n")
                    file.write(entry + "\n\n")
            else:
                with open(self.filename, "x") as file:
                    file.write(f"[{formatted_time}]\n")
                    file.write(entry + "\n\n")

            print("\nEntry added successfully!")

        except PermissionError:
            print("Error: Permission denied. Cannot access the journal file.")

        except OSError as e:
            print("File Error:", e)

    def view_entries(self):

        try:
            with open(self.filename, "r") as file:
                content = file.read()

                if content.strip():
                    print("\n========== Your Journal Entries ==========")
                    print(content)
                else:
                    print("\nNo journal entries found.")

        except FileNotFoundError:
            print("\nNo journal entries found. Start by adding a new entry!")

        except PermissionError:
            print("\nError: Permission denied. Cannot read the journal file.")

        except OSError as e:
            print("File Error:", e)

    def search_entry(self):

        try:
            keyword = input(
                "\nEnter a keyword or date to search: "
            ).strip()

            if not keyword:
                print("Error: Search keyword cannot be empty.")
                return

            with open(self.filename, "r") as file:
                content = file.read()

                entries = content.strip().split("\n\n")

                matching_entries = []

                for entry in entries:
                    if keyword.lower() in entry.lower():
                        matching_entries.append(entry)

                if matching_entries:
                    print("\n========== Matching Entries ==========")

                    for entry in matching_entries:
                        print(entry)
                        print("--------------------------------------")

                else:
                    print(
                        f"\nNo entries were found for the keyword: {keyword}."
                    )

        except FileNotFoundError:
            print(
                "\nError: The journal file does not exist. "
                "Please add a new entry first."
            )

        except PermissionError:
            print("\nError: Permission denied. Cannot read the journal file.")

        except OSError as e:
            print("File Error:", e)

    def delete_entries(self):

        try:
            if not os.path.exists(self.filename):
                print("\nNo journal entries to delete.")
                return

            confirmation = input(
                "\nAre you sure you want to delete all entries? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                os.remove(self.filename)

                print("\nAll journal entries have been deleted.")

            elif confirmation == "no":
                print("\nDeletion cancelled.")

            else:
                print("\nInvalid input. Please enter yes or no.")

        except PermissionError:
            print("\nError: Permission denied. Cannot delete the journal file.")

        except OSError as e:
            print("File Error:", e)

def main():

    journal = JournalManager()

    while True:

        print("\n====================================")
        print("   Welcome to Personal Journal Manager!")
        print("====================================")

        print("\nPlease select an option:")
        print("\n1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = int(input("\nEnter your choice: "))

        match choice:

            case 1:
                journal.add_entry()

            case 2:
                journal.view_entries()

            case 3:
                journal.search_entry()

            case 4:
                journal.delete_entries()

            case 5:
                print("\nThank you for using Personal Journal Manager. Goodbye!")
                break

            case _:
                print("\nInvalid option. Please select a valid option from the menu.")


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Goodbye!")
