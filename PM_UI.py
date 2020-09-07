from tkinter import *
root = Tk()
root.geometry('600x600')
frame1 = Frame(root ,bg = 'black', cursor = 'dot' ,)
frame1.pack(anchor=W, fill=Y, expand=True, side=LEFT)
x=0
def check_pass():
	if entry1.get() == entry2.get() == '':
		label1.config(bg = )
		pass
	elif entry2.get() == '' or  entry1.get() == '':
		var1.set('Please type passwords on both entry boxes')
	elif entry1.get() == entry2.get():
		var1.set('Passwords match!')
		label1.config(bg = 'light green')
		var2.set('Click again to confirm passwords')

	else:
		
		var1.set('Passwords do not match!\nPlease re-enter Passwords!')
		entry1.delete(0,END)
		entry2.delete(0,END)
		label1.config(bg = 'red')
def show_pass():
	global x
	if x == 0:
		entry1.config(show = '')
		var3.set('Click here to hide password')
		x = 1
	else:
		entry1.config(show = '*')
		var3.set('Click here to show password')
		x = 0
var1 = StringVar()
var1.set('Please enter password below')
var2 = StringVar()
var2.set('Click here to check passwords')
var3 = StringVar()
var3.set('Click here to show password')
label1= Label( frame1, textvariable = var1, pady = 5, padx = 5)
label1.pack()
entry1 = Entry( frame1 ,show = '*')
entry1.pack()
entry2 = Entry( frame1 ,show = '*')
entry2.pack()
button1 = Button( frame1, textvariable = var2, command = lambda : check_pass())
button1.pack()
button2 = Button( frame1, textvariable = var3, command = lambda : show_pass() ,width = 21)
button2.pack()
button3 = Button( frame1, text = 'Close Program', command = lambda : exit())
button3.pack()








root.mainloop()