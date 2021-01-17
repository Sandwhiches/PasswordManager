import hashlib                                          #preinstalled library for python 3.6+
from cryptography.fernet import Fernet                  #Make sure to have cryptography module installed
import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import string
import random
from validate_email import validate_email




def emailcheck(email, parent_variable):
    if validate_email(email):
        return True
    parent_variable.set('Email must be in proper form')
    return False

def webcheck(web, parent_variable):
    if web == '':
        parent_variable.set('Enter website (Required)')
        return False
    parent_variable.set('Website')
    return True

def passcheck(passwd, parent_variable):
    if passwd == '':
        parent_variable.set('Enter Password (Required)')
        return False
    if len(passwd) < 10:
        parent_variable.set('Password is too short (atleast 10 charas)')
        return False
    if not any(i.isdigit() for i in passwd) or not any(i.isalpha() for i in passwd):
        parent_variable.set('Password must be alphanumeric')
        return False
    parent_variable.set('Password')
    return True

def pass_generator():
    letters = list(string.ascii_letters)
    digits = list(string.digits)
    special = list(string.punctuation)
    del special[6] ; del special[1]
    random.seed()
    passwd = ''
    
    for i in range(24):
        random_letter = random.choice(letters)
        random_digit = random.choice(digits)
        random_special = random.choice(special)
        l = [random_letter,random_digit,random_special]
        passwd = passwd + random.choice(l)
        
    return passwd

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
