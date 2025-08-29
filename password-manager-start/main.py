from platform import android_ver
from tkinter import *
from tkinter import messagebox
import string
import random
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def create_password():
    password.delete(0, 'end')
    password.insert(index=0,string=''.join(random.choice(string.ascii_uppercase + string.digits + string.ascii_lowercase) for _ in range(20)))
# ---------------------------- SAVE PASSWORD ------------------------------- #
# convert to saving in json format
def save_password():
    new_data = {
        website.get(): {
            "Username": user.get(),
            "Password": password.get(),
        }
    }
    if len(website.get()) == 0 or len(user.get()) == 0 or len(password.get()) == 0:
        messagebox.showinfo(title="Error", message="You left one or more fields empty therefor no password was saved")
    else:
        is_ok = messagebox.askokcancel(title=f"{website.get()}", message=f"These are the details entered: \n{user.get()} \n {password.get()} \nIs it ok to save?")
        if is_ok:
            try:
                with open("passwords.json", "r") as file:
                    data = json.load(file)
                    data.update(new_data)
                with open("passwords.json", "w") as file:
                    json.dump(data, file, indent=4)
            except FileNotFoundError:
                with open("passwords.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            finally:
                website.delete(0, 'end')
                password.delete(0, 'end')

# ---------------------------- SEARCH ------------------------------- #
def search_passwords():
    try:
        with open("passwords.json", "r") as file:
            data = json.load(file)
            read_user = data[website.get()]["Username"]
            read_pass = data[website.get()]["Password"]

        messagebox.showinfo(title="Your Info", message=f"Your username and password for {website.get()} are\n Username: {read_user}\n Password: {read_pass}")
    except FileNotFoundError:
        messagebox.showinfo(title="Your Info", message=f"You have not saved any passwords yet!")
    except KeyError:
        messagebox.showinfo(title="Your Info", message=f"You have not saved a password for {website.get()} yet!")





# ---------------------------- UI SETUP ------------------------------- #
# Init
window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)
canvas = Canvas(width=200, height=200)
logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo)
canvas.grid(column=1, row=0)

# Labels
website_label = Label(text="Website:", font=("", 18, "" ))
website_label.grid(column=0,row=1, sticky="e")
user_label = Label(text="Email or Username:", font=("", 18, "" ))
user_label.grid(column=0,row=2, sticky="e")
password_label = Label(text="Password:", font=("", 18, "" ))
password_label.grid(column=0,row=3, sticky="e")

# Entries
website = Entry(width=20)
website.grid(column=1, row=1)
website.focus()
user = Entry(width=35)
user.grid(column=1, columnspan=2, row=2)
user.insert(index=0,string="Adamkuhn100@gmail.com")
password = Entry(width=20)
password.grid(column=1, row=3)

# Buttons
search = Button(text="Search Passwords", width=11, command=search_passwords)
search.grid(column=2, row=1)
generate_password = Button(text="Generate Password", width=11, command=create_password)
generate_password.grid(column=2, row=3)
add_password = Button(text="Add Password to Data Bank", width=34, command=save_password)
add_password.grid(column=1, columnspan=2, row=4)




window.mainloop()
