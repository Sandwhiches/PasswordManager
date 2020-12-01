import bcrypt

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
