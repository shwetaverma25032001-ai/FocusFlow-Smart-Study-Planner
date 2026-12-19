import sqlite3
import sys
import subprocess
from tkinter import messagebox
import customtkinter as ctk
# FOCUSFLOW - ADD SUBJECT
ctk.set_appearance_mode("light")
# ---------------- COLORS ----------------
BG_COLOR = "#F7F1E7"
SIDEBAR_COLOR = "#5A3825"
SIDEBAR_HOVER = "#765038"
ACTIVE_COLOR = "#8B6245"
DARK_GREEN = "#4A2C1B"
PRIMARY_GREEN = "#79502F"
WHITE = "#FFFDF8"
LIGHT_GREEN = "#EFE2D0"
BORDER_COLOR = "#D6C1A8"
TEXT_GRAY = "#806F60"
# MAIN WINDOW
app = ctk.CTk()
app.title("FocusFlow - Study Planner")
app.geometry("1000x650")
app.resizable(False, False)
app.configure(
    fg_color=BG_COLOR
)
# PAGE NAVIGATION
def open_page(filename):
    app.destroy()
    subprocess.Popen(
        [sys.executable, filename]
    )
# SIDEBAR
sidebar = ctk.CTkFrame(
    app,
    width=250,
    height=650,
    corner_radius=0,
    fg_color=SIDEBAR_COLOR
)
sidebar.place(
    x=0,
    y=0
)
# SIDEBAR LOGO
logo_leaf = ctk.CTkLabel(
    sidebar,
    text="🌿",
    font=("Arial", 43),
    text_color=WHITE
)
logo_leaf.pack(
    pady=(25, 0)
)
logo = ctk.CTkLabel(
    sidebar,
    text="FOCUS FLOW",
    font=("Arial", 27, "bold"),
    text_color=WHITE
)
logo.pack(
    pady=(0, 2)
)
subtitle = ctk.CTkLabel(
    sidebar,
    text="Study Planner",
    font=("Arial", 14),
    text_color="#E8DCD0"
)
subtitle.pack(
    pady=(0, 38)
)
# SIDEBAR BUTTON
def sidebar_button(
    text,
    command,
    active=False
):
    if active:
        fg = ACTIVE_COLOR
        hover = "#9B765A"
    else:
        fg = SIDEBAR_COLOR
        hover = SIDEBAR_HOVER

    btn = ctk.CTkButton(
        sidebar,
        text=text,
        width=210,
        height=50,
        corner_radius=11,
        fg_color=fg,
        hover_color=hover,
        text_color=WHITE,
        font=("Arial", 15, "bold"),
        anchor="w",
        command=command
    )
    btn.pack(
        pady=5
    )
    return btn
# NAVIGATION BUTTONS
sidebar_button(
    "🏠   Add Subject",
    lambda: None,
    active=True
)
sidebar_button(
    "◉   View Subjects",
    lambda: open_page("view_subjects.py")
)

sidebar_button(
    "⏱   Pomodoro Timer",
    lambda: open_page("pomodoro.py")
)
sidebar_button(
    "▥   Progress",
    lambda: open_page("progress.py")
)
# SIDEBAR LINE
line = ctk.CTkFrame(
    sidebar,
    width=195,
    height=2,
    fg_color="#9A765A"
)
line.pack(
    pady=(38, 0)
)
# LOGOUT
def logout():
    app.destroy()

logout_btn = ctk.CTkButton(
    sidebar,
    text="🚪   Logout",
    width=210,
    height=50,
    corner_radius=11,
    fg_color=SIDEBAR_COLOR,
    hover_color="#765038",
    text_color=WHITE,
    font=("Arial", 15, "bold"),
    anchor="w",
    command=logout
)
logout_btn.pack(
    side="bottom",
    pady=30
)

# MAIN AREA
main_area = ctk.CTkFrame(
    app,
    width=750,
    height=650,
    corner_radius=0,
    fg_color=BG_COLOR
)
main_area.place(
    x=250,
    y=0
)
# WELCOME BANNER
welcome_banner = ctk.CTkFrame(
    main_area,
    width=680,
    height=145,
    corner_radius=15,
    fg_color=LIGHT_GREEN,
    border_width=2,
    border_color=BORDER_COLOR
)

welcome_banner.place(
    x=35,
    y=25
)
# Left decorative books
books = ctk.CTkLabel(
    welcome_banner,
    text="🌿\n📚",
    font=("Arial", 32),
    text_color=PRIMARY_GREEN,
    justify="center"
)
books.place(
    x=35,
    y=30
)

# Main heading
welcome_title = ctk.CTkLabel(
    welcome_banner,
    text="FOCUS FLOW",
    font=("Arial", 31, "bold"),
    text_color=DARK_GREEN
)
welcome_title.place(
    x=205,
    y=27
)
# Welcome subtitle
welcome_subtitle = ctk.CTkLabel(
    welcome_banner,
    text="Welcome To Your Study Planner",
    font=("Arial", 18, "bold"),
    text_color=PRIMARY_GREEN
)
welcome_subtitle.place(
    x=175,
    y=76
)
# Small motivational text
quote = ctk.CTkLabel(
    welcome_banner,
    text="Small steps every day lead to big results ♡",
    font=("Arial", 12, "italic"),
    text_color=TEXT_GRAY
)

