#import necessary libraries
from tkinter import *

#Create window 
root = Tk()
root.title('Login app')
root.geometry('400x400')

#Creat a frame to organize elements better
frame = Frame(master=root, height=200, width=360, bg="#d0efff")

#Add widgets 
#Add label
lbl1 = Label(frame, text = "Full name", bg="#3895D3", fg="white", width=12)
lbl2 = Label(frame, text = "Email Id", bg="#3895D3", fg='white', width=12)
lbl3 = Label(frame, text = "Enter Password", bg="#3895D3", fg='white', width=12)

#Use Entry Widget to create a text box for user to enter details
name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame, show="*")

#Function to display the strength of the password, which is dependent on the length of the password
def pass_check():
    if pass_entry == 5:
        print("Your password strength is considered weak.")
    elif pass_entry == 10:
        print("Your password strength is considered mediocre.")
    elif pass_entry == 15:
        print("Your password strength is considered acceptable and very strong. Any more characters entered above this are good for a password combination")

#Function to display the message
def display():
    name = name_entry.get()
    greet = "Hey "+name
    message = "\nWelcome to your new account!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

#Textbox display to message
textbox = Text(bg="#BEBEBE", fg="#000000")

#Add button. When pressed, it will display the message
btn = Button(text = "Create account", command=display, bg="red")

#Arrange all widgets
frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
name_entry.place(x=150, y=20)
lbl2.place(x=20, y=80)
email_entry.place(x=150, y=80)
lbl3.place(x=20, y=140)
pass_entry.place(x=150, y=140)
btn.place(x=130, y=210)
textbox.place(y=250)
print(pass_check())

#Start the GUI event loop
root.mainloop()