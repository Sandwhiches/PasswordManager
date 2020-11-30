import mysql.connector as sqlcon
from tkinter import *
from tabulate import tabulate

conn = sqlcon.connect(host = 'localhost', user = 'root', passwd = 'erasapity98', database = 'HP_tourism')
c = conn.cursor()
c.execute('select Site_name, Visit_from, Visit_to, District, Category from HP_Toursite HP, Site_Type ST where HP.Type_id = ST.Type_id')
loop = tabulate(c.fetchall(), headers = ['Username', 'Password', 'Website', 'Email', 'URL',])
loop = loop.split('\n')


root = Tk()
root.geometry('800x600')
root.title('PasswordManager')

labelframe = LabelFrame(root, text = 'Add-Password', font = ('helevetica', 10))
labelframe.pack(side = LEFT, fill = BOTH, expand = YES)


welcome = Label(root, text = loop[0], font = ('Courier New', 10), anchor = 'w')
welcome.pack(fill = BOTH)

scrollbar1 = Scrollbar(root, orient='horizontal')
scrollbar1.pack(fill = BOTH, side = BOTTOM)

scrollbar = Scrollbar(root)
scrollbar.pack(side = RIGHT, fill = Y)
mylist = Listbox(root, yscrollcommand = scrollbar.set, xscrollcommand = scrollbar1.set, font = ('Courier New', 10))



for i in loop[2:-1]:
    mylist.insert(END, i)
    # mylist.insert(END, '...............................................................................................')
    mylist.insert(END, '--------------------------------------------------------------------------------------------')
    # mylist.insert(END, '_____________________________________________________________________________________________')

mylist.pack(side = RIGHT, fill = BOTH, ipadx = 200)
scrollbar.config(command = mylist.yview)
scrollbar1.config(command = mylist.xview)


























emaillabel = Label(labelframe, text = 'Registered email', width = 32, anchor = 'w')
emaillabel.grid(row = 0, column = 0, columnspan =2)

email = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
email.grid(row = 1, column = 0, ipady = 2, columnspan = 3)

weblabel = Label(labelframe, text = 'Website', width = 32, anchor = 'w')
weblabel.grid(row = 2, column = 0, columnspan =2)

website = Entry(labelframe , show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
website.grid(row = 3, column = 0, ipady = 2, columnspan = 3)

userlabel1 = Label(labelframe, text = 'Username', width = 32, anchor = 'w')
userlabel1.grid(row = 4, column = 0, columnspan = 3)

username = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36)
username.grid(row = 5, column = 0, ipady = 2, columnspan = 3)

urllabel = Label(labelframe, text = 'URL', width = 32, anchor = 'w')
urllabel.grid(row = 6, column = 0, columnspan = 3)

url = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
url.grid( row = 7, column = 0, ipady = 2, columnspan = 3)

passlabel = Label(labelframe, text = 'Password', width = 32, anchor = 'w')
passlabel.grid(row = 8, column = 0, columnspan = 3)

password = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
password.grid( row = 9, column = 0, ipady = 2, columnspan = 3)

clear = Button( labelframe, text = 'Clear')
clear.grid( row = 10, column = 0, ipady = 6, pady = (5,0), ipadx = 40)

bnext = Button( labelframe, text = 'Confirm', command = lambda : confirm())
bnext.grid( row = 10, column = 1, ipady = 6,pady = (5,0), ipadx = 29)





# frame1 = Frame(labelframe, bg = 'black')
# frame1.grid(row = 11, column = 0, columnspan = 3, rowspan = 10, ipady = 100)

# labelframe1 = LabelFrame(frame1, text = 'Remove-Password', font = ('helevetica', 10))
# labelframe1.pack(side = LEFT, fill = BOTH, expand = YES)



conn.close()
root.mainloop()
