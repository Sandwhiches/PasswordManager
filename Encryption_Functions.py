import hashlib                                          #preinstalled library for python 3.6+
from cryptography.fernet import Fernet                  #Make sure to have cryptography module installed

def hash(text):
    salt = bytes('jojos','ascii')
    byte_text = bytes(text,"ascii")
    hashed = hashlib.pbkdf2_hmac('sha256', byte_text, salt, 420069)
    return hashed.hex()

def check_hash(NormalText,HashedText):                      #checking whether the user inputed text matches the hashed value in the database
    if hash(NormalText) == HashedText:
        return True
    else:
        return False

def createkey():
    key = Fernet.generate_key()                             
    return Fernet(key)

def encrypt(plaintext, key):
    byte_text = bytes(plaintext,"ascii")                            #converting string to bytes
    encryptedtext =  key.encrypt(byte_text)                           #encrypting the text
    encrypted_in_stringform = encryptedtext.decode('utf-8')         #converting bytes to regular string
    return encrypted_in_stringform

def decrypt(encryptedtext, key):
    encrypted_byteform = bytes(encryptedtext,"ascii")              #converting string to bytes
    plaintext_byteform = key.decrypt(encrypted_byteform)             #decrypting the text
    plaintext_in_stringform = plaintext_byteform.decode('utf-8')   #converting bytes to regular string
    return plaintext_in_stringform

print(hash("Password"))
print(check_hash("Password",hash("password")))