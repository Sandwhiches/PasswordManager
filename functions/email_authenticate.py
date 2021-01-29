import smtplib
import random
import webbrowser
from validate_email import validate_email #make sure to have the python modules: py3ds and validate_email

#needs to be kept in a seperate file (maybe binary file) and we must import it 
gmail_bot = 'JamesTheBot101@gmail.com'
gmail_password = 'weirdo101'

#generation of the login code using random module
def passcode_generation():
    passcode = ''
    for i in range(6):
        passcode += str(random.randint(0,9)) 
    return passcode  

def email_authenticate(logincode,usermail):
    subject = 'Login Code'

    body = '''Hey There! 
Your login code for Password Manager(PM) is {0}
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

def open_URL(url : str):
    webbrowser.open(url)


