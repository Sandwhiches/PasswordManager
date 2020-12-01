import smtplib
import random

def user_exists(user): #requires the support of sqlite --Johan helps
    return True
    

gmail_bot = 'JamesTheBot101@gmail.com'      #needs to be kept in a seperate file (maybe binary file) and we must import it 
gmail_password = 'weirdo101'               
user = input("Enter email id:")

if user_exists:
    print('The Passcode has been sent the email given')

#generation pf the login code using random module
    passcode = ''
    for i in range(6):
        passcode += str(random.randint(0,9))

    subject = 'Login Code'
    body = '''Hey There! Your login code for Password Manager(PM) is {0}
    If this isn't you make sure that someone else isn't using your account

    Regards,
    JamesTheBot
    (The PM BOT)'''.format(passcode)


    email_text = """\
    From: {0}
    To: {1}
    Subject: {2}

    {3}
    """.format(gmail_bot, ", ".join(user), subject, body)
    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.ehlo()
        server.login(gmail_bot, gmail_password)
        server.sendmail(gmail_bot, user, email_text)
        server.close()

        print('Email sent!')
        code = int(input("Enter the code as shown in the email:"))
        if code == passcode:
            pass

        else:
            print("Incorrect Code! Try AGAIN!")
          
    except:
        print('Something went wrong...')
else:
    print("No user found with that email!")
    print("Would you like to: (A) Try again (B)Create an account")
    which = input('Enter:')
    if which == 'A':
        pass
    elif which == 'B':
        pass
    else:
        print('Enter a valid option!')
