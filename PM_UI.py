from tkinter import *
from creatingdb import add_user, activeuser, create_user_pass_table, check_users, check_emails
from validate import passcheck, emailcheck
from Encryption_Functions import createkey
import subprocess

root = Tk()
root.geometry('800x600')
root.configure(bg = '#161616')
root.title('PasswordManager')
#calculate coordination of screen and window form
x_Left = int(root.winfo_screenwidth()/2 - 400)
y_Top = int(root.winfo_screenheight()/2 - 300)
# Write following format for center screen
root.geometry("+{}+{}".format(x_Left, y_Top))
root.lift()
root.attributes("-topmost", True)
root.configure(bg = '#161616')

frame1 = Frame(root, bg = '#161616')
frame1.place( anchor = 'c', relx = .5, rely = .45)


def quaility_assurance():
	global y
	if y == True:
		# checks user input
		if emailcheck(email.get(), var2) and username2.get() != '' and check_users(username2.get()) and check_emails(email.get()):
			# adding user data to database
			add_user(entry1.get(), username2.get(), email.get())
			activeuser(username2.get())
			create_user_pass_table()
			# next window
			cmds = ['python', 'PM_PASSCHECK.py']
			p = subprocess.Popen(cmds, start_new_session = True)
			exit()

		if not emailcheck(email.get(), var2):
			email_label.configure(fg = 'red')

		elif not check_emails(email.get()):
			email_label.configure(fg = 'red')
			var2.set('Email already registered')

		else:
			email_label.configure(fg = 'white')
			var2.set('Email')
			
		if username2.get() == '':
			userlabel1.configure(fg = 'red')
			var3.set('Enter a Username')

		elif not check_users(username2.get()):
			userlabel1.configure(fg = 'red') 
			var3.set('User already exists')
		
		else:
			userlabel1.configure(fg = 'white')
			var3.set('Username')

# recursive function to check password 
y = False
def check_pass():
	global y
	passwd = entry1.get()
	other_passwd = entry2.get()

	if passwd == '' and other_passwd == '':
		var1.set('Password')
		label1.config( fg = 'white')
		y = False
		root.after(2000, check_pass)

	# checking password strength
	elif passwd != '' and not passcheck(passwd, var1):
		label1.config(fg = 'white')
		y = False
		root.after(2000, check_pass)

	elif passwd == '' or other_passwd == '':
		var1.set('Type password on both entries')
		label1.config( fg = 'white')
		y = False
		root.after(2000, check_pass)

	elif passwd == other_passwd:
		var1.set('Passwords match!')
		label1.config( fg = 'light green')
		y = True
		root.after(2000, check_pass)

	else:
		var1.set('Passwords do not match')
		label1.config( fg = 'red')
		y = False
		root.after(2000, check_pass)



def change_frame():
	cmds = ['python', 'LOGIN_UI.py']
	subprocess.Popen(cmds, start_new_session = True)
	exit()

# hide and show pass
x = 0
def show_pass(): 
	global x
	if x == 0:
		entry1.config(show = '')
		x = 1
	else:
		entry1.config(show = '*')
		x = 0



# user registry

var2 = StringVar()
var2.set('Email')
email_label = Label(frame1, textvariable = var2, width = 32, anchor = W, bg = '#161616', fg = 'white')
email_label.grid( row = 0, column = 0, columnspan = 2, pady = (5, 0))

email = Entry(frame1, highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
email.grid( row = 1, column = 0, columnspan = 3, ipady = 3)

var3 = StringVar()
var3.set('Username')
userlabel1 = Label(frame1, textvariable = var3, pady = 2, width = 32, anchor = 'w', bg = '#161616', fg = 'white')
userlabel1.grid( row = 2, column = 0, columnspan = 2, pady = (5, 0))

username2 = Entry(frame1, highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
username2.grid( row = 3, column = 0, columnspan = 3, ipady = 3, pady = (0, 10))

var1 = StringVar()
label1 = Label( frame1, textvariable = var1, width = 32, anchor = W, bg = '#161616', fg = 'white')
label1.grid(row = 4, column = 0, columnspan =2)

entry1 = Entry(frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
entry1.grid(row = 5, column = 0, ipady = 3, columnspan = 3)

hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
hidepass.grid(row = 5, column = 4)

entry2 = Entry( frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
entry2.grid( row = 7, column = 0, ipady = 3, columnspan = 3,  pady = (0, 10))

button3 = Button(frame1, text = '← Go back', relief = FLAT, anchor = 'w', bg = '#161616', fg = '#1ed760', command = change_frame)
button3.grid( row = 8, column = 0, ipady = 8, ipadx = 25)

button1 = Button(frame1, text = 'Next', bg = '#1ed760', fg = '#161616', command = quaility_assurance)
button1.grid( row = 8, column = 1, ipady = 8, ipadx = 25)

check_pass()





root.mainloop()




