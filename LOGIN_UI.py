from tkinter import *
from creatingdb import show_users, createdb

createdb()

root = Tk()
root.geometry('800x600')
root.configure(bg = 'black')



# go to sign-in window
def changeframe():
    root.destroy()
    import PM_UI

# go to login window
def login():
    root.destroy()
    activeuser(show_users()[0][1])
    import PM_PASSCHECK


# tkinter UI:
# Welcome to~
labelframe = LabelFrame(root, text="Welcome to", font = ('helevetica', 10), fg = '#1ed760', bg = 'black')
labelframe.pack(fill='both', expand = 'yes')

# PasswordManager
welcome = Label(labelframe, text = 'PasswordManager', font = ('helevetica', 60), fg = 'white', bg = 'black')
welcome.pack(ipady = 60)




frame2 = Frame(root, bg = 'grey')
frame2.place(anchor = 'c', relx = .5, rely = .7)



gif1 = PhotoImage(file='usericon.PNG')
count = len(show_users())
if count == None or count == 0:
    # load the .gif image file
    icon = Canvas(frame2, width = 170, height = 170)
    icon.create_image(0, 0, image=gif1, anchor=NW)
    icon.grid(row = 0, column = 0)
    sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = changeframe, width = 20,bg = '#1ed760', fg = 'white')
    sign_in.grid(row = 1, column = 0, ipady = 6)

    

else:
    for i, j in enumerate(show_users()):
        log_in = Button(frame2, text = f'Welcome back {j[1]}', command = login, font = ('Helvetica', 10), width = 20)
        log_in.grid(row = 0, column = i, ipady = 6)
    sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = changeframe, width = 20)
    sign_in.grid(row = 0, column = j, ipady = 6)






root.mainloop()
