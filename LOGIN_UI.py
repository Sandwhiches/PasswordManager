from tkinter import *
from creatingdb import show_users, createdb, activeuser
import subprocess
from itertools import cycle
from time import sleep
import sys
createdb()


def rgb_to_hex(rgb):
    return '#%02x%02x%02x' % rgb





# colors
colors = cycle(((0, 255, 0), (10, 255, 0), (20, 255, 0), (30, 255, 0), (40, 255, 0), (50, 255, 0), (60, 255, 0), (70, 255, 0), (80, 255, 0), (90, 255, 0), (100, 255, 0), (110, 255, 0), (120, 255, 0), (130, 255, 0), (140, 255, 0), (150, 255, 0), (160, 255, 0), (170, 255, 0), (180, 255, 0), (190, 255, 0), (200, 255, 0), (210, 255, 
0), (220, 255, 0), (230, 255, 0), (240, 255, 0), (250, 255, 0), (255, 255, 0), (255, 245, 0), (255, 235, 0), (255, 225, 0), (255, 215, 0), (255, 205, 0), (255, 195, 0), (255, 185, 0), (255, 175, 0), (255, 165, 0), (255, 155, 0), (255, 145, 0), (255, 135, 0), (255, 125, 0), (255, 115, 0), (255, 105, 0), (255, 95, 0), (255, 85, 0), (255, 75, 0), (255, 65, 0), (255, 55, 0), (255, 45, 0), (255, 35, 0), (255, 25, 0), (255, 15, 0), (255, 5, 0), (255, 0, 0), (255, 0, 10), (255, 0, 20), (255, 0, 30), (255, 0, 40), (255, 0, 50), (255, 0, 60), (255, 0, 70), (255, 0, 80), (255, 0, 90), (255, 0, 100), (255, 0, 110), (255, 0, 120), (255, 0, 130), (255, 0, 140), (255, 0, 150), (255, 0, 160), (255, 0, 170), (255, 0, 180), (255, 0, 190), (255, 0, 200), (255, 0, 210), (255, 0, 220), (255, 0, 230), (255, 0, 240), (255, 0, 250), (255, 0, 255), (245, 0, 255), (235, 0, 255), (225, 0, 255), (215, 0, 255), (205, 0, 255), (195, 0, 255), (185, 0, 255), (175, 
0, 255), (165, 0, 255), (155, 0, 255), (145, 0, 255), (135, 0, 255), (125, 0, 255), (115, 0, 255), (105, 0, 255), (95, 0, 255), (85, 0, 255), (75, 0, 255), (65, 0, 255), (55, 0, 255), (45, 0, 255), (35, 0, 255), (25, 0, 255), (15, 0, 255), (5, 0, 255), (0, 0, 255), (0, 10, 255), (0, 20, 255), (0, 30, 255), (0, 40, 
255), (0, 50, 255), (0, 60, 255), (0, 70, 255), (0, 80, 255), (0, 90, 255), (0, 100, 255), (0, 110, 255), (0, 120, 255), (0, 130, 255), (0, 140, 255), (0, 150, 255), (0, 160, 255), (0, 170, 255), (0, 180, 255), (0, 190, 255), (0, 200, 255), (0, 210, 255), (0, 220, 255), (0, 230, 255), (0, 240, 255), (0, 250, 255)))

def updatetitle():
    welcome.configure(fg = rgb_to_hex(next(colors)))
    root.after(500, updatetitle)




root = Tk()
root.geometry('800x600')
root.configure(bg = 'black')
#calculate coordination of screen and window form
x_Left = int(root.winfo_screenwidth()/2 - 400)
y_Top = int(root.winfo_screenheight()/2 - 300)
# Write following format for center screen
root.geometry("+{}+{}".format(x_Left, y_Top))
root.lift()
root.attributes("-topmost", True)


# go to sign-in window
def signup():
    cmd = ['python', 'PM_UI.py']
    subprocess.Popen(cmd, start_new_session = True)
    exit()
    sys.exit()

# go to login window
def login(user):
    global loop
    activeuser(user)
    cmd = ['python', 'PM_PASSCHECK.py']
    subprocess.Popen(cmd, start_new_session = True)
    sys.exit()

# tkinter UI:
# Welcome to~
labelframe = LabelFrame(root, text="Welcome to", font=('helevetica', 10), fg='#1ed760', bg= '#2a2a2a')
labelframe.pack(fill='both', expand = YES)
# '#1ed760', '#00375d'
# PasswordManager
welcome = Label(labelframe, text = 'PasswordManager', font = ('ariel', 65), fg = '#00FF7F', bg = '#161616', relief = RAISED, bd = 8)
welcome.pack(ipady = 5, ipadx = 1000, pady = (70, 0))
'#85ffdd', '#00375d'
'#849b96'


frame2 = Frame(root, bg = 'white')
frame2.place(anchor = 'c', relx = .5, rely = .7)

images = ['user1.PNG', 'user2.PNG', 'user3.PNG', 'user4.PNG', 'user5.PNG']
images = [PhotoImage(file = i) for i in images]

createuser = PhotoImage(file = 'createuser.PNG')
count = len(show_users())
if count == None or count == 0:
    # load the image file
    icon = Canvas(frame2, width = 170, height = 170)
    icon.create_image(0, 0, image= createuser , anchor= NW )
    icon.grid(row = 0, column = 0)

    sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = signup, width = 20, fg = '#1ed760', bg = 'black',bd = 3, relief = GROOVE)
    sign_in.grid(row = 1, column = 0, ipady = 6)

else:
    for i, j in enumerate(show_users()):
        icon = Canvas(frame2, width = 170, height = 170)
        icon.create_image(0, 0, image = images[i], anchor=NW)
        icon.grid(row = 0, column = i)
        log_in = Button(frame2, text = f'Welcome back {j}', command = lambda : login(j), font = ('Helvetica', 10), width = 20, fg = '#1ed760', bg = 'black', bd = 3, relief = GROOVE)
        log_in.grid(row = 1, column = i, ipady = 6)
    if len(show_users()) != 5:
        icon = Canvas(frame2, width = 170, height = 170)
        icon.create_image(0, 0, image= createuser , anchor= NW )
        icon.grid(row = 0, column = len(show_users()))
        sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = signup, width = 20, fg = '#1ed760', bg = 'black',bd = 3, relief = GROOVE)
        sign_in.grid(row = 1, column = len(show_users()), ipady = 6)
    if len(show_users()) >= 4:
        root.geometry('900x600')
        #calculate coordination of screen and window form
        x_Left = int(root.winfo_screenwidth()/2 - 450)
        y_Top = int(root.winfo_screenheight()/2 - 300)
        # Write following format for center screen
        root.geometry("+{}+{}".format(x_Left, y_Top))

updatetitle()


root.mainloop()
