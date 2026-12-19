import sqlite3
import sys
import subprocess
from tkinter import messagebox
import customtkinter as ctk

# Appearance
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

app = ctk.CTk()
app.title("FocusFlow - Login")
app.geometry("500x500")
app.resizable(False, False)
# Main Background
app.configure(fg_color=BG_COLOR)
# Title
title = ctk.CTkLabel(
    app,
    text="Login to FocusFlow",
    font=("Arial", 28, "bold"),
    text_color=DARK_BROWN
)
title.pack(pady=20)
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
username.pack(pady=15)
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
password.pack(pady=15)
# Login Function
def login():
    user = username.get()
    pwd = password.get()

    conn = sqlite3.connect("FocusFlow.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM Users WHERE username=? AND password=?",
        (user, pwd)
    )
    result = cursor.fetchone()
    conn.close()
    if result:
        messagebox.showinfo("Success", "Login Successful!")
        app.destroy()
        subprocess.run([sys.executable, "dashboard.py"])
    else:
        messagebox.showerror(
            "Error",
            "Invalid Username or Password!"
        )
# Login Button
login_btn = ctk.CTkButton(
    app,
    text="Login",
    width=350,
    height=45,
    fg_color=PRIMARY_BROWN,
    hover_color=HOVER_BROWN,
    text_color=WHITE,
    command=login
)
login_btn.pack(pady=25)

# Sign Up Function
def open_signup():
    app.destroy()
    subprocess.run([sys.executable, "signup.py"])
# Sign Up Button
signup_btn = ctk.CTkButton(
    app,
    text="Don't have an account? Sign Up",
    width=350,
    height=40,
    fg_color="transparent",
    text_color=PRIMARY_BROWN,
    hover_color="#E7DCCB",
    command=open_signup
)
signup_btn.pack(pady=10)
app.mainloop()
