from tkinter import Tk, Label, Button, Entry, Text, END
from datetime import date

root = Tk()
root.title('Getting Started with Widgets')
root.geometry('400x300')

# add widgets
# add label
lbl = Label(text="Hey There!", fg="white", bg="#072F5F", height=1, width=300)

# add label for getting name as input from user
# use entry widget to create a text box for user to enter details
name_lbl = Label(text="Full name", bg="#3895D3")
name_entry = Entry()

# Function to display message
def display():
    # read inmput given by user
    name = name_entry.get()
    # declaring a global variable
    # to make it accessible anywhere in the program global message
    message = "Welcome to the Application! \nToday's date is:"

    greet = "Hello "+name+"\n"
    # displat details in a text box
    # specify where to add the details inside the text box
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

# add a Text widget to display information/messages
text_box = Text(height=3)

# add button and give value of command as a name of the function
# press button, display function will be called automatically
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg='white')

# organize all the widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

# start the GUI event loop
root.mainloop()