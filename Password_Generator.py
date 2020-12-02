import string
import random
def pass_generator():
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation
    passwd = ''
    
    for i in range(24):
        random_letter = random.choice(letters)
        random_digit = random.choice(digits)
        random_special = random.choice(special)
        l = [random_letter,random_digit,random_special]
        passwd = passwd + random.choice(l)
        
    return passwd
