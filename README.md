# AscentLabs_Python_Task4: Campus Slang Dictionary

A command-line dictionary of campus and hostel slang. Look up what a word means, add your own terms, and show it off to friends.

Slang is stored as key-value pairs (term: meaning) in a Python dictionary, and a simple menu ties everything together.

## Features

- Search for a term and get its meaning, or a friendly "not found" message
- Add new slang (empty entries and duplicates are rejected)
- **Level-ups:**
  - Edit the meaning of an existing term
  - Delete a term (it asks you to confirm first)
  - Case-insensitive search, so `Proxy`, `PROXY` and `proxy` all work
  - Show all terms in alphabetical order
- **My own extras:**
  - Your slang is saved to `slang.json` and reloaded next time you start the program
  - "Did you mean...?" suggestions when you mistype a term

## How to run

You need Python 3.8 or newer. No extra packages are required.

```bash
git clone https://github.com/Saksham-2323/AscentLabs_Python_Task4.git
cd AscentLabs_Python_Task4
python slang_dictionary.py
```

On some systems the command is `python3 slang_dictionary.py`.

## Sample output

```
Loaded 8 term(s).

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 1
Term to look up: Ghosting
Sorry, "ghosting" isn't in the dictionary yet.
Choose option 2 to add it.

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 2
New term: Ghosting
What does it mean? Suddenly ignoring someone
without giving any explanation.Added "ghosting".

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 5
Please enter a number from 1 to 6.

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 5

All terms (9):
  all-nighter  -  Studying (or gaming) through the whole night.
  backlog      -  A subject you failed and have to clear later.
  bunk         -  To skip a class or lecture.
  fresher      -  A first-year student.
  ghosting     -  Suddenly ignoring someone
  jugaad       -  A clever, low-cost workaround for a problem.
  mass bunk    -  When the whole class skips a lecture together.
  mess         -  The hostel dining hall.
  proxy        -  Marking attendance for a friend who isn't in class.

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 4
Which term do you want to delete? Ghosting
Delete "ghosting"? (y/n): y
Deleted "ghosting".

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 5

All terms (8):
  all-nighter  -  Studying (or gaming) through the whole night.
  backlog      -  A subject you failed and have to clear later.
  bunk         -  To skip a class or lecture.
  fresher      -  A first-year student.
  jugaad       -  A clever, low-cost workaround for a problem.
  mass bunk    -  When the whole class skips a lecture together.
  mess         -  The hostel dining hall.
  proxy        -  Marking attendance for a friend who isn't in class.

=== Campus Slang Dictionary ===
1. Search for a term
2. Add a new term
3. Edit a meaning
4. Delete a term
5. Show all terms
6. Quit

Choose an option (1-6): 6
Bye! Keep it hostel-ready.
```



## What I learned

Storing data as key-value pairs in a dictionary, searching and updating it, handling bad input, and saving data to a JSON file.
