from cryptography.fernet import Fernet
import os

# Generate a secret key only if it doesn't exist
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

# Load the secret key
def load_key():
    with open("secret.key", "rb") as key_file:
        return key_file.read()

# Encrypt a file
def encrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    with open(filename + ".enc", "wb") as file:
        file.write(encrypted_data)

    print("✅ File encrypted successfully!")
    print("Encrypted file:", filename + ".enc")

# Decrypt a file
def decrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    output_file = filename.replace(".enc", "_decrypted.txt")

    with open(output_file, "wb") as file:
        file.write(decrypted_data)

    print("✅ File decrypted successfully!")
    print("Decrypted file:", output_file)

# Create key only once
if not os.path.exists("secret.key"):
    generate_key()

print("\n===== FILE ENCRYPTION & DECRYPTION =====")
print("1. Encrypt File")
print("2. Decrypt File")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    filename = input("Enter file name to encrypt: ")
    encrypt_file(filename)

elif choice == "2":
    filename = input("Enter encrypted file name: ")
    decrypt_file(filename)

else:
    print("❌ Invalid choice!")