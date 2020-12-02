import sqlite3
from sqlite3 import Error
from Encryption_Functions import *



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
        c.execute(f"insert into Email_Password values('{hash(encrpyt(Passwd))}', '{encrypt(User_acc_name)}', '{encrpyt(Email)}')")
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
        c.execute('select User_acc_name from Email_Password')
        result = c.fetchall()
        result = [(decrypt(i),) for i in result]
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
        c.execute(f"insert into Active_user values('{hash(encrypt(user))}')")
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
        c.execute(f'''create table if not exists {check_active()}(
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
        query = f"insert into {check_active()} values('{encrypt(Registered_email)}', '{encrypt(Site_app)}', '{encrypt(User_name)}', '{encrypt(URL)}', '{encrypt(Passwd)}')"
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
        result = [(decrpyt(i[0]), decrypt(i[1]), decrypt(i[2]), decrypt(i[3]), decrypt(i[4])) for i in result]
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


