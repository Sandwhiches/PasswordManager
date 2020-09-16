from tkinter import *
root = Tk()
root.title('PasswordManager')
root.geometry('400x400')
root.configure( bg = 'black')

frame1 = Frame( root, bg = 'black')
frame1.place( anchor = 'c', relx = .5, rely = .45)

pass_label = Label( frame1, text = 'Enter your password', anchor = 'w', width =30, bg = 'black', fg = 'white')
pass_label.grid( row = 0, column = 0, columnspan =2)

password = Entry( frame1, width = 30, show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
password.grid( row = 1, column = 0, columnspan = 2,pady = 5, ipady = 3, sticky = W+E+N+S)

bforget = Button( frame1, text = 'Forgot password?', relief = FLAT, anchor = 'w', bg = 'black', fg = '#1ed760')
bforget.grid( row = 4, column = 0,rowspan = 4, ipady = 6, sticky = W+E+N+S)

bnext = Button( frame1, text = 'Next', bg = '#1ed760', fg = 'black')
bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+E+N+S)

root.mainloop()