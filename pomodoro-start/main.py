from tkinter import *
import math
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
rep = 0
def reset():
    global rep
    rep = 0
    check.config(text="✓")

# ---------------------------- TIMER MECHANISM ------------------------------- #

def start_timer():
    global rep
    work_seconds = WORK_MIN * 60
    short_break_seconds = SHORT_BREAK_MIN * 60
    long_break_seconds = LONG_BREAK_MIN * 60
    if rep < 8:
        if rep % 2 == 0:
            count_down(work_seconds)
            title.config(text="Work", fg=GREEN)
        elif rep % 7 == 0:
            count_down(long_break_seconds)
            title.config(text="Break", fg=RED)
        else:
            count_down(short_break_seconds)
            title.config(text="Break", fg=PINK)
    rep += 1



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def count_down(count):
    global rep
    count_minute = math.floor(count/60)
    count_second = count % 60
    if count_second < 10:
        count_second = f"0{count_second}"
    canvas.itemconfig(timer_text, text=f"{count_minute}:{count_second}")
    if count > 0:
        window.after(100, count_down, count-1)
    elif rep < 8:
        start_timer()
    else:
        title.config(text="Complete! Hit reset then start to run another Pomodoro")
    if rep < 3:
        check.config(text="✓")
    elif rep < 5:
        check.config(text="✓✓")
    elif rep < 7:
        check.config(text="✓✓✓")
    elif rep < 9:
        check.config(text="✓✓✓✓")



# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=100, bg=YELLOW)

canvas = Canvas(width=200, height=223, highlightthickness=0)
photo = PhotoImage(file="tomato.png")
canvas.config(bg=YELLOW)
canvas.create_image(100, 110, image=photo)
timer_text = canvas.create_text(103, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

title = Label(text="Timer", bg=YELLOW, fg=GREEN, font=(FONT_NAME, 35, "bold"), pady=25)
title.grid(column=1, row=0)
check = Label(text="✓", bg=YELLOW, fg=GREEN, font=(FONT_NAME, 35, "bold"), pady=25)
check.grid(column=1, row=2)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(column=0, row=2)
reset_button = Button(text="Reset", highlightthickness=0, comman=reset)
reset_button.grid(column=2, row=2)
window.mainloop()