from creatingdb import check_active, insert_password, show_passwds
from Password_Generator import pass_generator
from tkinter import *
from tabulate import tabulate

# conn = sqlcon.connect(host = 'localhost', user = 'root', passwd = 'erasapity98', database = 'HP_tourism')
# c = conn.cursor()
# c.execute('select Site_name, Visit_from, Visit_to, District, Category from HP_Toursite HP, Site_Type ST where HP.Type_id = ST.Type_id')


root = Tk()
root.geometry('800x600')
root.title(f'PasswordManager\\User\\{check_active()}')
root.configure(bg = 'black')



def genrate():
    password.delete(1, END)
    password.insert(END, pass_generator())

slpass = None
def selectt(event):
    global var1
    global slpass
    user = mylist.get(mylist.curselection()).split(' ')
    user = [i for i in user if i != '']
    if len(user) == 1:
        return
    slpass = user[-4]
    var1.set(f'Current selection :  {slpass}')

def find(event):
    if username.get() == '':
        mylist.selection_clear(0, END)
        return
    mylist.selection_clear(0, END)
    # print(mylist.size())
    for i in range(mylist.size()):
        user = mylist.get(i).split(' ')[0]
        if user.startswith(username.get()):
            print('sdfs')
            mylist.selection_set(i, i+1)
            mylist.see(i)

def insertrecord():
    insert_password(password.get(), email.get(), website.get(), username.get(), url.get())
    mylist.see(END)
    reload()


def reload():
    global heading
    mylist.delete(0, END)
    loop = tabulate(show_passwds(), headers = ['Username', 'Password', 'Website', 'Email', 'URL',])
    loop = loop.split('\n')
    print(loop)
    heading.set(loop[0])
    for row in loop[2:]:
        mylist.insert(END, row)
        mylist.insert(END, '_______________________________________________________________________')
    mylist.see(END)




heading = StringVar()

labelframe = LabelFrame(root, text = 'Add-Password', font = ('helevetica', 10), bg = 'black', fg = 'light green')
labelframe.pack(side = LEFT, fill = BOTH, expand = YES)

columns = Label(root, textvariable = heading, font = ('Courier New', 10), anchor = W, bg = '#1ed760', fg = 'white')
columns.pack(fill = BOTH)

scrollbar1 = Scrollbar(root, orient='horizontal', bg = 'black')
scrollbar1.pack(fill = BOTH, side = BOTTOM)

scrollbar = Scrollbar(root, bg = 'black')
scrollbar.pack(side = RIGHT, fill = Y)

mylist = Listbox(root, yscrollcommand = scrollbar.set, xscrollcommand = scrollbar1.set, font = ('Courier New', 10), bg = 'white', fg ='black', selectbackground = 'red')
reload()
mylist.pack(side = RIGHT, fill = BOTH, ipadx = 200)
mylist.bind("<<ListboxSelect>>", selectt)

scrollbar.config(command = mylist.yview)
scrollbar1.config(command = mylist.xview)





var1 = StringVar()
var1.set('Current selection :  ')

emaillabel = Label(labelframe, text = 'Registered email', width = 32, anchor = W, bg = 'black', fg = 'white')
emaillabel.grid(row = 0, column = 0, columnspan =2)

email = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
email.grid(row = 1, column = 0, ipady = 2, columnspan = 3)

weblabel = Label(labelframe, text = 'Website', width = 32, anchor = W, bg = 'black', fg = 'white')
weblabel.grid(row = 2, column = 0, columnspan =2)

website = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
website.grid(row = 3, column = 0, ipady = 2, columnspan = 3)

userlabel1 = Label(labelframe, text = 'Username', width = 32, anchor = W, bg = 'black', fg = 'white')
userlabel1.grid(row = 4, column = 0, columnspan = 2)

username = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36)
username.grid(row = 5, column = 0, ipady = 2, columnspan = 3)

urllabel = Label(labelframe, text = 'URL', width = 32, anchor = W, bg = 'black', fg = 'white')
urllabel.grid(row = 6, column = 0, columnspan = 2)

url = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
url.grid( row = 7, column = 0, ipady = 2, columnspan = 3)

passlabel = Label(labelframe, text = 'Password', width = 32, anchor = W, bg = 'black', fg = 'white')
passlabel.grid(row = 8, column = 0, columnspan = 2)

password = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
password.grid( row = 9, column = 0, ipady = 2, columnspan = 3)

clear = Button(labelframe, text = 'Generate', bg ='#1ed760', fg = 'white', command = genrate)
clear.grid( row = 10, column = 0, ipady = 3, pady = (5,0), ipadx = 25, sticky = E)
# clear.grid( row = 10, column = 0, ipady = 5, pady = (5,0), ipadx = 37)

bnext = Button(labelframe, text = 'Confirm', command = insertrecord, bg ='#1ed760', fg = 'white')
bnext.grid(row = 10, column = 1, ipady = 3,pady = (5,0), ipadx = 30, sticky = W+E)
# bnext.grid(row = 10, column = 1, ipady = 5,pady = (5,0), ipadx = 30)

removlabel = Label(labelframe, text = '-Remove-Record-----------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = 'black', fg = 'light green')
removlabel.grid(row = 11, column = 0, columnspan = 3, pady = (5,2)) 

instruct = Label(labelframe, text = 'Highlight Record to be Removed', width = 32, anchor = W, bg = 'black', fg = 'white')
instruct.grid(row = 12, column = 0, columnspan =2)

instruct = Label(labelframe, textvariable = var1, width = 32, anchor = W, bg = 'black', fg = 'white')
instruct.grid(row = 13, column = 0, columnspan =2)

confirmdel = Button(labelframe, text = 'Confirm', width = 32, bg ='#1ed760', fg = 'white')
confirmdel.grid(row = 14, column = 0, columnspan = 3, ipady = 3)




removlabel = Label(labelframe, text = '-Search-Record------------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = 'black', fg = 'light green')
removlabel.grid(row = 15, column = 0, columnspan = 3, pady = (5,2)) 

instruct = Label(labelframe, text = 'Username', width = 32, anchor = W, bg = 'black', fg = 'white')
instruct.grid(row = 16, column = 0, columnspan =2)

username1 = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36, name = 'username1')
username1.bindtags(('.!labelframe.username1', 'Entry', '.', 'all'))
username1.grid(row = 17, column = 0, ipady = 2, columnspan = 3)
username1.bind("<KeyRelease>", find)









removlabel = Label(labelframe, text = '-More-Options--------------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = 'black', fg = 'light green')
removlabel.grid(row = 18, column = 0, columnspan = 3, pady = (5,2)) 

confirmdel = Button(labelframe, text = 'Reload Records', width = 32, bg ='#1ed760', fg = 'white', command = reload)
confirmdel.grid(row = 19, column = 0, columnspan = 3, ipady = 3)

confirmdel = Button(labelframe, text = 'Change Color Theme', width = 32, bg ='#1ed760', fg = 'white')
confirmdel.grid(row = 20, column = 0, columnspan = 3, ipady = 3)

confirmdel = Button(labelframe, text = 'Change Font', width = 32, bg ='#1ed760', fg = 'white')
confirmdel.grid(row = 21, column = 0, columnspan = 3, ipady = 3)


root.mainloop()
