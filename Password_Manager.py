import os
import json
from cryptography.fernet import Fernet

# File to store encrypted data
DATA_FILE = "passwords.dat"
KEY_FILE = "key.key"

# Generate key if not exists
def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
    else:
        with open(KEY_FILE, "rb") as key_file:
            key = key_file.read()
    return Fernet(key)

# Load password data
def load_data(fernet):
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "rb") as file:
        encrypted_data = file.read()
    if encrypted_data:
        decrypted_data = fernet.decrypt(encrypted_data)
        return json.loads(decrypted_data.decode())
    return {}

# Save password data
def save_data(data, fernet):
    encrypted_data = fernet.encrypt(json.dumps(data).encode())
    with open(DATA_FILE, "wb") as file:
        file.write(encrypted_data)

# Main program
def main():
    print("🔐 Simple Password Manager")
    fernet = generate_key()
    passwords = load_data(fernet)

    while True:
        print("\nMenu:")
        print("1. Save new password")
        print("2. Retrieve password")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            site = input("Enter website name: ")
            username = input("Enter username/email: ")
            pwd = input("Enter password: ")
            passwords[site] = {"username": username, "password": pwd}
            save_data(passwords, fernet)
            print("✅ Password saved securely!")

        elif choice == "2":
            site = input("Enter website name: ")
            if site in passwords:
                print(f"Username: {passwords[site]['username']}")
                print(f"Password: {passwords[site]['password']}")
            else:
                print("❌ No details found for this site.")

        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
