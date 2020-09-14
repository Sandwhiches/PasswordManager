from tkinter import *

root = Tk()
root.geometry('600x600')
root.after( 2000, lambda : check_pass())

edit = Tk()
edit.geometry('100x100')

frame1 = Frame( root)
frame1.place( anchor = 'c', relx = .5, rely = .45)

def check_pass():
	print((entry1.get()).isalnum(),(entry2.get()).isalnum())
	if (entry1.get()).isalnum() == False and (entry2.get()).isalnum() == False:
		print('hi')
		label1.config( bg = '#f0f0f0')
		root.after( 2000, lambda : check_pass())

	elif (entry1.get()).isalnum() == False or (entry2.get()).isalnum() == False:
		var1.set('Please type passwords on both entry boxes')
		label1.config( bg = '#f0f0f0')
		root.after( 2000, lambda : check_pass())

	elif entry1.get() == entry2.get():
		var1.set('Passwords match!')
		label1.config( bg = 'light green')
		root.after( 2000, lambda : check_pass())
		return True

	else:
		var1.set('Passwords do not match')
		label1.config( bg = 'pink')
		root.after( 2000, lambda : check_pass())


def confirm_pass():

	if check_pass() == True:
		pass


	else:
		pass


x=0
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

def place():
	eval((name.get())).grid( row = tuple(eval(row.get()))[0], column = tuple(eval(row.get()))[1])
	print(str(name.get()), tuple(eval(row.get())))

var1 = StringVar()
var1.set('Please enter password below')
var2 = StringVar()
var2.set('Confirm Password:')
var3 = StringVar()
var3.set('Show password:')

label1 = Label( frame1, textvariable = var1, pady = 2, width = 32, height = 1)
label1.grid( row = 0, column = 0, columnspan =2)

email_label = Label( frame1, text = 'Email ID:')
email_label.grid( row = 3, column =0, sticky = W+E)

password_label = Label( frame1, text = 'Password:') 
password_label.grid( row = 1 , column = 0, sticky = W+E, rowspan = 2)




entry1 = Entry( frame1 ,show = '*')
entry1.grid( row = 1, column = 1)

entry2 = Entry( frame1 ,show = '*')
entry2.grid( row = 2, column = 1)

email = Entry( frame1)
email.grid( row = 3, column = 1)

button1 = Button( frame1, textvariable = var2, activebackground = 'yellow', command = lambda : check_pass(), width =30)
button1.grid( row = 4, column = 0, columnspan = 2)

button2 = Button( frame1, textvariable = var3, activebackground = 'yellow', command = lambda : show_pass(), width = 30)
button2.grid( row =  5, column = 0, columnspan = 2)

button3 = Button( frame1, text = 'Close Program', command = lambda : exit())
button3.grid( row =  6, column = 0)

name = Entry( edit)
name.grid( row = 0, column = 0)

row = Entry( edit)
row.grid( row = 1, column = 0)

widgetplacer = Button( edit, text = 'Confirm placement', command = lambda : place())
widgetplacer.grid( row = 2, column = 0)

root.mainloop()
edit.mainloop()