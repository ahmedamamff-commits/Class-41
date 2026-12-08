#import necessary libraries
from tkinter import *

#Setting up the main window
root = Tk()
root.geometry("400x300")
root.title("main")

#Function to open New (top level) window
def topwin():
    #Setting up Window
    top = Toplevel()
    top.geometry("180x100")
    top.title("toplevel")

    #Adding a label widget to Top Window
    l2 = Label(top, text="This is toplevel window")
    l2.pack()

    top.mainloop()

#Adding a label and button widget to root main window
l = Label(root, text="This is root window")
btn = Button(root, text="click here to open window", command=topwin)

#Arranging widgets
l.pack()
btn.pack()

root.mainloop()