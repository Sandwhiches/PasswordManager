from tkinter import *
import sqlite3

conn = sqlite3.connect('mainpwds.db')
c = conn.cursor()



root = Tk()
root.geometry('800x600')
root.configure(bg = 'black')
root.title('PasswordManager')

frame1 = Frame( root, bg = 'black')
frame1.place( anchor = 'c', relx = .5, rely = .45)



# recursive function to check password 
y = False
def check_pass():
	global y
	print('y')
	if y == 1:
		pass

	elif (entry1.get()).isalnum() == False and (entry2.get()).isalnum() == False:

		var1.set('Please enter password below')
		label1.config( fg = 'white')
		y = False
		root.after( 2000, lambda : check_pass())

	elif (entry1.get()).isalnum() == False or (entry2.get()).isalnum() == False:

		var1.set('Please type passwords on both entry boxes')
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
		c.execute('''INSERT INTO emapwds (
			email,password)  
			VALUES(?,?)''', 
			( email.get(), entry1.get()))

		c.execute('''SELECT * FROM emapwds''')

		print(c.fetchall())
		conn.close()

		root.destroy()
		import PM_PASSCHECK # new window

	else:
		pass


# add separate confirm_pass() for generate menu here





# add function to confirm email here







# hide and show pass
x = 0
def show_pass(): 
	global x
	if x == 0:
		entry1.config(show = '')
		var3.set('Hide password')
		x = 1
	else:
		entry1.config(show = '*')
		var3.set('Show password')
		x = 0

#changing screen
z =  0
def change_frame():
	global z
	global y
	# main menu
	if z == 1:
		y = 1
		label1.grid_remove()
		email_label.grid_remove()
		password_label.grid_remove()
		entry1.grid_remove()
		entry2.grid_remove()
		email.grid_remove()
		button1.grid_remove()
		button2.grid_remove()
		button3.grid_remove()
		comlabel.grid_remove()
		email_label1.grid_remove()
		email1.grid_remove()
		cemail.grid_remove()
		lbutton.grid_remove()
		recur_email_label.grid_remove()
		username1.grid_remove()
		usernamelabel1.grid_remove()
		userlabel.grid_remove()
		username2.grid_remove()
		userlabel1.grid_remove()
		usernamelabel2.grid_remove()

		qlabel.grid()
		listbox1.grid()
		cbutton.grid()
		
		z = 0

	elif listbox1.get(ACTIVE) == 'Create password':
		# screen to create pass and enter email
		qlabel.grid_remove()
		listbox1.grid_remove()
		cbutton.grid_remove()

		label1.grid()
		password_label.grid()
		entry1.grid()
		entry2.grid()
		recur_email_label.grid()
		email_label.grid()
		email.grid()
		button1.grid()
		button2.grid()
		button3.grid()
		usernamelabel2.grid()
		userlabel1.grid()
		username2.grid()
		y = False
		z = 1
		check_pass()

	elif listbox1.get(ACTIVE) == 'Generate password':
		# screen to send auto-generated pass to email, enter email
		qlabel.grid_remove()
		listbox1.grid_remove()
		cbutton.grid_remove()

		comlabel.grid()
		email_label1.grid()
		email1.grid()
		usernamelabel1.grid()
		username1.grid()
		cemail.grid()
		lbutton.grid()
		userlabel.grid()
		y = False
		z = 1

	else:
		pass


# main menu
qlabel = Label( frame1, text = 'Select one option', anchor = 'w', width = 36, bg = 'black', fg = '#1ed760')
qlabel.grid( row = 0, column = 0, columnspan = 2)

listbox1 = Listbox( frame1, selectbackground = 'white',selectforeground = 'black', height = 2, width = 30, bg = 'black', fg = 'white', highlightthickness = 1, highlightbackground = '#1ed760')
listbox1.grid( row = 1, column = 0, pady = (0, 5), sticky = W+E)
listbox1.insert( END, 'Create password')
listbox1.insert( END, 'Generate password')

cbutton = Button( frame1, text = 'Confirm', command = lambda : change_frame(), width = 30, bg = '#1ed760', fg = 'white')
cbutton.grid( row = 2, column = 0, ipady = 3, sticky = W+E)

# create pass menu
var1 = StringVar()
var1.set('Please enter password below')
var3 = StringVar()
var3.set('Show password')

label1 = Label( frame1, textvariable = var1, width = 32, anchor = 'w', bg = 'black', fg = 'white')
label1.grid( row = 0, column = 0, columnspan =2)
label1.grid_remove()

