import string
import random
def pass_generator():
    letters = list(string.ascii_letters)
    digits = list(string.digits)
    special = list(string.punctuation)
    del special[6] ; del special[1]
    # random.seed()
    passwd = ''
    
    for i in range(24):
        random_letter = random.choice(letters)
        random_digit = random.choice(digits)
        random_special = random.choice(special)
        l = [random_letter,random_digit,random_special]
        passwd = passwd + random.choice(l)
        
    return passwd

print(pass_generator())