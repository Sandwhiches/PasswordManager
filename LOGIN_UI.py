from tkinter import *
from creatingdb import show_users, createdb, activeuser
import subprocess

createdb()

root = Tk()
root.geometry('800x600')
root.configure(bg = 'black')
#calculate coordination of screen and window form
x_Left = int(root.winfo_screenwidth()/2 - 400)
y_Top = int(root.winfo_screenheight()/2 - 300)
# Write following format for center screen
root.geometry("+{}+{}".format(x_Left, y_Top))


# go to sign-in window
def signup():
    cmd = ['python', 'PM_UI.py']
    subprocess.Popen(cmd, start_new_session = True)
    exit()

# go to login window
def login(user ):
    activeuser(user)
    cmd = ['python', 'PM_PASSCHECK.py']
    subprocess.Popen(cmd, start_new_session = True)
    exit()


# tkinter UI:
# Welcome to~
labelframe = LabelFrame(root, text="Welcome to", font = ('helevetica', 10), fg = '#1ed760', bg = 'black')
labelframe.pack(fill='both', expand = 'yes')

# PasswordManager
welcome = Label(labelframe, text = 'PasswordManager', font = ('helevetica', 60), fg = 'white', bg = 'black')
welcome.pack(ipady = 60)




frame2 = Frame(root, bg = 'grey')
frame2.place(anchor = 'c', relx = .5, rely = .7)

images = ['user1.PNG', 'user2.PNG', 'user3.PNG']
images = [PhotoImage(file = i) for i in images]

createuser = PhotoImage(file = 'createuser.PNG')
count = len(show_users())
if count == None or count == 0:
    # load the image file
    icon = Canvas(frame2, width = 170, height = 170)
    icon.create_image(0, 0, image= createuser , anchor= NW )
    icon.grid(row = 0, column = 0)

    sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = signup, width = 20,bg = '#1ed760', fg = 'white')
    sign_in.grid(row = 1, column = 0, ipady = 6)

else:
    for i, j in enumerate(show_users()):
        icon = Canvas(frame2, width = 170, height = 170)
        icon.create_image(0, 0, image = images[i], anchor=NW)
        icon.grid(row = 0, column = i)
        
        log_in = Button(frame2, text = f'Welcome back {j}', command = lambda : login(j), font = ('Helvetica', 10), width = 20)
        log_in.grid(row = 1, column = i, ipady = 6)
    if len(show_users()) != 3:
        icon = Canvas(frame2, width = 170, height = 170)
        icon.create_image(0, 0, image= createuser , anchor= NW )
        icon.grid(row = 0, column = len(show_users()))
        sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = signup, width = 20)
        sign_in.grid(row = 1, column = len(show_users()), ipady = 6)






root.mainloop()
