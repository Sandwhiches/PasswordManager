import bcrypt                                           #make sure to have bcrypt module installed
from cryptography.fernet import Fernet                  #Make sure to have cryptography module installed

def hash(text):
    byte_text = bytes(text,"ascii")                         #converting string to bytes as the bycrypt fuction only accepts bytes as the argument
    salt = bcrypt.gensalt()                                 #hashing the given text
    hashed = bcrypt.hashpw(byte_text,salt)
    hashed_in_stringform = hashed.decode('utf-8')           #converting bytes to utf-8 (ie, readable string)
    return hashed_in_stringform 


def check_hash(NormalText,HashedText):                      #checking whether the user inputed text matches the hashed value in the database
    Normal_ByteForm = bytes(NormalText,'ascii')             #converting both values into binary strings(bytes)
    Hashed_ByteForm = bytes(HashedText,"ascii")
    if bcrypt.checkpw(Normal_ByteForm , Hashed_ByteForm):
        return True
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
