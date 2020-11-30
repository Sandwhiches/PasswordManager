from tkinter import *
from creatingdb import show_users, activeuser

root = Tk()
root.geometry('800x600')

def changeframe():
    root.destroy()
    import PM_UI

def login():
    root.destroy()
    activeuser(show_users()[0][1])
    import PM_PASSCHECK




# Welcome to~
labelframe = LabelFrame(root, text="Welcome to", font = ('helevetica', 10))
labelframe.pack(fill='both', expand = 'yes')
# Welcome to PasswordManager
welcome = Label(labelframe, text = 'PasswordManager', font = ('Helvetica', 50) )
welcome.pack()



frame1 = Frame(welcome, bg = 'black')
frame1.place(anchor = 'c', relx = .5, rely = .45)
# frame1.pack()

frame2 = Frame(root, bg = 'black')
frame2.place(anchor = 'c', relx = .5, rely = .5)

# amount of windows
count = len(show_users())
print(count)
if count == None or count == 0:
    sign_in = Button(frame2, text = 'Click here to create your account' , font = ('Helvetica', 10), command = changeframe)
    sign_in.grid(row = 0, column = 0)
    # sign_in.pack()

else:
    log_in = Button(frame2, text = f'Welcome back to {show_users()[0][1]}', command = login, font = ('Helvetica', 10))
    log_in.grid(row = 0, column = 0)






root.mainloop()
