from tkinter import *
from creatingdb import checkpass, check_active
import subprocess


login = Tk()
login.title(f'PasswordManager\\User\\{check_active()}')
login.geometry('800x600')
login.configure( bg = 'black')


def goback():
	cmds = ['python', 'LOGIN_UI.py']
	p = subprocess.Popen(cmds, start_new_session=True)
	exit()

def confirm():
	# fetch pass from db, check pass
	if checkpass(password.get()):
		login.destroy()
		import PM_APP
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
frame1 = Frame( login, bg = 'black')
frame1.place( anchor = 'c', relx = .5, rely = .45)

pass_label = Label( frame1, textvariable = var1, anchor = W, width =33, bg = 'black', fg = 'white')
pass_label.grid( row = 0, column = 0, columnspan = 2)

password = Entry( frame1, width = 36, show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
password.grid( row = 1, column = 0, columnspan = 3,pady = 5, ipady = 3)

hidepass = Checkbutton(frame1, command = show_pass, bg = 'black', fg = 'black', activebackground = 'black', activeforeground = 'light green')
hidepass.grid(row = 1, column = 4)

bforget = Button( frame1, text = 'Forgot password?', relief = FLAT, anchor = 'w', bg = 'black', fg = '#1ed760', command = goback)

bforget.grid( row = 4, column = 0,rowspan = 4, ipady = 6, sticky = W+E+N+S)

bnext = Button( frame1, text = 'Next', bg = '#1ed760', fg = 'black', command = lambda : confirm())
bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+E+N+S)





login.mainloop()
