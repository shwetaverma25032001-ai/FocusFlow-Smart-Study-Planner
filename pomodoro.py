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
app.title("FocusFlow - Pomodoro Timer")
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
# SIDEBAR BUTTON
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
    lambda: open_page("pomodoro.py"),
    active=True
)
sidebar_button(
    "▥   Progress",
    310,
    lambda: open_page("progress.py")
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
# WELCOME BANNER
# SAME STYLE AS VIEW SUBJECTS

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
    text="Stay focused and make every study session count.",
    font=("Arial", 13),
    text_color=TEXT_GRAY
)
welcome_subtitle.place(x=30, y=95)
# POMODORO CARD
timer_card = ctk.CTkFrame(
    main_area,
    width=680,
    height=390,
    corner_radius=18,
    fg_color=WHITE,
    border_width=1,
    border_color=BORDER_COLOR
)
timer_card.place(x=35, y=190)
# TIMER TITLE
timer_title = ctk.CTkLabel(
    timer_card,
    text="⏱  Pomodoro Timer",
    font=("Arial", 23, "bold"),
    text_color=DARK_GREEN
)
timer_title.place(
    relx=0.5,
    y=30,
    anchor="center"
)
timer_description = ctk.CTkLabel(
    timer_card,
    text="Focus for 25 minutes, then take a short break.",
    font=("Arial", 13),
    text_color=TEXT_GRAY
)
timer_description.place(
    relx=0.5,
    y=65,
    anchor="center"
)
# TIMER DISPLAY
timer_box = ctk.CTkFrame(
    timer_card,
    width=380,
    height=130,
    corner_radius=18,
    fg_color=LIGHT_GREEN
)
timer_box.place(
    relx=0.5,
    y=100,
    anchor="n"
)
timer_label = ctk.CTkLabel(
    timer_box,
    text="25:00",
    font=("Arial", 55, "bold"),
    text_color=DARK_GREEN
)
timer_label.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)
# TIMER VARIABLES
time_left = 25 * 60
running = False
# UPDATE TIMER
def update_timer():

    global time_left, running
    if running and time_left > 0:
        time_left -= 1
        minutes = time_left // 60
        seconds = time_left % 60
        timer_label.configure(
            text=f"{minutes:02d}:{seconds:02d}"
        )
        app.after(1000, update_timer)
    elif running and time_left == 0:
        running = False
        timer_label.configure(
            text="00:00"
        )
        status_label.configure(
            text="🎉  Session Complete!",
            text_color=PRIMARY_GREEN
        )
# START TIMER
def start_timer():
    global running
    if not running and time_left > 0:

        running = True
        status_label.configure(
            text="●  Timer is running...",
            text_color=PRIMARY_GREEN
        )
        update_timer()
# PAUSE TIMER
def pause_timer():
    global running
    running = False
    status_label.configure(
        text="⏸  Timer Paused",
        text_color=TEXT_GRAY
    )
# RESET TIMER
def reset_timer():
    global time_left, running
    running = False
    time_left = 25 * 60
    timer_label.configure(
        text="25:00"
    )
    status_label.configure(
        text="Ready to focus!",
        text_color=TEXT_GRAY
    )
# BUTTON FRAME
button_frame = ctk.CTkFrame(
    timer_card,
    fg_color="transparent"
)
button_frame.place(
    relx=0.5,
    y=250,
    anchor="n"
)
# START BUTTON
start_button = ctk.CTkButton(
    button_frame,
    text="▶  Start",
    width=130,
    height=45,
    corner_radius=10,
    fg_color=PRIMARY_GREEN,
    hover_color=ACTIVE_COLOR,
    text_color=WHITE,
    font=("Arial", 14, "bold"),
    command=start_timer
)
start_button.grid(
    row=0,
    column=0,
    padx=8
)
# PAUSE BUTTON
pause_button = ctk.CTkButton(
    button_frame,
    text="⏸  Pause",
    width=130,
    height=45,
    corner_radius=10,
    fg_color=SIDEBAR_COLOR,
    hover_color=SIDEBAR_HOVER,
    text_color=WHITE,
    font=("Arial", 14, "bold"),
    command=pause_timer
)
pause_button.grid(
    row=0,
    column=1,
    padx=8
)
# RESET BUTTON
reset_button = ctk.CTkButton(
    button_frame,
    text="↻  Reset",
    width=130,
    height=45,
    corner_radius=10,
    fg_color="#E7DCCB",
    hover_color="#D8C8B4",
    text_color=DARK_GREEN,
    font=("Arial", 14, "bold"),
    command=reset_timer
)
reset_button.grid(
    row=0,
    column=2,
    padx=8
)
# STATUS
status_label = ctk.CTkLabel(
    timer_card,
    text="Ready to focus!",
    font=("Arial", 13, "bold"),
    text_color=TEXT_GRAY
)
status_label.place(
    relx=0.5,
    y=320,
    anchor="center"
)
# RUN APP
app.mainloop()
