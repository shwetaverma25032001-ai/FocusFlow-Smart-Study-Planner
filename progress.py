import sqlite3
import customtkinter as ctk
import subprocess
import sys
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
# APP
ctk.set_appearance_mode("light")
app = ctk.CTk()
app.title("FocusFlow - Progress")
app.geometry("1000x650")
app.resizable(False, False)
app.configure(fg_color=BG_COLOR)
# NAVIGATION
def open_page(filename):
    app.destroy()
    subprocess.Popen([sys.executable, filename])
def logout():
    app.destroy()
    subprocess.Popen([sys.executable, "login.py"])
# SIDEBAR
sidebar = ctk.CTkFrame(
    app,
    width=250,
    height=650,
    corner_radius=0,
    fg_color=SIDEBAR_COLOR
)
sidebar.place(x=0, y=0)
# Logo
logo = ctk.CTkLabel(
    sidebar,
    text="🌿",
    font=("Arial", 38),
    text_color=WHITE
)
logo.place(x=30, y=28)
app_name = ctk.CTkLabel(
    sidebar,
    text="FOCUS FLOW",
    font=("Arial", 20, "bold"),
    text_color=WHITE
)
app_name.place(x=78, y=35)
tagline = ctk.CTkLabel(
    sidebar,
    text="Study Planner",
    font=("Arial", 12),
    text_color="#E8DCD0"
)
tagline.place(x=80, y=62)
# SIDEBAR BUTTON FUNCTION
def sidebar_button(text, y, command, active=False):
    button = ctk.CTkButton(
        sidebar,
        text=text,
        width=205,
        height=45,
        corner_radius=10,
        fg_color=ACTIVE_COLOR if active else "transparent",
        hover_color=SIDEBAR_HOVER,
        text_color=WHITE,
        font=("Arial", 14, "bold"),
        anchor="w",
        command=command
    )
    button.place(x=22, y=y)
    return button
# SIDEBAR MENU
sidebar_button(
    "🏠   Add Subject",
    145,
    lambda: open_page("add_subject.py")
)
sidebar_button(
    "◉   View Subjects",
    200,
    lambda: open_page("view_subjects.py")
)
sidebar_button(
    "⏱   Pomodoro Timer",
    255,
    lambda: open_page("pomodoro.py")
)
sidebar_button(
    "▥   Progress",
    310,
    lambda: open_page("progress.py"),
    active=True
)
# LOGOUT
logout_button = ctk.CTkButton(
    sidebar,
    text="↪   Logout",
    width=205,
    height=45,
    corner_radius=10,
    fg_color="transparent",
    hover_color=SIDEBAR_HOVER,
    text_color=WHITE,
    font=("Arial", 14, "bold"),
    anchor="w",
    command=logout
)
logout_button.place(x=22, y=575)
# MAIN AREA
main_area = ctk.CTkFrame(
    app,
    width=750,
    height=650,
    corner_radius=0,
    fg_color=BG_COLOR
)
main_area.place(x=250, y=0)
# TOP WELCOME BANNER
welcome = ctk.CTkFrame(
    main_area,
    width=680,
    height=145,
    corner_radius=18,
    fg_color=LIGHT_GREEN,
    border_width=1,
    border_color=BORDER_COLOR
)
welcome.place(x=35, y=25)
small_title = ctk.CTkLabel(
    welcome,
    text="FOCUS FLOW",
    font=("Arial", 13, "bold"),
    text_color=PRIMARY_GREEN
)
small_title.place(x=28, y=25)
welcome_title = ctk.CTkLabel(
    welcome,
    text="Welcome To Your Study Planner",
    font=("Arial", 26, "bold"),
    text_color=DARK_GREEN
)
welcome_title.place(x=28, y=52)
welcome_subtitle = ctk.CTkLabel(
    welcome,
    text="Track your study progress and celebrate your achievements.",
    font=("Arial", 13),
    text_color=TEXT_GRAY
)
welcome_subtitle.place(x=30, y=95)
# PROGRESS CARD
progress_card = ctk.CTkFrame(
    main_area,
    width=680,
    height=390,
    corner_radius=18,
    fg_color=WHITE,
    border_width=1,
    border_color=BORDER_COLOR
)
progress_card.place(x=35, y=190)
# TITLE
progress_title = ctk.CTkLabel(
    progress_card,
    text="📊  Study Progress",
    font=("Arial", 23, "bold"),
    text_color=DARK_GREEN
)
progress_title.place(
    relx=0.5,
    y=28,
    anchor="center"
)
progress_subtitle = ctk.CTkLabel(
    progress_card,
    text="Keep going! Every completed topic brings you closer.",
    font=("Arial", 13),
    text_color=TEXT_GRAY
)
progress_subtitle.place(
    relx=0.5,
    y=63,
    anchor="center"
)
# DATABASE
def get_progress():
    try:
        conn = sqlite3.connect("FocusFlow.db")
        cursor = conn.cursor()
        # Make sure status column exists
        cursor.execute("PRAGMA table_info(Subjects)")
        columns = [column[1] for column in cursor.fetchall()]

        if "status" not in columns:
            cursor.execute(
                "ALTER TABLE Subjects ADD COLUMN status TEXT DEFAULT 'Pending'"
            )

        # Total subjects
        cursor.execute(
            "SELECT COUNT(*) FROM Subjects"
        )
        total_subjects = cursor.fetchone()[0]
        # Completed subjects/topics
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM Subjects
            WHERE status = 'Completed'
            """
        )
        completed = cursor.fetchone()[0]
        # Pending
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM Subjects
            WHERE status != 'Completed'
               OR status IS NULL
            """
        )
        pending = cursor.fetchone()[0]
        conn.commit()
        conn.close()
        if total_subjects > 0:
            percentage = (completed / total_subjects) * 100
        else:
          percentage = 0
        return total_subjects, completed, pending, percentage
    except sqlite3.Error:
        return 0, 0, 0, 0
