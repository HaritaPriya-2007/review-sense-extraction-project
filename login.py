import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Login Page")
window.geometry("800x800")

tk.Label(window, text="Username").pack()
username_entry = tk.Entry(window)
username_entry.pack()

tk.Label(window, text="Password").pack()
password_entry = tk.Entry(window, show="*")
password_entry.pack()

def validate_login():
    username = username_entry.get()
    password = password_entry.get()
    # Replace with actual user validation logic
    if username == "admin" and password == "password":
        messagebox.showinfo("Login Success", "Welcome!")
    else:
        messagebox.showerror("Login Failed", "Incorrect username or password")

tk.Button(window, text="Login", command=validate_login).pack()

window.mainloop()