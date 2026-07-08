from tkinter import *
from tkinter import messagebox
import password_generator
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate():
    gen_password = password_generator.password_generator()
    password_entry.delete(0, END)
    password_entry.insert(0, gen_password)
    pyperclip.copy(gen_password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    email = email_entry.get()
    password = password_entry.get()
    website = website_entry.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.askretrycancel("Password Manager", "The required fields are empty.")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            data.update(new_data)
            with open("data.json", "w") as data_file:
                json.dump(data, data_file, indent=4)
                # messagebox.showinfo(title="Password Manager", message="Your credentials has been saved!")
                website_entry.delete(0, END)
                password_entry.delete(0, END)
        finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)
# ---------------------------- Search  -----------------------------
def search_method():
    web = website_entry.get()
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
            if web in data:
                messagebox.showinfo(title="Password Manager", message=f"Website: {data[web]["email"]}\nPassword: {data[web]["password"]}")
            else:
                messagebox.showinfo(title="Password Manager", message="The data does not exist in the file. ")
    except FileNotFoundError:
        messagebox.showinfo(title="Password Manager", message="The data does not exist. ")
    finally:
        website_entry.delete(0, END)
# ---------------------------- UI SETUP -----------------------------
window = Tk()
window.title("Password Manager")
# window.minsize(500, 500)
window.config(padx=20, pady=20)

canvas = Canvas(width=200, height=200)
lock = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=lock)
canvas.grid(column=2, row=1, sticky="nsew")

website = Label(text="Website")
website.config(font=("Tahoma", 10, "normal"))
website.grid(column=1, row=2, sticky="w")

website_entry = Entry()
website_entry.focus()
website_entry.config(width=31)
website_entry.grid(column=2,row=2, sticky="w")

search = Button(text="Search", command=search_method)
search.config(width=14)
search.grid(column=2, row=2, sticky="e")

email = Label(text="Email/Username")
email.config(font=("Tahoma", 10, "normal"))
email.grid(column=1, row=3, sticky="w")

email_entry = Entry()
email_entry.focus()
email_entry.insert(0, "jet3danocup@gmail.com")
email_entry.config(width=50)
email_entry.grid(column=2,row=3, sticky="e")

password = Label(text="Password")
password.config(font=("Tahoma", 10, "normal"))
password.grid(column=1, row=4, sticky="w")

password_entry = Entry()
password_entry.config(width=31)
password_entry.grid(column=2,row=4, sticky="w")

generate = Button(text="Generate Password", command=generate)
generate.config(width=14)
generate.grid(column=2, row=4, sticky="e")

add = Button(text="Add", command=save_password)
add.config(width=42)
add.grid(column=2, row=5)




window.mainloop()