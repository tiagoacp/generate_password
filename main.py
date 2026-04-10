from random import choice, randint, shuffle
from tkinter import *
from tkinter import messagebox
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(numbers) for _ in range(randint(2, 4))]
    password_numbers = [choice(symbols) for _ in range(randint(2, 4))]

    password_list = password_letters + password_numbers + password_symbols

    shuffle(password_list)

    password = "".join(password_list)
    entry_pass.insert(0, string=password)

    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():

    if len(entry_user.get()) < 6  or len(entry_web.get()) < 6 or len(entry_pass.get()) < 6 :
        messagebox.showerror(title="Oops", message=f"Please don't leave any fields empty!")
    else:
        is_ok = messagebox.askokcancel(title=entry_web.get(), message=f"These are the details entered: \nEmail:{entry_user.get()}"
                                                              f" \nPassword: {entry_pass.get()} \nIs it ok to save?")
        if is_ok:
            with open("data.txt", "a") as data_file:
                data_file.write(f"{entry_web.get()} | {entry_user.get()} | {entry_pass.get()}\n")

            entry_web.delete(0, END)
            entry_user.delete(0, END)
            entry_user.insert(0, "tiagoacipreste@gmail.com")
            entry_pass.delete(0, END)
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()

#Title
window.title("Password Manager")
window.config(padx=50, pady=50)


canvas = Canvas(width=300, height=300)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(150, 150, image=logo_img)
canvas.grid(row=0, column=1)

label = Label(text="Website:")
label.grid(row=1, column=0)

entry_web = Entry(width=64)
entry_web.grid(row=1, column=1, columnspan=2)
entry_web.focus()
print(entry_web.get())

email = Label(text="Email/Username:")
email.grid(row=2, column=0)

entry_user= Entry(width=64)
entry_user.grid(row=2, column=1, columnspan=2)
entry_user.insert(0, "tiagoacipreste@gmail.com")
print(entry_user.get())

password = Label(text="Password:")
password.grid(row=3, column=0)

entry_pass= Entry(width=46)
entry_pass.grid(row=3, column=1)
print(entry_pass.get())

button = Button(text="Generate Password", command=generate_password)
button.grid(row=3, column=2)

button = Button(text="Add", width=55, command=save_password)
button.grid(row=4, column=1, columnspan=2)







window.mainloop()