import hashlib                                          #preinstalled library for python 3.6+
from cryptography.fernet import Fernet                  #Make sure to have cryptography module installed
import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC



def hasher(text):
    salt = bytes('jojos','ascii')
    byte_text = bytes(text,"ascii")
    hashed = hashlib.pbkdf2_hmac('sha256', byte_text, salt, 420069)
    return hashed.hex()

def check_hash(NormalText,HashedText):                      #checking whether the user inputed text matches the hashed value in the database
    if hasher(NormalText) == HashedText:
        return True
    else:
        return False

def createkey(passwd):
    passwd = hasher(hasher('ejsfkhvnjfhdknfkjqwef{}[[[{fwe*^*(#^$#47648@@@379648\\3726478235732648$#^%&$%*^(%&*%$*^%*^wefwq+--_--____ppppefee^^^vnqclwevnqwvqrev' + passwd + 'fjfefekfnkejrgfhjqwfwefwef')) # This is input in the form of a string
    passwd = passwd.encode()  # Convert to type bytes
    salt = b'bizzjoadvenjoarretur\\e2Z9:;;;&77\\7&;834(785\\6763\\45t-|\\-8v9y\\ctng5y{}t8745y78tuerhg\\iwerhg5734957\\'
    kdf = PBKDF2HMAC(
        algorithm = hashes.SHA512_256(),
        length = 32,
        salt = salt,
        iterations = 100009,
        backend = default_backend()
        )
    key = base64.urlsafe_b64encode(kdf.derive(passwd))  # Can only use kdf once
    return key

def encrypted(key, text):
    key = Fernet(key)
    text = text.encode()
    return key.encrypt(text)

def decrypted(key, text):
    key = Fernet(key)
    return key.decrypt(text).decode()

