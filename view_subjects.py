import sqlite3
import sys
import subprocess
import customtkinter as ctk
# FOCUSFLOW - VIEW SUBJECTS
ctk.set_appearance_mode("light")
# COLORS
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
# LOGO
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
# NAVIGATION
sidebar_button(
    "🏠   Add Subject",
    lambda: open_page("add_subject.py")
)
sidebar_button(
    "◉   View Subjects",
    lambda: None,
    active=True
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
quote = ctk.CTkLabel(
    welcome_banner,
    text="Keep learning, keep growing ♡",
    font=("Arial", 12, "italic"),
    text_color=TEXT_GRAY
)
quote.place(
    x=245,
    y=110
)
# SUBJECTS CARD
subjects_card = ctk.CTkFrame(
    main_area,
    width=680,
    height=390,
    corner_radius=15,
    fg_color=WHITE,
    border_width=2,
    border_color=BORDER_COLOR
)
subjects_card.place(
    x=35,
    y=190
)
# CARD TITLE
title_icon = ctk.CTkLabel(
    subjects_card,
    text="📚",
    font=("Arial", 30),
    fg_color=LIGHT_GREEN,
    corner_radius=30,
    width=62,
    height=62
)
title_icon.place(
    x=30,
    y=22
)
title = ctk.CTkLabel(
    subjects_card,
    text="My Subjects",
    font=("Arial", 27, "bold"),
    text_color=DARK_GREEN
)
title.place(
    x=110,
    y=36
)
# DATABASE SETUP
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
# Add topic_name if missing
if "topic_name" not in columns:
    cursor.execute("""
        ALTER TABLE Subjects
        ADD COLUMN topic_name TEXT
    """)
# Add status if missing
if "status" not in columns:
    cursor.execute("""
        ALTER TABLE Subjects
        ADD COLUMN status TEXT DEFAULT 'Pending'
    """)
    cursor.execute("""
        UPDATE Subjects
        SET status = 'Pending'
        WHERE status IS NULL
    """)
conn.commit()
# GET SUBJECTS
cursor.execute("""
    SELECT rowid, subject_name, topic_name, status
    FROM Subjects
    ORDER BY rowid DESC
""")
rows = cursor.fetchall()
conn.close()
# SCROLLABLE SUBJECT AREA
list_frame = ctk.CTkScrollableFrame(
    subjects_card,
    width=610,
    height=245,
    corner_radius=10,
    fg_color=BG_COLOR,
    scrollbar_button_color=PRIMARY_GREEN,
    scrollbar_button_hover_color=SIDEBAR_COLOR
)
list_frame.place(
    x=30,
    y=95
)
# TOGGLE STATUS
def toggle_status(
    row_id,
    status_label,
    status_button,
    current_status
):
    conn = sqlite3.connect(
        "FocusFlow.db"
    )
    cursor = conn.cursor()
    if current_status == "Completed":
        new_status = "Pending"
        button_text = "✓ Complete"
    else:
        new_status = "Completed"
        button_text = "↩ Pending"
    cursor.execute("""
        UPDATE Subjects
        SET status = ?
        WHERE rowid = ?
    """, (
        new_status,
        row_id
    ))
    conn.commit()
    conn.close()
    # Update status text
    status_label.configure(
        text=new_status
    )
    # Update status appearance
    if new_status == "Completed":

        status_label.configure(
            text_color=PRIMARY_GREEN
        )
    else:
        status_label.configure(
            text_color="#A57950"
        )
    # Update button
    status_button.configure(
        text=button_text,
        command=lambda: toggle_status(
            row_id,
            status_label,
            status_button,
            new_status
        )
    )
# SUBJECT ROW
if rows:
    for (
        row_id,
        subject_name,
        topic_name,
        status
    ) in rows:
        current_status = (
            status
            if status
            else "Pending"
        )
        # ---------------- ROW CARD ----------------
        row = ctk.CTkFrame(
            list_frame,
            width=585,
            height=82,
            corner_radius=11,
            fg_color=WHITE,
            border_width=1,
            border_color=BORDER_COLOR
        )
        row.pack(
            fill="x",
            pady=5,
            padx=3
        )
        row.pack_propagate(False)
        # ---------------- SUBJECT ----------------
        subject_text = ctk.CTkLabel(
            row,
            text=subject_name,
            font=("Arial", 14, "bold"),
            text_color=DARK_GREEN,
            anchor="w"
        )
        subject_text.place(
            x=15,
            y=12
        )
        # ---------------- TOPIC ----------------
        topic_text = ctk.CTkLabel(
            row,
            text=(
                topic_name
                if topic_name
                else "-"
            ),
            font=("Arial", 12),
            text_color=TEXT_GRAY,
            anchor="w"
        )
        topic_text.place(
            x=15,
            y=43
        )
        # ---------------- STATUS ----------------
        status_color = (
            PRIMARY_GREEN
            if current_status == "Completed"
            else "#A57950"
        )
        status_label = ctk.CTkLabel(
            row,
            text=current_status,
            font=("Arial", 12, "bold"),
            text_color=status_color,
            width=100
        )
        status_label.place(
            x=310,
            y=25
        )
        # ---------------- BUTTON TEXT ----------------
        if current_status == "Completed":
            button_text = "↩ Pending"
        else:
            button_text = "✓ Complete"
        # --------------- STATUS BUTTON ----------------
        status_button = ctk.CTkButton(
            row,
            text=button_text,
            width=125,
            height=35,
            corner_radius=9,
            fg_color=PRIMARY_GREEN,
            hover_color=SIDEBAR_COLOR,
            text_color=WHITE,
            font=("Arial", 11, "bold")
        )
        status_button.place(
            x=435,
            y=23
        )
        # ---------------- COMMAND ----------------
        status_button.configure(
            command=lambda
            r=row_id,
            s=status_label,
            b=status_button,
            st=current_status:
            toggle_status(
                r,
                s,
                b,
                st
            )
        )
else:
    # EMPTY STATE
    empty_icon = ctk.CTkLabel(
        list_frame,
        text="📚",
        font=("Arial", 42)
    )
    empty_icon.pack(
        pady=(45, 5)
    )
    empty_text = ctk.CTkLabel(
        list_frame,
        text="No subjects found.",
        font=("Arial", 17, "bold"),
        text_color=DARK_GREEN
    )
    empty_text.pack(
        pady=3
    )
    empty_subtext = ctk.CTkLabel(
        list_frame,
        text="Add your first subject to get started.",
        font=("Arial", 12),
        text_color=TEXT_GRAY
    )
    empty_subtext.pack(
        pady=3
    )
# RUN
app.mainloop()
