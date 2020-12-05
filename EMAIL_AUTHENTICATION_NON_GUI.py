import smtplib
import random
from validate_email import validate_email #make sure to have the python modules: py3ds and validate_email

#needs to be kept in a seperate file (maybe binary file) and we must import it 
gmail_bot = 'JamesTheBot101@gmail.com'
gmail_password = 'weirdo101'

#generation of the login code using random module
def passcode_generation():
    passcode = ''
    for i in range(10):
        passcode += str(random.randint(0,9)) 
    return passcode  

def email_exists(usermail):
    is_valid = validate_email(usermail,verify=True)
    return is_valid                                 #returns none if email doesnt exits and returns True if email exists

def email_authenticate(logincode,usermail):
    if email_exists(usermail):

        global gmail_bot
        global gmail_password
        
        subject = 'Login Code'

        body = '''Hey There! Your login code for Password Manager(PM) is {0}
        If this isn't you make sure that someone else isn't using your account!

        Regards,
        JamesTheBot
        (The PM BOT)'''.format(logincode)


        email_text = """\
        From: {0}
        To: {1}
        Subject: {2}

        {3}
        """.format(gmail_bot, ", ".join(usermail), subject, body)
        
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.ehlo()
        server.login(gmail_bot, gmail_password)
        server.sendmail(gmail_bot, usermail, email_text)
        server.close()

        print('Email sent!')
        code = int(input("Enter the code as shown in the email:"))
        if code == logincode:
            return True

        else:
            return False
    
<<<<<<< HEAD
    subject = 'Login Code'

    body = '''Hey There! Your login code for Password Manager(PM) is {0}
    If this isn't you make sure that someone else isn't using your account!

    Regards,
    JamesTheBot
    (The PM BOT)'''.format(logincode)


    email_text = """\
    From: {0}
    To: {1}
    Subject: {2}

    {3}
    """.format(gmail_bot, ", ".join(usermail), subject, body)
    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.ehlo()
        server.login(gmail_bot, gmail_password)
        server.sendmail(gmail_bot, usermail, email_text)
        server.close()

    except:
        return False
    return True


=======
    else:
        return -1
>>>>>>> d701190af3b6850b69963689c2501d15407dc64b

