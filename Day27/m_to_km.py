import tkinter
from tkinter import Entry, Label, Button

window = tkinter.Tk()
window.title("Miles to Kilometer Converter")

# Entry
entry = Entry()
entry.grid(column=1, row=0)

# Static Labels
input_label = Label(text="Miles")
input_label.grid(column=2, row=0)
output_label_1 = Label(text="is equal to")
output_label_1.grid(column=0, row=1)
output_label_2 = Label(text="Kilometers")
output_label_2.grid(column=2, row=1)

# Dynamic Label
output_label_3 = Label()
output_label_3.grid(column=1, row=1)

# Button
def calculate():
    km = int(entry.get()) * 1.609
    output_label_3.config(text=f"{km}")
calculate_button = Button(text="Calculate", command=calculate)
calculate_button.grid(column=1, row=2)




window.mainloop()