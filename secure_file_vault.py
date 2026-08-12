class VaultError(Exception):
    pass


class DuplicateFileError(VaultError):
    pass


class FileNotFound(VaultError):
    pass


class InvalidOption(VaultError):
    pass


def add_file(file_name: str, files: list[str]):
    if file_name not in files:
        files.append(file_name)
    else:
        raise DuplicateFileError("File already exists!")


def remove_file(file_name: str, files: list[str]):
    if file_name in files:
        files.remove(file_name)
    else:
        raise FileNotFound("File not found!")


def view_files(files: list[str]):
    if not files:
        print("There are no files in the vault!")
    else:
        print("Files in the vault:")
        for i, f in enumerate(files, 1):
            print(f"{i}. {f}")


def access_file():
    pass  # as didn't konw about file handling yet.


def main():
    files = []

    while True:
        print(
            f"\n===== SECURE FILE VAULT =====\n"
            f"1. Add file\n"
            f"2. Remove file\n"
            f"3. View files\n"
            f"4. Access file\n"
            f"5. Exit"
        )

        try:

            option = int(input("Enter option: "))

            if option == 1:

                file_name = input("Enter the file name: ")
                add_file(file_name, files)
                print(f"{file_name} is added successfully!")

            elif option == 2:

                file_name = input("Enter the file name: ")
                remove_file(file_name, files)
                print(f"{file_name} is removed successfully!")

            elif option == 3:

                view_files(files)

            elif option == 4:
                print("Dont know file handling yet.")

            elif option == 5:
                print("Thank you for using vault.")
                break
            else:
                raise InvalidOption("Please enter valid option!")

        except ValueError:
            print("Invalid input!")
        except VaultError as e:
            print(e)


main()