quote.place(
    x=215,
    y=110
)
# ADD SUBJECT CARD
form_card = ctk.CTkFrame(
    main_area,
    width=680,
    height=390,
    corner_radius=15,
    fg_color=WHITE,
    border_width=2,
    border_color=BORDER_COLOR
)
form_card.place(
    x=35,
    y=190
)
# FORM TITLE ICON
book_icon = ctk.CTkLabel(
    form_card,
    text="📖",
    font=("Arial", 30),
    fg_color=LIGHT_GREEN,
    corner_radius=30,
    width=62,
    height=62
)
book_icon.place(
    x=30,
    y=25
)
# FORM TITLE
form_title = ctk.CTkLabel(
    form_card,
    text="Add New Subject",
    font=("Arial", 27, "bold"),
    text_color=DARK_GREEN
)
form_title.place(
    x=110,
    y=38
)
# SUBJECT LABEL
subject_label = ctk.CTkLabel(
    form_card,
    text="Subject Name",
    font=("Arial", 16, "bold"),
    text_color=DARK_GREEN
)
subject_label.place(
    x=45,
    y=120
)
# SUBJECT ENTRY
subject = ctk.CTkEntry(
    form_card,
    width=590,
    height=52,
    corner_radius=10,
    border_width=2,
    border_color=BORDER_COLOR,
    fg_color=BG_COLOR,
    text_color=DARK_GREEN,
    placeholder_text="Enter subject name...",
    placeholder_text_color="#A18D7A",
    font=("Arial", 15)
)
subject.place(
    x=45,
    y=150
)
# Subject icon

subject_icon = ctk.CTkLabel(
    form_card,
    text="📖",
    font=("Arial", 23),
    text_color=PRIMARY_GREEN
)
subject_icon.place(
    x=600,
    y=161
)
# TOPIC LABEL
topic_label = ctk.CTkLabel(
    form_card,
    text="Topic Name",
    font=("Arial", 16, "bold"),
    text_color=DARK_GREEN
)
topic_label.place(
    x=45,
    y=215
)
# TOPIC ENTRY
topic = ctk.CTkEntry(
    form_card,
    width=590,
    height=52,
    corner_radius=10,
    border_width=2,
    border_color=BORDER_COLOR,
    fg_color=BG_COLOR,
    text_color=DARK_GREEN,
    placeholder_text="Enter topic name...",
    placeholder_text_color="#A18D7A",
    font=("Arial", 15)
)
topic.place(
    x=45,
    y=245
)

# Topic icon
topic_icon = ctk.CTkLabel(
    form_card,
    text="☷",
    font=("Arial", 28, "bold"),
    text_color=PRIMARY_GREEN
)
topic_icon.place(
    x=600,
    y=253
)
# SAVE SUBJECT FUNCTION
def save_subject():
    sub = subject.get().strip()
    top = topic.get().strip()
    # Empty field check
    if sub == "" or top == "":
        messagebox.showerror(
            "Error",
            "Please enter Subject Name and Topic Name."
        )
        return
    try:
        conn = sqlite3.connect(
            "FocusFlow.db"
        )
        cursor = conn.cursor()
       # Check columns
        cursor.execute(
            "PRAGMA table_info(Subjects)"
        )
        columns = [
            column[1]
            for column in cursor.fetchall()
        ]
        # Add topic column if missing
        if "topic_name" not in columns:
            cursor.execute("""
                ALTER TABLE Subjects
                ADD COLUMN topic_name TEXT
            """)
        # Add status column if missing
        if "status" not in columns:
            cursor.execute("""
                ALTER TABLE Subjects
                ADD COLUMN status TEXT DEFAULT 'Pending'
            """)
        # Insert subject
        cursor.execute("""
            INSERT INTO Subjects
            (subject_name, topic_name, status)
            VALUES (?, ?, ?)
        """, (
            sub,
            top,
            "Pending"
        ))
        conn.commit()
        conn.close()
        messagebox.showinfo(
            "Success",
            "Subject Added Successfully!"
        )
        # Clear fields
        subject.delete(
            0,
            "end"
        )
        topic.delete(
            0,
            "end"
        )
        subject.focus()
    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )
# SAVE BUTTON
save_btn = ctk.CTkButton(
    form_card,
    text="▣   Save Subject",
    width=370,
    height=52,
    corner_radius=11,
    fg_color=PRIMARY_GREEN,
    hover_color=SIDEBAR_COLOR,
    text_color=WHITE,
    font=("Arial", 16, "bold"),
    command=save_subject
)

save_btn.place(
    x=155,
    y=320
)
# RUN APPLICATION
app.mainloop()
