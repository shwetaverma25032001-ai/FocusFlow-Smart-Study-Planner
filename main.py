import customtkinter as ctk
import sys
import subprocess
# ---------------- THEME ----------------
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
# ---------------- MAIN WINDOW ----------------
app = ctk.CTk()
app.title("FocusFlow - Smart Study Planner")
app.geometry("900x600")
app.resizable(False, False)
# Cream background
app.configure(fg_color="#FFF4E6")
# ---------------- TITLE ----------------

title = ctk.CTkLabel(
    app,
    text="📚 FocusFlow",
    font=("Arial", 38, "bold"),
    text_color="#6B4226"
)
title.pack(pady=(65, 5))
# ---------------- SUBTITLE ----------------
subtitle = ctk.CTkLabel(
    app,
    text="Smart Study Planner",
    font=("Arial", 21, "bold"),
    text_color="#8B5E3C"
)
subtitle.pack(pady=(0, 25))
# ---------------- WELCOME TEXT ----------------
welcome = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 24, "bold"),
    text_color="#6B4226"
)
welcome.pack(pady=10)
# ---------------- TYPING ANIMATION ----------------
welcome_text = "Welcome to FocusFlow!"
typing_index = 0

def typing_animation():
    global typing_index
    if typing_index <= len(welcome_text):
        welcome.configure(
            text=welcome_text[:typing_index]
        )
        typing_index += 1
        app.after(90, typing_animation)
# Start typing animation
app.after(500, typing_animation)

# ---------------- DESCRIPTION ----------------
description = ctk.CTkLabel(
    app,
    text="Plan your studies.\nManage your tasks.\nAchieve your goals.",
    font=("Arial", 17),
    text_color="#5C4033",
    justify="center"
)
description.pack(pady=25)
# ---------------- MOTIVATIONAL MESSAGE --------------
message = ctk.CTkLabel(
    app,
    text="✨ Stay focused • Stay organized • Keep learning ✨",
    font=("Arial", 15, "italic"),
    text_color="#9A6A4F"
)
message.pack(pady=5)

# ---------------- GET STARTED FUNCTION ---------------
def get_started():
    app.destroy()
    subprocess.run([sys.executable, "signup.py"])
# ---------------- GET STARTED BUTTON ----------------
button = ctk.CTkButton(
    app,
    text="Get Started  →",
    width=250,
    height=50,
    corner_radius=12,
    font=("Arial", 17, "bold"),
    fg_color="#8B5E3C",
    hover_color="#6B4226",
    text_color="white",
    command=get_started
)
button.pack(pady=30)

# ---------------- FOOTER ----------------
footer = ctk.CTkLabel(
    app,
    text="© 2026 FocusFlow | Developed by Shweta",
    font=("Arial", 12),
    text_color="#8B6F5A"
)
footer.pack(side="bottom", pady=25)
# ---------------- RUN APPLICATION ----------------
app.mainloop()

