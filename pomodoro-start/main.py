from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# ---------------------------- TIMER RESET ------------------------------- # 

# ---------------------------- TIMER MECHANISM ------------------------------- # 

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=100, bg=YELLOW)

canvas = Canvas(width=200, height=223, highlightthickness=0)
photo = PhotoImage(file="tomato.png")
canvas.config(bg=YELLOW)
canvas.create_image(100, 110, image=photo)
canvas.create_text(103, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

title = Label(text="Timer", bg=YELLOW, fg=GREEN, font=(FONT_NAME, 35, "bold"), pady=25)
title.grid(column=1, row=0)
title = Label(text="✓", bg=YELLOW, fg=GREEN, font=(FONT_NAME, 35, "bold"), pady=25)
title.grid(column=1, row=2)

start_button = Button(text="Start", highlightthickness=0)
start_button.grid(column=0, row=2)
reset_button = Button(text="Reset", highlightthickness=0,)
reset_button.grid(column=2, row=2)
window.mainloop()