password_label = Label( frame1, text = 'Password:', bg = 'black', fg = 'white')
password_label.grid( row = 1 , column = 0, sticky = W+E, rowspan = 2) 
password_label.grid_remove()

entry1 = Entry( frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
entry1.grid( row = 1, column = 1, sticky = W+E, ipady = 3)
entry1.grid_remove()

entry2 = Entry( frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
entry2.grid( row = 2, column = 1, sticky = W+E, ipady = 3)
entry2.grid_remove()

recur_email_label = Label( frame1, text = 'Please enter email below',width = 32, anchor = 'w', bg = 'black', fg = 'white')
recur_email_label.grid( row = 3, column = 0, columnspan = 2, pady = (5, 0))
recur_email_label.grid_remove()

email_label = Label( frame1, text = 'Email ID:', bg = 'black', fg = 'white')
email_label.grid( row = 4, column =0, sticky = W+E, pady = (0, 8))
email_label.grid_remove()

email = Entry( frame1, highlightthickness = 1, highlightbackground = '#1ed760')
email.grid( row = 4, column = 1, sticky = W+E, ipady = 3, pady = (0, 8))
email.grid_remove()

userlabel1 = Label( frame1, text = 'Enter your Username below', pady = 2, width = 32, anchor = 'w', bg = 'black', fg = 'white')
userlabel1.grid( row = 5, column = 0, columnspan = 2)
userlabel1.grid_remove()

usernamelabel2 = Label( frame1, text = 'Username:', bg = 'black', fg = 'white')
usernamelabel2.grid( row = 6, column = 0, sticky = W+E)
usernamelabel2.grid_remove()

username2 = Entry( frame1, highlightthickness = 1, highlightbackground = '#1ed760')
username2.grid( row = 6, column = 1, sticky = W+E, ipady = 3, pady = (0, 5))
username2.grid_remove()

button2 = Button( frame1, textvariable = var3, activebackground = 'yellow', command = lambda : show_pass(),bg = '#1ed760', fg = 'white', width = 30)
button2.grid( row = 7, column = 0, columnspan = 2, ipady = 3, sticky = W+E)
button2.grid_remove()

button1 = Button( frame1, text = 'Confirm', activebackground = 'yellow', command = lambda : confirm_pass(),bg = '#1ed760', fg = 'white', width =30)
button1.grid( row =  8, column = 0, columnspan = 2, ipady = 3, sticky = W+E)
button1.grid_remove()

button3 = Button( frame1, text = '← Go back', command = lambda : change_frame(),bg = 'black', fg = '#1ed760', width = 30, relief = FLAT)
button3.grid( row = 9, column = 0, columnspan = 2, ipady = 3, sticky = W+E)
button3.grid_remove()

# generate pass menu
comlabel = Label( frame1, text = 'Enter your email below', pady = 2, width = 32, anchor = 'w', bg = 'black', fg = 'white')
comlabel.grid( row = 0, column = 0, columnspan = 2)
comlabel.grid_remove()

email_label1 = Label( frame1, text = 'Email ID:', bg = 'black', fg = 'white')
email_label1.grid( row = 1, column = 0, sticky = W+E)
email_label1.grid_remove()

email1 = Entry( frame1, highlightthickness = 1, highlightbackground = '#1ed760')
email1.grid( row = 1, column = 1, sticky = W+E, ipady = 3, pady = (0, 5))
email1.grid_remove()

userlabel = Label( frame1, text = 'Enter your Username below', pady = 2, width = 32, anchor = 'w', bg = 'black', fg = 'white')
userlabel.grid( row = 2, column = 0, columnspan = 2)
userlabel.grid_remove()

usernamelabel1 = Label( frame1, text = 'Username:', bg = 'black', fg = 'white')
usernamelabel1.grid( row = 3, column = 0, sticky = W+E)
usernamelabel1.grid_remove()

username1 = Entry( frame1, highlightthickness = 1, highlightbackground = '#1ed760')
username1.grid( row = 3, column = 1, sticky = W+E, ipady = 3, pady = (0, 5))
username1.grid_remove()

cemail = Button( frame1, text = 'Confirm', command = lambda : confirm_pass(),bg = '#1ed760', fg = 'white', width = 30)
cemail.grid( row = 4, column = 0, columnspan = 2, ipady = 3, sticky = W+E)
cemail.grid_remove()

lbutton = Button( frame1, text = '← Go back', command = lambda : change_frame(),bg = 'black', fg = '#1ed760', width = 30, relief = FLAT)
lbutton.grid( row = 5, column = 0, columnspan = 2, ipady = 3, sticky = W+E)
lbutton.grid_remove()


root.mainloop()




