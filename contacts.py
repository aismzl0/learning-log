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
    # Reject an empty name so we never store a blank key
    if name == "":
        print("Name cannot be empty.")
        # Leave the function early; nothing gets saved
        return 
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


def find_key(contacts, name):
    # Lowercase the taarget once instead of on every loop pass
    target = name.lower()
    # Check each stored name (the dictionary's key)
    for stored_name in contacts:
        # Computer in lowercase so "alice" maatches "Alice"
        if stored_name.lower() == target:
            # Return the name exactly as it is stored, e.g. "Alice"
            return stored_name
    # The loop finished with no match, so report "nothing found"
    return None


def search_contact(contacts):
    # Ask which name to look up and trim accidentalspaces
    name = input("Search name: ").strip()
    # An empty search makes no sense, so stop here
    if name == "":
        print("Name cannot be empty.")
        return
    # Let the helper do the case-insensitive lookup
    key = find_key(contacts, name)
    # None means the helper found no match
    if key is None:
        print(f"{name} not found")
    else:
        # Show the stored spelling and its phone number
        print(f"{key}: {contacts[key]}")


def delete_contact(contacts):
    # Ask which contact to remove
    name = input("Delete name: ").strip()
    # Reuse the same lookup rule as search
    key = find_key(contacts, name)
    # No match: tell the user and leave without touching the data
    if key is None:
        print(f"{name} not found.")
        return
    # Delete using the stored spelling, because dict keys are case-sensitive
    del contacts[key]
    # Save right away so the deletion survives a restart
    save_contacts(contacts)
    print(f"Deleted {key}.")


if __name__ =="__main__":
    # Load existing data once when the program starts
    contacts = load_counts()
    # Keep showing the menu until the user chooses to quit
    while True:
        choice = input("\n1) Add  2) List  3) Search  4) Delete  5) Quit: ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            break
        else:
            print("Please enter 1 to 5.")
