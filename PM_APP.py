#importing modules
from creatingdb import check_active, insert_password, remove_password, show_all
from Encryption_Functions import createkey
from Password_Generator import pass_generator
from tkinter import *
from tabulate import tabulate
from itertools import cycle
from validate import passcheck, webcheck
from random import choice
import subprocess

hdtext = 'white'
# btext, bback = 'black', '#1ed760'
btext, bback = 'white', 'black'
lbtext, lbback = 'light green', '#161616'

colors = ['red', '#1ed760','#332d2d' ,'#b266b2' ,'#00375d' ,'#0087db' ,'#20b2aa' ,'#008080' ,'#1fa782' ,'#ffb6b6' ,'#142f3a' ,'#000000' ,'#ffffff' ,'#d7e1a0' ,'#46a8e4' ,'#0087db' ,'#34478b' ,'#d9b469' ,'#73edff' ,'#28adff' ,'#74caff' ,'#85ffdd' ,'#b8ffeb' ,'#bff7ff' ,'#ffc0cb' ,'#a070a0' ,'#8c198c' ,'#fff8e7' ,'#15fb00' ,'#d9b469' ,'#ecebdf' ,'#8b4516' ,'#fdf56d' ,'#f8a193' ,'#8b8991' ,'#849b96' ,'#ecebdf' ,'#d9b469' ,'#2554c7' ,'#43301d' ,'#403737' ,'#00375d' ,'#6e2c35' ,'#d8bfcc', 'white']

headlabelsc = lambda : choice(colors)
buttonc = (lambda : choice(colors), lambda : choice(colors))
lbc = (lambda : choice(colors), lambda : choice(colors))



root = Tk()
root.geometry('1000x600')
root.title(f'PasswordManager\\User\\{check_active()}')
root.configure(bg = '#161616')
#calculate coordination of screen and window form
x_Left = int(root.winfo_screenwidth()/2 - 500)
y_Top = int(root.winfo_screenheight()/2 - 300)
# Write following format for center screen
root.geometry("+{}+{}".format(x_Left, y_Top))
root.lift()
root.attributes("-topmost", True)

key = createkey(check_active()[-1::-1] + 'N').decode()

def genrate():
    password.delete(0, END)
    password.insert(END, pass_generator())

slpass = None
slpasswd = None
def selectt(event):
    global var1
    global slpass
    global slpasswd
    user = mylist.get(mylist.curselection()).split(' ')
    user = [i for i in user if i != '']

    if len(user) == 1:
        return
    slpass = user[0]
    slpasswd = user[-4]
    var1.set(f'Current selection :  {slpass}')

def removerecord():
    global slpass, var1
    var1.set('Current selection :')
    remove_password(slpass, key)
    reload()

def find(event):
    if username1.get() == '':
        mylist.selection_clear(0, END)
        return
    mylist.selection_clear(0, END)
    for i in range(mylist.size()):
        web = mylist.get(i).split(' ')
        web = [i for i in web if i != '']
        if len(web) == 1:
            continue
        web = web[-3]
        if web.startswith(username1.get()):
            mylist.selection_set(i, i+1)
            mylist.see(i)

def clipboard():
    global slpasswd
    root.clipboard_clear()
    root.clipboard_append(slpasswd)

def insertrecord():
    webcheck(website.get(), webch)
    passcheck(password.get(), passch)
    if (webcheck(website.get(), webch) and passcheck(password.get(), passch)):
        insert_password(password.get(), email.get(), website.get(), username.get(), url.get(), key)
        mylist.see(END)
        reload()
 

def reload():
    global heading
    mylist.delete(0, END)
    loop = tabulate(show_all(key), headers = ['SI.No', 'Username', 'Password', 'Website', 'Email', 'URL',])
    loop = loop.split('\n')
    heading.set(loop[0])
    for row in loop[2:]:
        mylist.insert(END, row)
        mylist.insert(END, '____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________')
    mylist.see(END)

def changecolor():
    global hdtext, lbtext, lbback, btext, bback
    hdtext = headlabelsc()
    lbtext, lbback = lbc[0](), lbc[1]()
    btext, bback = buttonc[0](), buttonc[1]()

    mylist.configure(fg = hdtext, bg = lbtext, selectbackground = choice(colors))

    labelframe.configure(bg = lbback, fg = lbtext )
    removlabel.configure(bg = lbback, fg = lbtext )
    searchlabel.configure(bg = lbback, fg = lbtext )
    optlabel.configure(bg = lbback, fg = lbtext )

    columns.configure(bg = bback, fg = btext)
    clear.configure(bg = bback, fg = btext)
    bnext.configure(bg = bback, fg = btext)
    confirmdel.configure(bg = bback, fg = btext)
    confirm1.configure(bg = bback, fg = btext)
    confirm2.configure(bg = bback, fg = btext)
    confirm3.configure(bg = bback, fg = btext)

    emaillabel.configure(bg = lbback, fg = hdtext)
    weblabel.configure(bg = lbback, fg = hdtext)
    userlabel.configure(bg = lbback, fg = hdtext)
    urllabel.configure(bg = lbback, fg = hdtext)
    passlabel.configure(bg = lbback, fg = hdtext)
    instruct1.configure(bg = lbback, fg = hdtext)
    instruct2.configure(bg = lbback, fg = hdtext)
    userlabel1.configure(bg = lbback, fg = hdtext)

def menu():
	cmds = ['python', 'LOGIN_UI.py']
	p = subprocess.Popen(cmds, start_new_session=True)
	exit()


heading = StringVar()

labelframe = LabelFrame(root, text = 'Add-Password', font = ('helevetica', 10), bg = lbback, fg = lbtext)
labelframe.pack(side = LEFT, fill = BOTH)

