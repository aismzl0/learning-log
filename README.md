<!-- A single "#" makes the project title, the biggest heading -->

# Contacts CLI

<!-- One or two sentences: what it is and who it is for -->
<!-- Example: A command-line address book written in Python ... -->

A command-line address book written in Python. It stores names and phone numbers in a local JSON file, so your contacts are still there the next time you run it.

<!-- "##" makes a section heading -->

## Features

<!-- A "-" at the start of a line makes a bullet point -->

- Add a contact (name and phone)
- List all contacts, sorted by name
- Search by name (case-insensitive)
- Delete by name (case-insensitive)
- Contacts are saved to `contacts.json` after every change, so they persist between runs

## How to run

<!-- Tell the reader which Python version is needed -->

Requires Python 3.12 or newer.

<!-- Three backticks open and close a code block -->

`python contacts.py`

## Design decisions

<!-- This is the most valuable part: explain WHY, in your own words -->

- **Dictionary for storage:** Each name is a key and each phone number is its value. Keys are unique, so one name maps to exactly one number, and I can read or delete an entry by its name directly instead of scanning a list of pairs.
- **JSON file, saved after every change:** If the program crashes or the window is closed, nothing already entered is lost. Saving only on exit would lose all changes from that session.
- **Helper function `find_key`:** Search and delete both need a case-insensitive lookup. Keeping that logic in one place means a future rule change only has to be made once.

## Known limitations

- Names that differ only by case (for example `Alice` and `alice`) can both be stored.

## What I learned

- Opening files with `with` guarantees they are closed even if an error occurs, which prevents resource leaks.
- Accessing a missing dictionary key raises `KeyError`, so I check with `in` or use `get()` first.
