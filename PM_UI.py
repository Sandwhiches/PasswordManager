from tkinter import *
from creatingdb import add_user, activeuser, create_user_pass_table
import subprocess

root = Tk()
root.geometry('800x600')
root.configure(bg = 'black')
root.title('PasswordManager')
#calculate coordination of screen and window form
x_Left = int(root.winfo_screenwidth()/2 - 400)
y_Top = int(root.winfo_screenheight()/2 - 300)
# Write following format for center screen
root.geometry("+{}+{}".format(x_Left, y_Top))
root.lift()
root.attributes("-topmost", True)




frame1 = Frame( root, bg = 'black')
frame1.place( anchor = 'c', relx = .5, rely = .45)



# recursive function to check password 
y = False
def check_pass():
	global y
	if y == 1:
		pass

	elif (entry1.get()).isalnum() == False and (entry2.get()).isalnum() == False:
		var1.set('Password')
		label1.config( fg = 'white')
		y = False
		root.after( 2000, lambda : check_pass())

	elif (entry1.get()).isalnum() == False or (entry2.get()).isalnum() == False:
		var1.set('Type password on both entries')
		label1.config( fg = 'white')
		y = False
		root.after( 2000, lambda : check_pass())

	elif entry1.get() == entry2.get():
		var1.set('Passwords match!')
		label1.config( fg = 'light green')
		y = True
		root.after( 2000, lambda : check_pass())

	else:
		var1.set('Passwords do not match')
		label1.config( fg = 'red')
		y = False
		root.after( 2000, lambda : check_pass())

# confirm for create menu
def confirm_pass():
	global y
	if y == True:
		# add password and gmail to db here
		add_user(entry1.get(), username2.get(), email.get())
		activeuser(username2.get())
		create_user_pass_table()
		cmds = ['python', 'PM_PASSCHECK.py']
		p = subprocess.Popen(cmds, start_new_session = True)
		exit()

	else:
		pass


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



# menu
var1 = StringVar()

recur_email_label = Label(frame1, text = 'Email',width = 32, anchor = W, bg = 'black', fg = 'white')
recur_email_label.grid( row = 0, column = 0, columnspan = 2, pady = (5, 0))

email = Entry(frame1, highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
email.grid( row = 1, column = 0, columnspan = 3, ipady = 3)

userlabel1 = Label(frame1, text = 'Username', pady = 2, width = 32, anchor = 'w', bg = 'black', fg = 'white')
userlabel1.grid( row = 2, column = 0, columnspan = 2, pady = (5, 0))

username2 = Entry(frame1, highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
username2.grid( row = 3, column = 0, columnspan = 3, ipady = 3, pady = (0, 10))

label1 = Label( frame1, textvariable = var1, width = 32, anchor = W, bg = 'black', fg = 'white')
label1.grid(row = 4, column = 0, columnspan =2)

entry1 = Entry(frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
entry1.grid(row = 5, column = 0, ipady = 3, columnspan = 3)

hidepass = Checkbutton(frame1, command = show_pass, bg = 'black', fg = 'black', activebackground = 'black', activeforeground = 'light green')
hidepass.grid(row = 5, column = 4)

entry2 = Entry( frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
entry2.grid( row = 7, column = 0, ipady = 3, columnspan = 3,  pady = (0, 10))

button3 = Button(frame1, text = '← Go back', relief = FLAT, anchor = 'w', bg = 'black', fg = '#1ed760', command = change_frame)
button3.grid( row = 8, column = 0, ipady = 8, ipadx = 25)

button1 = Button(frame1, text = 'Next', bg = '#1ed760', fg = 'black', command = confirm_pass)
button1.grid( row = 8, column = 1, ipady = 8, ipadx = 25)

check_pass()





root.mainloop()




