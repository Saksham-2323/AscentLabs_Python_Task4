"""Campus Slang Dictionary: look up hostel slang, add your own, and keep it saved."""

import difflib
import json
from pathlib import Path

SLANG_FILE = Path("slang.json")

DEFAULT_SLANG = {
    "proxy": "Marking attendance for a friend who isn't in class.",
    "bunk": "To skip a class or lecture.",
    "backlog": "A subject you failed and have to clear later.",
    "all-nighter": "Studying (or gaming) through the whole night.",
    "jugaad": "A clever, low-cost workaround for a problem.",
    "mess": "The hostel dining hall.",
    "fresher": "A first-year student.",
    "mass bunk": "When the whole class skips a lecture together.",
}

MENU = """
=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit
"""


# ---------- Dictionary functions (they return values, never print) ----------

def normalise(term):
    """Tidy a term so 'Proxy ', 'PROXY' and 'proxy' all match."""
    return term.strip().lower()


def find_meaning(slang, term):
    """Return the meaning of a term, or None if it isn't in the dictionary."""
    return slang.get(normalise(term))


def suggest_similar(slang, term):
    """Return up to three existing terms that look like the one typed."""
    return difflib.get_close_matches(normalise(term), slang.keys(), n=3, cutoff=0.6)


def add_term(slang, term, meaning):
    """Add a new term and return the key it was stored under."""
    key = normalise(term)
    meaning = meaning.strip()
    if not key or not meaning:
        raise ValueError("Both the term and its meaning are needed.")
    if key in slang:
        raise ValueError(f'"{key}" is already in the dictionary. Use option 3 to edit it.')
    slang[key] = meaning
    return key


def edit_term(slang, term, new_meaning):
    """Change the meaning of an existing term and return its key."""
    key = normalise(term)
    new_meaning = new_meaning.strip()
    if key not in slang:
        raise ValueError(f'"{key}" isn\'t in the dictionary yet.')
    if not new_meaning:
        raise ValueError("The new meaning can't be empty.")
    slang[key] = new_meaning
    return key


def delete_term(slang, term):
    """Remove a term and return its key."""
    key = normalise(term)
    if key not in slang:
        raise ValueError(f'"{key}" isn\'t in the dictionary yet.')
    del slang[key]
    return key


# ---------- Saving and loading ----------

def load_slang():
    """Load saved slang, or start with the built-in terms."""
    if SLANG_FILE.exists():
        try:
            saved = json.loads(SLANG_FILE.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                return saved
        except (json.JSONDecodeError, OSError):
            pass
        print(f"Couldn't read {SLANG_FILE}, starting with the built-in terms.")
    return dict(DEFAULT_SLANG)


def save_slang(slang):
    try:
        SLANG_FILE.write_text(
            json.dumps(slang, indent=2, ensure_ascii=False), encoding="utf-8"
        )
    except OSError:
        print(f"Warning: couldn't save to {SLANG_FILE}.")


# ---------- Menu actions (the only place that talks to the user) ----------

def handle_search(slang):
    term = input("Term to look up: ")
    if not normalise(term):
        print("Please type a term to search for.")
        return
    meaning = find_meaning(slang, term)
    if meaning is not None:
        print(f'{normalise(term)}: {meaning}')
        return
    print(f'Sorry, "{normalise(term)}" isn\'t in the dictionary yet.')
    similar = suggest_similar(slang, term)
    if similar:
        print("Did you mean: " + ", ".join(similar) + "?")
    print("Choose option 2 to add it.")


def handle_add(slang):
    term = input("New term: ")
    meaning = input("What does it mean? ")
    try:
        key = add_term(slang, term, meaning)
    except ValueError as error:
        print(error)
    else:
        print(f'Added "{key}".')


def handle_edit(slang):
    term = input("Which term do you want to edit? ")
    new_meaning = input("New meaning: ")
    try:
        key = edit_term(slang, term, new_meaning)
    except ValueError as error:
        print(error)
    else:
        print(f'Updated "{key}".')


def handle_delete(slang):
    term = input("Which term do you want to delete? ")
    if find_meaning(slang, term) is None:
        print(f'"{normalise(term)}" isn\'t in the dictionary yet.')
        return
    if input(f'Delete "{normalise(term)}"? (y/n): ').strip().lower() != "y":
        print("Cancelled, nothing was deleted.")
        return
    print(f'Deleted "{delete_term(slang, term)}".')


def handle_show_all(slang):
    if not slang:
        print("The dictionary is empty. Add some slang with option 2.")
        return
    print(f"\nAll terms ({len(slang)}):")
    width = max(len(term) for term in slang)
    for term in sorted(slang):
        print(f"  {term.ljust(width)}  -  {slang[term]}")


def main():
    slang = load_slang()
    actions = {
        "1": handle_search,
        "2": handle_add,
        "3": handle_edit,
        "4": handle_delete,
        "5": handle_show_all,
    }
    changes_data = {"2", "3", "4"}

    print(f"Loaded {len(slang)} term(s).")
    while True:
        print(MENU)
        choice = input("Choose an option (1-6): ").strip()
        if choice == "6":
            print("Bye! Keep it hostel-ready.")
            break
        action = actions.get(choice)
        if action is None:
            print("Please enter a number from 1 to 6.")
            continue
        action(slang)
        if choice in changes_data:
            save_slang(slang)


if __name__ == "__main__":
    main()
