import tkinter
from tkinter import *

# Initialize Window
window = tkinter.Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=500)
window.config(padx=50, pady=50)

# Label
my_label = tkinter.Label(text="I am a label", font=("Arial", 24))
my_label.grid(column=0, row=0)

# Entry
input = Entry()
input.grid(column=3, row=2)

# Button
def button_click():
    global input
    my_label.config(text=f"{input.get()}")

button = Button(text="Click Me", command=button_click)
button.grid(column=1, row=1)

# New Button
new_button = Button(text="I'm a new button", command=button_click)
new_button.grid(column=2, row=0)


window.mainloop()