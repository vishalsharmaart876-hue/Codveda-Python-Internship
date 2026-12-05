
from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"


def generate_key():
    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    print("Encryption key generated successfully!")


def load_key():
    if not os.path.exists(KEY_FILE):
        raise FileNotFoundError("Encryption key not found!")

    with open(KEY_FILE, "rb") as file:
        return file.read()


def encrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

    encrypted_filename = filename + ".encrypted"

    with open(encrypted_filename, "wb") as file:
        file.write(encrypted_data)

    print("File encrypted successfully!")
    print("Encrypted file:", encrypted_filename)


def decrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    decrypted_filename = filename.replace(".encrypted", "_decrypted")

    with open(decrypted_filename, "wb") as file:
        file.write(decrypted_data)

    print("File decrypted successfully!")
    print("Decrypted file:", decrypted_filename)


def main():
    print("\n--- File Encryption and Decryption ---")
    print("1. Generate Encryption Key")
    print("2. Encrypt File")
    print("3. Decrypt File")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            generate_key()

        elif choice == "2":
            filename = input("Enter file name: ")
            encrypt_file(filename)

        elif choice == "3":
            filename = input("Enter encrypted file name: ")
            decrypt_file(filename)

        else:
            print("Invalid choice!")

    except FileNotFoundError as error:
        print("File Error:", error)

    except Exception as error:
        print("Operation failed:", error)


if __name__ == "__main__":
    main()
