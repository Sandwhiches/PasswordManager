import bcrypt
#make sure the strings entered in the two functions(hash and check_hash) are binary strings ie, strings which start with b'..' for example b'Hello'

def hash(text):                         #hashing the given text
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(text,salt)
    return hashed

def check_hash(NormalText,HashedText):  #checking whether the user inputed text matches the hashed value in the database
    if bcrypt.checkpw(NormalText , HashedText):
        return True
    return False