# GET DATA
total_subjects, completed, pending, percentage = get_progress()
# PROGRESS PERCENTAGE
percentage_label = ctk.CTkLabel(
    progress_card,
    text=f"{percentage:.0f}%",
    font=("Arial", 42, "bold"),
    text_color=PRIMARY_GREEN
)
percentage_label.place(
    relx=0.5,
    y=95,
    anchor="center"
)
progress_text = ctk.CTkLabel(
    progress_card,
    text="Overall Completion",
    font=("Arial", 13, "bold"),
    text_color=TEXT_GRAY
)
progress_text.place(
    relx=0.5,
    y=142,
    anchor="center"
)
# PROGRESS BAR
progress_bar = ctk.CTkProgressBar(
    progress_card,
    width=500,
    height=15,
    corner_radius=10,
    fg_color="#E6DCCE",
    progress_color=PRIMARY_GREEN
)
progress_bar.place(
    relx=0.5,
    y=170,
    anchor="center"
)
progress_bar.set(percentage / 100)
# STAT CARDS
# Total
total_card = ctk.CTkFrame(
    progress_card,
    width=180,
    height=100,
    corner_radius=14,
    fg_color=LIGHT_GREEN
)
total_card.place(x=40, y=205)
total_number = ctk.CTkLabel(
    total_card,
    text=str(total_subjects),
    font=("Arial", 28, "bold"),
    text_color=DARK_GREEN
)
total_number.place(
    relx=0.5,
    y=28,
    anchor="center"
)
total_text = ctk.CTkLabel(
    total_card,
    text="Total Subjects",
    font=("Arial", 12, "bold"),
    text_color=TEXT_GRAY
)
total_text.place(
    relx=0.5,
    y=68,
    anchor="center"
)
# Completed
completed_card = ctk.CTkFrame(
    progress_card,
    width=180,
    height=100,
    corner_radius=14,
    fg_color="#E9DFD1"
)
completed_card.place(x=250, y=205)
completed_number = ctk.CTkLabel(
    completed_card,
    text=str(completed),
    font=("Arial", 28, "bold"),
    text_color=PRIMARY_GREEN
)
completed_number.place(
    relx=0.5,
    y=28,
    anchor="center"
)
completed_text = ctk.CTkLabel(
    completed_card,
    text="Completed",
    font=("Arial", 12, "bold"),
    text_color=TEXT_GRAY
)
completed_text.place(
    relx=0.5,
    y=68,
    anchor="center"
)
# Pending
pending_card = ctk.CTkFrame(
    progress_card,
    width=180,
    height=100,
    corner_radius=14,
    fg_color="#F1E8DC"
)
pending_card.place(x=460, y=205)
pending_number = ctk.CTkLabel(
    pending_card,
    text=str(pending),
    font=("Arial", 28, "bold"),
    text_color=DARK_GREEN
)
pending_number.place(
    relx=0.5,
    y=28,
    anchor="center"
)
pending_text = ctk.CTkLabel(
    pending_card,
    text="Pending",
    font=("Arial", 12, "bold"),
    text_color=TEXT_GRAY
)
pending_text.place(
    relx=0.5,
    y=68,
    anchor="center"
)
# MOTIVATION MESSAGE
if percentage == 100 and total_subjects > 0:
    message = "🎉 Amazing! You completed everything!"
elif percentage >= 75:
    message = "🌟 Great work! You are almost there!"
elif percentage >= 50:
    message = "💪 Keep going! You are halfway there!"
elif percentage > 0:
    message = "🌱 Good start! Keep building your progress!"
else:
    message = "📚 Add subjects and start your study journey!"
motivation_label = ctk.CTkLabel(
    progress_card,
    text=message,
    font=("Arial", 13, "bold"),
    text_color=PRIMARY_GREEN
)
motivation_label.place(
    relx=0.5,
    y=345,
    anchor="center"
)
# RUN APP
app.mainloop()
