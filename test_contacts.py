# Import only the function we want to test from our own program
from contacts import find_key


def test_finds_exact_name():
    # A small fake address book, so the test needs no real file
    contacts = {"Alice": "555-0101", "Bob": "555-0102"}
    # assert means: "this must be true, otherwise the test fails"
    assert find_key(contacts, "Alice") == "Alice"


def test_ignores_case_and_return_stored_spelling():
    contacts = {"Alice": "555-0101"}
    # Seearching "alice" should still return the name as it is stored
    assert find_key(contacts, "alice") == "Alice"


def test_returns_none_when_missing():
    contacts = {"Alice": "555-0101"}
    # A name that does not exist should give none, not crash
    assert find_key(contacts, "Zed") is None


def test_return_none_for_empty_contacts():
    # An empty address book is an edge case worth checking
    assert find_key({}, "Alice") is None