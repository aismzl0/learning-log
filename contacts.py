import json


# Name of the file where contacts are stored between runs
DATA_FILE = "contacts.json"

def load_counts():
    # Try to read saved contacts from disk
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            # json.load turns the file's text back into a Python dict
            return json.load(f)
    except FileNotFoundError:
        # First run: no file yet, so start with an empty address book
        return {}


def save_contacts(contacts):
    # Open the file for writing; this replaces the old content
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        # json.dump writes the dict as text; indent makes it human-readable
        json.dump(contacts, f, indent=2)


def add_contact(contacts):
    # Ask for the name and remove accidental spaces at the edges
    name = input("Name:").strip()
    # Ask for the phone number the same way
    phone = input("Phone: ").strip()
    # Store it: the name is the key, the phone is the value
    contacts[name] = phone
    # Save right away so a crash cannot lose this entry
    save_contacts(contacts)
    print(f"Save {name}.")


def list_contacts(contacts):
    # Tell the user when there is nothing to show
    if len(contacts) == 0:
        print("No contacts yet.")
        return
    # items() gives (name, phone) pairs; sorted() orders them by name
    for name, phone in sorted(contacts.items()):
        print(f"{name}: {phone}")


if __name__ =="__main__":
    # Load existing data once when the program starts
    contacts = load_counts()
    # Keep showing the menu until the user chooses to quit
    while True:
        choice = input("\n1) Add  2) List  3) Quit:").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            break
        else:
            print("Please enter 1, 2 or 3.")

