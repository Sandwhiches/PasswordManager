from tkinter import *
import sqlite3
from PM_UI import y

print(y)

conn = sqlite3.connect('mainpwds.db')
c = conn.cursor()
c.execute('''SELECT * FROM emapwds''')
pwd = c.fetchall()[0][1]


login = Tk()
login.title('PasswordManager')
login.geometry('400x400')
login.configure( bg = 'black')


def confirm():
	# fetch pass from db, check pass
	global pwd
	if pwd == password.get():
		conn.close()
		login.destroy()
		import PM_APP
	else:
		var1.set('Wrong password, try again')


var1 = StringVar()
var1.set('Enter your password')

# login menu
frame1 = Frame( login, bg = 'black')
frame1.place( anchor = 'c', relx = .5, rely = .45)

pass_label = Label( frame1, textvariable = var1, anchor = 'w', width =30, bg = 'black', fg = 'white')
pass_label.grid( row = 0, column = 0, columnspan =2)

password = Entry( frame1, width = 30, show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
password.grid( row = 1, column = 0, columnspan = 2,pady = 5, ipady = 3, sticky = W+E+N+S)

bforget = Button( frame1, text = 'Forgot password?', relief = FLAT, anchor = 'w', bg = 'black', fg = '#1ed760')
bforget.grid( row = 4, column = 0,rowspan = 4, ipady = 6, sticky = W+E+N+S)

bnext = Button( frame1, text = 'Next', bg = '#1ed760', fg = 'black', command = lambda : confirm())
bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+E+N+S)







login.mainloop()
