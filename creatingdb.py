import sqlite3
from sqlite3 import Error
# from cryptography.fernet import Fernet  # please make sure you have the module -'cryptography' installed
# import bcrypt

#make sure the strings entered in the two functions(hash and check_hash) are binary strings ie, strings which start with b'..' for example b'Hello'

# def hashes(text):                         #hashing the given text
#     # salt = bcrypt.gensalt()
#     # hashed = bcrypt.hashpw(text,salt)
#     # return hashed
#     return text

# def check_hash(NormalText,HashedText):  #checking whether the user inputed text matches the hashed value in the database
#     if NormalText == HashedText:
#         return True
#     return False
#     # if bcrypt.checkpw(NormalText , HashedText):
#     #     return True
#     # return False


# key = Fernet.generate_key()
# f = Fernet(key)


# def encrypt(plaintext):
#     return plaintext
#     # return f.encrypt(plaintext)


# def decrypt(encryptedtext):
#     return f.decrypt(encryptedtext)











def createdb():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # Table which stores user info
        c.execute('''create table if not exists Email_Password(
                Passwd text,  
                User_acc_name text unique,
                Email text unique
                )''')
        conn.commit()
        
    except Error as e:
        print('Error:', e)

    conn.close()


def add_user(Passwd, User_acc_name, Email):
    Passwd = hashes(encrypt(Passwd))
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # Adding another user to PasswordManager
        c.execute(f"insert into Email_Password values('{Passwd}', '{User_acc_name}', '{Email}')")
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()


def delete_user(User_acc_name):
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # deleting the user
        c.execute(f"delete from Email_Password where User_acc_name = '{User_acc_name}'")
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()

def show_users():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching all the users
        c.execute('select * from Email_Password')
        result = c.fetchall()
        conn.close()
        return result

    except Error as e:
        print('Error:', e)

    conn.close()




# check if the given password in correct
def checkpass(passwd):
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching all the users
        print(check_active(), show_users())
        c.execute(f"select Passwd from Email_Password where User_acc_name = '{check_active()}'")
        result = c.fetchall()[0][0]
        conn.close()
        return check_hash(encrypt(passwd), result)

    except Error as e:
        print('Error:', e)

    conn.close()


def activeuser(user):
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching all the users
        c.execute('drop table if exists Active_user')
        conn.commit()
        c.execute('''create table Active_user(
                User_name text
                )''')
        conn.commit()
        c.execute(f"insert into Active_user values('{hashes(encrypt(user))}')")
        conn.commit()

    except Error as e:
        print('Error1:', e)

    conn.close()


def check_active():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching all the users
        c.execute('select * from Active_user')
        result = c.fetchall()[0][0]
        return result

    except Error as e:
        print('Error:', e)

    conn.close()




def create_user_pass_table(User_acc_name):
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # Table which stores all the passwords (separate table for each user)
        c.execute(f'''create table if not exists {hashes(encrpyt(User_acc_name))}(
            Registered_email text,
            Site_app text,
            User_name text,
            URL text,
            Passwd text unique
            )''')
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()


def insert_password(Passwd, User_acc_name, Registered_email = None, Site_app = None, User_name = None, URL = None):
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # inserting passwords into table
        query = f"insert into {haches(encrypt(User_acc_name))} values('{encrypt(Registered_email)}', '{encrypt(Site_app)}', '{encrypt(User_name)}', '{encrypt(URL)}', '{encrypt(Passwd)}')"
        c.execute(query)
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()


def show_passwds():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching passwords
        c.execute(f'select User_name, Passwd, Site_app, Registered_email, URL from {check_active()}')
        result = c.fetchall()
        conn.close()
        return result

    except Error as e:
        print('Error:', e)

    conn.close()


def show_tables():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching tables
        c.execute("SELECT name FROM sqlite_master WHERE type='table'")
        result = c.fetchall()
        conn.close()
        return result

    except Error as e:
        print('Error:', e)
    
    conn.close()


