import sqlite3
from sqlite3 import Error
from Encryption_Functions import encrypted, hasher, decrypted, createkey, check_hash







def createdb():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # Table which stores user info
        c.execute('''create table if not exists Email_Password(
                Passwd text unique,  
                User_acc_name text unique,
                Email text unique
                )''')
        conn.commit()
        
    except Error as e:
        print('Error:', e)

    conn.close()

def add_user(Passwd, User_acc_name, Email):
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # Adding another user to PasswordManager
        c.execute(f"insert into Email_Password values('{hasher(hasher(Passwd))}', '{User_acc_name}', '{Email}')")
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
        result = [i[0] for i in result]
        conn.close()
        return result

    except Error as e:
        print('Error:', e)

    conn.close()

def check_users(user):
    if user in show_users():
        return False
    return True

def delete_user():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # deleting active user
        c.execute(f"delete from Email_Password where User_acc_name = '{check_active()}'")
        conn.commit()
        c.execute(f"drop table {check_active()}")
        conn.commit()
        conn.close()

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
        if check_hash(hasher(passwd), result):
            return True
        return False 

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
        c.execute(f"insert into Active_user values('{user}')")
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()


def check_active():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching the user
        c.execute('select * from Active_user')
        result = c.fetchall()[0][0]
        return result

    except Error as e:
        print('Error:', e)

    conn.close()

def get_email():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching the active email
        c.execute(f"select Email from Email_Password where User_acc_name = '{check_active()}'")
        result = c.fetchall()[0][0]
        return result

    except Error as e:
        print('Error:', e)

    conn.close()


def create_user_pass_table():
    try:
        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # Table which stores all the passwords (separate table for each user)
        c.execute(f'''create table if not exists {check_active()}(
            User_name text,
            Passwd text unique,
            Site_app text,
            Registered_email text,
            URL text
            )''')
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()


def insert_password(Passwd, Registered_email, Site_app, User_name, URL):
    try:
        # changing data:
        if Registered_email == '':
            Registered_email = '...'
        if Site_app == '':
            Site_app = '...'
        if User_name == '':
            User_name = '...'
        if URL == '':
            URL = '...'

        key = createkey(check_active()[-1::-1] + 'N')
        Passwd = encrypted(key, Passwd)
        Registered_email = encrypted(key, Registered_email)
        Site_app = encrypted(key, Site_app)
        User_name = encrypted(key, User_name)
        URL = encrypted(key, URL)

        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # inserting passwords into table
        query = f"insert into {check_active()} values('{User_name}', '{Passwd}', '{Registered_email}', '{Site_app}', '{URL}')"
        c.execute(query)
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()

def remove_password(Passwd):
    try:
        key = createkey(check_active()[-1::-1] + 'N')

        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # delete passwords
        query = f"delete from {check_active()} where Passwd = '{enrypted(key, Passwd)}'"
        c.execute(query)
        conn.commit()

    except Error as e:
        print('Error:', e)

    conn.close()


def show_passwds():
    try:
        key = createkey(check_active()[-1::-1] + 'N')

        # connecting to our database
        conn = sqlite3.connect('mainpwds.db')
        c = conn.cursor()
        # fetching passwords
        c.execute(f'select User_name, Passwd, Site_app, Registered_email, URL from {check_active()}')
        result = c.fetchall()
        result = [decrypted(key, i) for i in result]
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


