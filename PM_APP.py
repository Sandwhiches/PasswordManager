import mysql.connector as sqlcon
from tkinter import *
from tabulate import tabulate

conn = sqlcon.connect(host = 'localhost', user = 'root', passwd = 'erasapity98', database = 'HP_tourism')
c = conn.cursor()
c.execute('select Site_name, Visit_from, Visit_to, District, Category from HP_Toursite HP, Site_Type ST where HP.Type_id = ST.Type_id')
loop = tabulate(c.fetchall(), headers = ['Email','Website','Username','URL','Password'])
loop = loop.split('\n')
print(loop)


root = Tk()
root.geometry('800x600')

labelframe = LabelFrame(root, text = 'Add-Password', font = ('helevetica', 10))
labelframe.pack(side = LEFT, fill = BOTH, expand = YES)

welcome = Label(root, text = loop[0], font = ('Courier New', 10), anchor = 'w')
welcome.pack(fill = BOTH)

scrollbar = Scrollbar(root)
scrollbar.pack(side = RIGHT, fill = Y)
mylist = Listbox(root, yscrollcommand = scrollbar.set, font = ('Courier New', 10))
# for passwd in show_passwds():
#    mylist.insert(END, f'{passwd[0]}\t{passwd[1]}\t{passwd[2]}\t{passwd[3]}\t{passwd[4]}')
# for i in range(400): mylist.insert(END, i)
for i in loop[2:-1]:
    mylist.insert(END, i)
    # mylist.insert(END, '...............................................................................................')
    mylist.insert(END, '--------------------------------------------------------------------------------------------')
    # mylist.insert(END, '_____________________________________________________________________________________________')

mylist.pack(side = RIGHT, fill = BOTH, ipadx = 200)
scrollbar.config(command = mylist.yview)


























label1 = Label(labelframe, text = 'Enter your Registered email', width = 32, anchor = 'w')
label1.grid(row = 0, column = 0, columnspan =2)

entry1 = Entry(labelframe , show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
entry1.grid(row = 1, column = 0, sticky = W+E, ipady = 3, columnspan = 3)


entry2 = Entry(labelframe , show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
entry2.grid(row = 2, column = 0, sticky = W+E, ipady = 3, columnspan = 3)

recur_email_label = Label(labelframe, text = 'Please enter email below', width = 32, anchor = 'w')
recur_email_label.grid(row = 3, column = 0, columnspan = 3, pady = (5, 0))

email = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760')
email.grid(row = 4, column = 0, sticky = W+E, ipady = 3, pady = (0, 8), columnspan = 3)

userlabel1 = Label(labelframe, text = 'Enter your Username below', pady = 2, width = 32, anchor = 'w')
userlabel1.grid(row = 5, column = 0, columnspan = 3)

username2 = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760')
username2.grid( row = 6, column = 0, sticky = W+E, ipady = 3, pady = (0, 5), columnspan = 3)







conn.close()
root.mainloop()
