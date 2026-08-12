# Secure File Vault CLI

## Description

Secure File Vault CLI is a command-line application that simulates a file vault for managing filenames in memory. It allows users to add, remove, and view files while handling invalid input and expected errors through custom exceptions. The project was built as part of the Exceptions module to practice exception handling, exception propagation, custom exception hierarchies, and defensive programming.

## Features

- Add files to the vault
- Remove files from the vault
- View files stored in the vault
- Prevent duplicate files
- Handle missing files
- Validate menu options
- Handle invalid user input
- Continue running after expected errors

## Concepts Demonstrated

- Custom exceptions
- Exception inheritance
- Raising exceptions with `raise`
- Handling exceptions with `try` / `except`
- Functions and separation of responsibilities
- Lists and list mutation
- Type hints
- Input validation
- Defensive programming

## How to Run

1. Download or clone this repository.
2. Open the project folder in your IDE or terminal.
3. Make sure Python is installed.
4. Run the program with:

```bash
python secure_file_vault.py
```

## Usage

```text
===== SECURE FILE VAULT =====
1. Add file
2. Remove file
3. View files
4. Access file
5. Exit

Enter option: 1
Enter the file name: secret.txt
secret.txt is added successfully!

===== SECURE FILE VAULT =====
1. Add file
2. Remove file
3. View files
4. Access file
5. Exit

Enter option: 3
Files in the vault:
1. secret.txt
```

## Current Limitations

- No file operations performed (just managing filenames)
- No encryption, password protection, or actual security
- Accessing file does nothing
- No file I/O (files don't actually exist on disk)
- Single-user, no authentication

## Future Improvements

- Add actual file encryption using the `cryptography` library
- Implement password protection with hashing (bcrypt or Argon2)
- Add file operations (read, write, delete, move)
- Create user authentication system
- Add logging and audit trail
- Implement file versioning

## Project Status

Completed as part of Module 1: Exceptions.
The project demonstrates practical exception handling, custom exception hierarchies, defensive programming, and command-line application design.
