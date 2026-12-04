
from cryptography.fernet import Fernet
import os


# Generate encryption key
def generate_key():

    key = Fernet.generate_key()

    with open("secret.key", "wb") as key_file:
        key_file.write(key)

    print("Encryption key generated successfully!")


# Load encryption key
def load_key():

    if not os.path.exists("secret.key"):
        print("Encryption key not found!")
        return None

    with open("secret.key", "rb") as key_file:
        key = key_file.read()

    return key


# Encrypt file
def encrypt_file():

    key = load_key()

    if key is None:
        return

    fernet = Fernet(key)

    filename = input("Enter file name to encrypt: ")

    try:
        with open(filename, "rb") as file:
            original_data = file.read()

        encrypted_data = fernet.encrypt(original_data)

        output_file = "encrypted_file.txt"

        with open(output_file, "wb") as file:
            file.write(encrypted_data)

        print("File encrypted successfully!")
        print("Saved as:", output_file)

    except FileNotFoundError:
        print("Error: File not found!")

    except OSError as error:
        print("File error:", error)


# Decrypt file
def decrypt_file():

    key = load_key()

    if key is None:
        return

    fernet = Fernet(key)

    filename = input("Enter encrypted file name: ")

    try:
        with open(filename, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = fernet.decrypt(encrypted_data)

        output_file = "decrypted_file.txt"

        with open(output_file, "wb") as file:
            file.write(decrypted_data)

        print("File decrypted successfully!")
        print("Saved as:", output_file)

    except FileNotFoundError:
        print("Error: File not found!")

    except OSError as error:
        print("File error:", error)

    except Exception:
        print("Decryption failed! Wrong key or corrupted file.")


# Main application
def main():

    while True:

        print("\n===== FILE ENCRYPTION SYSTEM =====")

        print("1. Generate Encryption Key")
        print("2. Encrypt File")
        print("3. Decrypt File")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_key()

        elif choice == "2":
            encrypt_file()

        elif choice == "3":
            decrypt_file()

        elif choice == "4":
            print("Exiting application...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
