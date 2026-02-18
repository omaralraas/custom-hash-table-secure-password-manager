from hash_table import HashTable
from security import generate_salt, hash_password, verify_password


def add_credential(manager):
    website = input("Enter website: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    salt = generate_salt()
    password_hash = hash_password(password, salt)

    manager.insert(website, username, password_hash, salt)
    print("Credential stored securely.")


def retrieve_credential(manager):
    website = input("Enter website to retrieve: ")
    node = manager.search(website)

    if node:
        print("Username:", node.username)

        verify = input("Verify password? (y/n): ")
        if verify.lower() == "y":
            attempt = input("Enter password: ")
            if verify_password(node.password_hash, attempt, node.salt):
                print("Password correct.")
            else:
                print("Incorrect password.")
    else:
        print("Credential not found.")


def delete_credential(manager):
    website = input("Enter website to delete: ")

    if manager.delete(website):
        print("Credential deleted.")
    else:
        print("Credential not found.")


def main():
    manager = HashTable()

    while True:
        print("\nCustom Hash Table Password Manager")
        print("1. Add Credential")
        print("2. Retrieve Credential")
        print("3. Delete Credential")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_credential(manager)
        elif choice == "2":
            retrieve_credential(manager)
        elif choice == "3":
            delete_credential(manager)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
