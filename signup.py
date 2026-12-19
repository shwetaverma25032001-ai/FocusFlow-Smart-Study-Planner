import sqlite3
import sys
import subprocess
from tkinter import messagebox
import customtkinter as ctk
# Theme
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
# Brown + Cream Colors
BG_COLOR = "#F7F1E7"
DARK_BROWN = "#4A2C1B"
PRIMARY_BROWN = "#79502F"
BORDER_COLOR = "#D6C1A8"
WHITE = "#FFFDF8"
HOVER_BROWN = "#8B6245"
TEXT_GRAY = "#806F60"
# Main Window
app = ctk.CTk()
app.title("FocusFlow - Sign Up")
app.geometry("500x650")
app.resizable(False, False)
# Background
app.configure(fg_color=BG_COLOR)
# Title
title = ctk.CTkLabel(
    app,
    text="Create Your Account",
    font=("Arial", 28, "bold"),
    text_color=DARK_BROWN
)
title.pack(pady=20)
# Full Name
fullname = ctk.CTkEntry(
    app,
    width=350,
    height=40,
    placeholder_text="Full Name",
    fg_color=WHITE,
    border_color=BORDER_COLOR,
    text_color=DARK_BROWN,
    placeholder_text_color=TEXT_GRAY
)
fullname.pack(pady=10)

# Email
email = ctk.CTkEntry(
    app,
    width=350,
    height=40,
    placeholder_text="Email",
    fg_color=WHITE,
    border_color=BORDER_COLOR,
    text_color=DARK_BROWN,
    placeholder_text_color=TEXT_GRAY
)
email.pack(pady=10)

# Username
username = ctk.CTkEntry(
    app,
    width=350,
    height=40,
    placeholder_text="Username",
    fg_color=WHITE,
    border_color=BORDER_COLOR,
    text_color=DARK_BROWN,
    placeholder_text_color=TEXT_GRAY
)
username.pack(pady=10)
# Password
password = ctk.CTkEntry(
    app,
    width=350,
    height=40,
    placeholder_text="Password",
    show="*",
    fg_color=WHITE,
    border_color=BORDER_COLOR,
    text_color=DARK_BROWN,
    placeholder_text_color=TEXT_GRAY
)
password.pack(pady=10)
# Confirm Password
confirm = ctk.CTkEntry(
    app,
    width=350,
    height=40,
    placeholder_text="Confirm Password",
    show="*",
    fg_color=WHITE,
    border_color=BORDER_COLOR,
    text_color=DARK_BROWN,
    placeholder_text_color=TEXT_GRAY
)
confirm.pack(pady=10)
# Create Account Function
def create_account():
    full = fullname.get()
    mail = email.get()
    user = username.get()
    pwd = password.get()
    cpwd = confirm.get()
    # Check empty fields
    if full == "" or mail == "" or user == "" or pwd == "" or cpwd == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields."
        )
        return
    # Check password
    if pwd != cpwd:
        messagebox.showerror(
            "Error",
            "Passwords do not match."
        )
        return
    try:
        conn = sqlite3.connect("FocusFlow.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Users(full_name, email, username, password)
            VALUES(?,?,?,?)
        """, (full, mail, user, pwd))
        conn.commit()
        conn.close()
        messagebox.showinfo(
            "Success",
            "Account Created Successfully!"
        )
        # Close Signup
        app.destroy()
        # Open Login
        subprocess.run(
            [sys.executable, "login.py"]
        )
    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Error",
            "Email or Username already exists."
        )
# Create Account Button
signup_btn = ctk.CTkButton(
    app,
    text="Create Account",
    width=350,
    height=45,
    fg_color=PRIMARY_BROWN,
    hover_color=HOVER_BROWN,
    text_color=WHITE,
    command=create_account
)
signup_btn.pack(pady=20)
# Login Button
def open_login():
    app.destroy()
    subprocess.run(
        [sys.executable, "login.py"]
    )
login_btn = ctk.CTkButton(
    app,
    text="Already have an account? Login",
    width=350,
    height=40,
    fg_color="transparent",
    text_color=PRIMARY_BROWN,
    hover_color="#E7DCCB",
    command=open_login
)
login_btn.pack(pady=5)
app.mainloop()
