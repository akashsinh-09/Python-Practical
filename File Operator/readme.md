#  File Operator

A simple Python-based Personal Journal Manager that allows users to create, view, search, and delete personal journal entries using file handling.

##  Project Overview

The Personal Journal Manager is a menu-driven Python application developed using Object-Oriented Programming (OOP).

It uses text file handling to store journal entries permanently in a file named `journal.txt`. Each journal entry includes a timestamp and the user's written content.

The application also implements exception handling to manage file-related errors and invalid user inputs.

##  Features

- **Add a New Entry:** Write and save new journal entries with automatic timestamps.
- **View All Entries:** Display all previously saved journal entries.
- **Search Entries:** Search journal entries using specific keywords or dates.
- **Delete All Entries:** Delete the journal file after user confirmation.
- **Exception Handling:** Handle errors such as `FileNotFoundError`, `PermissionError`, and invalid inputs.
- **Menu-Driven Interface:** Simple console-based interface using Python's `match-case`.

📂 Project Structure

File Operator/
│
├── file.py
├── journal.txt
└── README.md

##  Screenshots

### 1. Add a New Entry
![Add Entry](screenshots/add.png)

### 2. View All Entries
![View Entries](screenshots/view.png)

### 3. Search for an Entry
![Search Entry](screenshots/search.png)

### 4. Delete All Entries
![Delete Entries](screenshots/Delete.png)

### 5. Exit Application
![Exit](screenshots/exit.png)


##  Learning Objectives

Through this project, I practiced:

- Understanding Python file handling operations.
- Working with different file modes.
- Implementing classes, objects, and instance methods.
- Using exception handling for file operations.
- Working with Python's datetime module.
- Implementing menu-driven programs using match-case.
