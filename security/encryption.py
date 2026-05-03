from cryptography.fernet import Fernet

# generate key (run once and save it)
def generate_key():
    return Fernet.generate_key()

def encrypt_file(filename, key):
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted = f.encrypt(data)

    with open(filename, "wb") as file:
        file.write(encrypted)

def decrypt_file(filename, key):
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    decrypted = f.decrypt(data)

    with open(filename, "wb") as file:
        file.write(decrypted)