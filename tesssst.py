from tkinter import *

def OnKeyPress(event):
    print('d')

root = Tk()

label = LabelFrame(root)
# print(label.bindtags())
label.pack()
entry1 = Entry(label, name="entry1")
# entry1.bindtags(('.label', 'LabelFrame', '.entry1', 'Entry', '.', 'all'))
entry1.bindtags(c)
print(entry1.bindtags())
entry1.grid(row=0, column=0)
entry1.bind("<KeyPress>", OnKeyPress)

root.mainloop()
