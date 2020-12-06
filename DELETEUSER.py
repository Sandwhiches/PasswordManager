from tkinter import *
from creatingdb import checkpass, check_active, delete_user, get_email
import subprocess

login = Tk()
login.title(f'PasswordManager\\DeleteUser\\{check_active()}')
login.geometry('800x600')
login.configure( bg = '#161616')
#calculate coordination of screen and window form
x_Left = int(login.winfo_screenwidth()/2 - 400)
y_Top = int(login.winfo_screenheight()/2 - 300)
# Write following format for center screen
login.geometry("+{}+{}".format(x_Left, y_Top))
login.lift()
login.attributes("-topmost", True)

def checkemail():
	cmds = ['python', 'D_EMAIL_UI.py']
	subprocess.Popen(cmds, start_new_session=True)
	exit()

def goback():
    cmds = ['python', 'PM_PASSCHECK.py']
    subprocess.Popen(cmds, start_new_session=True)
    exit()

def confirm():
    # fetch pass from db, check pass
    if checkpass(password.get()):
        delete_user()
        cmds = ['python', 'LOGIN_UI.py']
        subprocess.Popen(cmds, start_new_session = True)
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


var1 = StringVar()
var1.set('Password')

# login menu
frame1 = Frame(login, bg = '#161616')
frame1.place(anchor = 'c', relx = .5, rely = .45)

goback = Button(login, command = goback, text = '← Go back', bg = '#161616', fg = 'red', relief = FLAT)
goback.place(anchor = SW, relx = .03, rely = .97)

pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = '#161616', fg = 'white')
pass_label.grid(row = 0, column = 0, columnspan = 2)

password = Entry( frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = 'red')
password.grid(row = 1, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
hidepass.grid(row = 1, column = 4)

bforget = Button(frame1, text = 'Alternative Delete', relief = FLAT, anchor = W, bg = '#161616', fg = 'red', command = checkemail)
bforget.grid(row = 4, column = 0,rowspan = 4, ipady = 6, sticky = E+N+S, ipadx = 30)

bnext = Button(frame1, text = 'Delete', bg = 'red', fg = '#161616', command = confirm)
bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+N+S, ipadx = 20)





login.mainloop()