columns = Label(root, textvariable = heading, font = ('Courier New', 10), anchor = W, bg = '#161616', fg = 'light green')
columns.pack(fill = BOTH)

scrollbar1 = Scrollbar(root, orient='horizontal', bg = '#161616')
scrollbar1.pack(fill = BOTH, side = BOTTOM)

scrollbar = Scrollbar(root, bg = '#161616')
scrollbar.pack(side = RIGHT, fill = Y)

<<<<<<< HEAD
mylist = Listbox(root, yscrollcommand = scrollbar.set, xscrollcommand = scrollbar1.set, font = ('Courier New', 10), bg = 'light green', fg = 'black', selectbackground = 'white', selectforeground = '#1ed760')
=======
mylist = Listbox(root, yscrollcommand = scrollbar.set, xscrollcommand = scrollbar1.set, font = ('Courier New', 10), bg = 'light green', fg = 'black', selectbackground = '#1ed760', selectforeground = 'white')
>>>>>>> 2de474bede42bdfa4eaa1cc5f11aea1e209a6718
reload()
mylist.pack(side = RIGHT, fill = BOTH, ipadx = 200, expand = YES, anchor = W)
mylist.bind("<<ListboxSelect>>", selectt)

scrollbar.config(command = mylist.yview)
scrollbar1.config(command = mylist.xview)





var1 = StringVar()
var1.set('Current selection :  ')

emaillabel = Label(labelframe, text = 'Registered email', width = 32, anchor = W, bg = lbback, fg = hdtext)
emaillabel.grid(row = 0, column = 0, columnspan =2)

email = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
email.grid(row = 1, column = 0, ipady = 2, columnspan = 3)

webch = StringVar()
webch.set('Website')
weblabel = Label(labelframe, textvariable = webch, width = 32, anchor = W, bg = lbback, fg = hdtext)
weblabel.grid(row = 2, column = 0, columnspan =2)

website = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
website.grid(row = 3, column = 0, ipady = 2, columnspan = 3)

userlabel = Label(labelframe, text = 'Username', width = 32, anchor = W, bg = lbback, fg = hdtext)
userlabel.grid(row = 4, column = 0, columnspan = 2)

username = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36)
username.grid(row = 5, column = 0, ipady = 2, columnspan = 3)

urllabel = Label(labelframe, text = 'URL', width = 32, anchor = W, bg = lbback, fg = hdtext)
urllabel.grid(row = 6, column = 0, columnspan = 2)

url = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
url.grid( row = 7, column = 0, ipady = 2, columnspan = 3)

passch = StringVar()
passch.set('Password')
passlabel = Label(labelframe, textvariable = passch, width = 32, anchor = W, bg = lbback, fg = hdtext)
passlabel.grid(row = 8, column = 0, columnspan = 2)

password = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
password.grid( row = 9, column = 0, ipady = 2, columnspan = 3)

clear = Button(labelframe, text = 'Generate', bg = bback, fg = btext, command = genrate)
clear.grid( row = 10, column = 0, ipady = 3, pady = (5,0), ipadx = 25, sticky = E)
# clear.grid( row = 10, column = 0, ipady = 5, pady = (5,0), ipadx = 37)

bnext = Button(labelframe, text = 'Confirm', command = insertrecord, bg = bback, fg = btext)
bnext.grid(row = 10, column = 1, ipady = 3,pady = (5,0), ipadx = 30, sticky = W+E)
# bnext.grid(row = 10, column = 1, ipady = 5,pady = (5,0), ipadx = 30)



removlabel = Label(labelframe, text = '-Remove-Record-----------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = lbback, fg = lbtext)
removlabel.grid(row = 11, column = 0, columnspan = 3, pady = (5,2)) 

instruct1 = Label(labelframe, text = 'Highlight Record to be Removed', width = 32, anchor = W, bg = lbback, fg = hdtext)
instruct1.grid(row = 12, column = 0, columnspan =2)

instruct2 = Label(labelframe, textvariable = var1, width = 32, anchor = W, bg = lbback, fg = hdtext)
instruct2.grid(row = 13, column = 0, columnspan =2)

confirmdel = Button(labelframe, text = 'Remove', width = 32, bg = bback, fg = btext, command = removerecord)
confirmdel.grid(row = 14, column = 0, columnspan = 3, ipady = 3)




searchlabel = Label(labelframe, text = '-Search-Record------------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = lbback, fg = lbtext)
searchlabel.grid(row = 15, column = 0, columnspan = 3, pady = (5,2)) 

userlabel1 = Label(labelframe, text = 'Website', width = 32, anchor = W, bg = lbback, fg = hdtext)
userlabel1.grid(row = 16, column = 0, columnspan =2)

username1 = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36, name = 'username1')
username1.bindtags(('.!labelframe.username1', 'Entry', '.', 'all'))
username1.grid(row = 17, column = 0, ipady = 2, columnspan = 3)
username1.bind("<KeyRelease>", find)




optlabel = Label(labelframe, text = '-More-Options--------------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = lbback, fg = lbtext)
optlabel.grid(row=18, column=0, columnspan=3, pady=(5, 2))

confirm1 = Button(labelframe, text = 'Copy to clipboard', width = 32, bg = bback, fg = btext, command = clipboard)
confirm1.grid(row = 19, column = 0, columnspan = 3, ipady = 3)

confirm2 = Button(labelframe, text = 'Change Color Theme', width = 32, bg = bback, fg = btext, command = changecolor)
confirm2.grid(row = 20, column = 0, columnspan = 3, ipady = 3)

confirm3 = Button(labelframe, text = 'Log Out', width = 32, bg = bback, fg = btext, command = menu)
confirm3.grid(row = 21, column = 0, columnspan = 3, ipady = 3)


root.mainloop()
