from tkinter import *

root = Tk()

images = ['user1.PNG', 'user2.PNG', 'user3.PNG', 'user4.PNG', 'user5.PNG']
images = [PhotoImage(file = i) for i in images]
createuser = PhotoImage(file = 'createuser.PNG')
