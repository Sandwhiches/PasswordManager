import mysql.connector
import random
mydb = mysql.connector.connect(host = "localhost",user = 'root', passwd = 'root')

print('''What Would You Like To Do?:
A)Generate a password
B)Save An Existing password and site
C) View list of Website and Password''')
which = input("Enter:")

mycursor = mydb.cursor()

if which == "A" or which == 'a':
    listpass = []
    not_satisfied = True

    while not_satisfied:
        for i in range(12):
            listpass.append(chr(random.randint(33,122)))
        listpass = "".join(listpass)
        print("The password generated is",listpass)
        satisifaction = input("Generate Another Password?(y/n):")

        if satisfaction == 'y':
            pass
        elif satisfaction == 'n':
            not_satisfied = False
        else:
            print("Enter a Valid Letter!")
