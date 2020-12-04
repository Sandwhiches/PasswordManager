from tkinter import *
from creatingdb import checkpass, check_active, get_email
import subprocess
from EMAIL_AUTHENTICATION_NON_GUI import passcode_generation, email_authenticate

login = Tk()
login.title(f'PasswordManager\\User\\{check_active()}')
login.geometry('800x600')
login.configure( bg = 'black')
#calculate coordination of screen and window form
x_Left = int(login.winfo_screenwidth()/2 - 400)
y_Top = int(login.winfo_screenheight()/2 - 300)
# Write following format for center screen
login.geometry("+{}+{}".format(x_Left, y_Top))


def goback():
	cmds = ['python', 'LOGIN_UI.py']
	subprocess.Popen(cmds, start_new_session=True)
	exit()

code = passcode_generation()
def confirm():
	global code
	# fetch pass from db, check pass
	# and check if pass equal to code
	if checkpass(password.get()) or password.get() == code:
		cmds = ['python', 'PM_APP.py']
		subprocess.Popen(cmds, start_new_session=True)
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

def deletescr():
	cmds = ['python', 'DELETEUSER.py']
	p = subprocess.Popen(cmds, start_new_session=True)
	exit()


var1 = StringVar()
var1.set('Password')

# login menu
frame1 = Frame(login, bg = 'black')
frame1.place(anchor = 'c', relx = .5, rely = .45)

goback = Button(login, command = goback, text = '← Go back', bg = 'black', fg = '#1ed760', relief = FLAT)
goback.place(anchor = SW, relx = .03, rely = .97)

deleteu = Button(login, command = deletescr, text = 'Delete User', bg = 'black', fg = 'red', relief = FLAT)
deleteu.place(anchor = SW, relx = .88, rely = .97)

pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = 'black', fg = 'white')
pass_label.grid(row = 0, column = 0, columnspan = 2)

password = Entry( frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
password.grid(row = 1, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

hidepass = Checkbutton(frame1, command = show_pass, bg = 'black', fg = 'black', activebackground = 'black', activeforeground = 'light green')
hidepass.grid(row = 1, column = 4)

bforget = Button(frame1, text = 'Forgot password?', relief = FLAT, anchor = W, bg = 'black', fg = '#1ed760', command = lambda : email_authenticate(code, get_email()))
bforget.grid(row = 4, column = 0,rowspan = 4, ipady = 6, sticky = E+N+S, ipadx = 30)

bnext = Button(frame1, text = 'Next', bg = '#1ed760', fg = 'black', command = lambda : confirm())
bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+N+S, ipadx = 28)





login.mainloop()
