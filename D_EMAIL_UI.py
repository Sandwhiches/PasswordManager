from tkinter import *
from creatingdb import checkpass, check_active, get_email, delete_user
import subprocess
from EMAIL_AUTHENTICATION_NON_GUI import passcode_generation, email_authenticate

login = Tk()
login.title(f'PasswordManager\\User\\{check_active()}')
login.geometry('800x600')
login.configure( bg = '#161616')
#calculate coordination of screen and window form
x_Left = int(login.winfo_screenwidth()/2 - 400)
y_Top = int(login.winfo_screenheight()/2 - 300)
# Write following format for center screen
login.geometry("+{}+{}".format(x_Left, y_Top))
login.attributes("-topmost", True)

code = passcode_generation()
email_authenticate(code, get_email())

def goback():
    cmds = ['python', 'PM_PASSCHECK.py']
    subprocess.Popen(cmds, start_new_session=True)
    exit()

def confirm():
    global code
    # fetch pass from db, check pass
    # and check if pass equal to code
    if password.get() == code:
        delete_user()
        cmds = ['python', 'LOGIN_UI.py']
        P = subprocess.Popen(cmds, start_new_session=True)
        exit()
    else:
        var1.set('Wrong password, try again')
x = 0
def show_pass():
    global x
    if x:
        password.configure(show = '*')
        x = 0
    else:
        password.configure(show = '')
        x = 1

def cut_email(email):
	if len(email) >= 15:
		return email[:15:]+'...'
	return email

var1 = StringVar()
var1.set('Passcode')

# login menu
frame1 = Frame(login, bg = '#161616')
frame1.place(anchor = 'c', relx = .5, rely = .45)

goback = Button(login, command = goback, text = '← Go back', bg = '#161616', fg = 'red', relief = FLAT)
goback.place(anchor = SW, relx = .03, rely = .97)

pass_label = Label(frame1, text = f'A passcode has been sent to: {cut_email(get_email())}', anchor = W, width =37, bg = '#161616', fg = 'white')
pass_label.grid(row = 0, column = 0, columnspan = 2)

pass_label = Label(frame1, text = 'Check your emails spam for the code', anchor = W, width =37, bg = '#161616', fg = 'white')
pass_label.grid(row = 1, column = 0, columnspan = 2, pady = (0, 10))

pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = '#161616', fg = 'white')
pass_label.grid(row = 2, column = 0, columnspan = 2)



password = Entry(frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = 'red')
password.grid(row = 3, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
hidepass.grid(row = 3, column = 4)

bnext = Button(frame1, text = 'Delete', bg = 'red', fg = '#161616', command = lambda : confirm(), width = 34)
bnext.grid( row = 4, column = 0,columnspan = 3, ipady = 3)





login.mainloop()
