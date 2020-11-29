from cryptography.fernet import Fernet #please make sure you have the module -'cryptography' installed

key = Fernet.generate_key()
f = Fernet(key)

def encrypt(plaintext):
    return f.encrypt(plaintext)

def decrypt(encryptedtext):
    return f.decrypt(encryptedtext)
