import customtkinter as ctk
import sqlite3
import subprocess
import sys
# COLOUR THEME
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")
BG_COLOR = "#F7F1E7"
SIDEBAR_COLOR = "#5A3825"
SIDEBAR_HOVER = "#765038"
ACTIVE_COLOR = "#8B6245"
PRIMARY_BROWN = "#79502F"
DARK_BROWN = "#4A2C1B"
WHITE = "#FFFDF8"
LIGHT_CREAM = "#EFE2D0"
BORDER_COLOR = "#D6C1A8"
TEXT_GRAY = "#806F60"
# Compatibility with old code
PRIMARY_GREEN = PRIMARY_BROWN
# APP
app = ctk.CTk()
app.title("FocusFlow - Smart Study Planner")
app.geometry("1000x650")
app.resizable(False, False)
app.configure(fg_color=BG_COLOR)
# DATABASE
def setup_database():
    conn = sqlite3.connect("FocusFlow.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Subjects (
            subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            subject_name TEXT NOT NULL,
            topic_name TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            color TEXT
        )
    """)
    # Check columns
    cursor.execute("PRAGMA table_info(Subjects)")
    columns = [column[1] for column in cursor.fetchall()]
    if "topic_name" not in columns:
        cursor.execute(
            "ALTER TABLE Subjects ADD COLUMN topic_name TEXT DEFAULT ''"
        )
    if "status" not in columns:
        cursor.execute(
            "ALTER TABLE Subjects ADD COLUMN status TEXT DEFAULT 'Pending'"
        )
    if "color" not in columns:
        cursor.execute(
            "ALTER TABLE Subjects ADD COLUMN color TEXT"
        )
    conn.commit()
    conn.close()
setup_database()
# MAIN LAYOUT
sidebar = ctk.CTkFrame(
    app,
    width=250,
    height=650,
    corner_radius=0,
    fg_color=SIDEBAR_COLOR
)
sidebar.place(x=0, y=0)
content_area = ctk.CTkFrame(
    app,
    width=750,
    height=650,
    corner_radius=0,
    fg_color=BG_COLOR
)
content_area.place(x=250, y=0)
# SIDEBAR HEADER
logo = ctk.CTkLabel(
    sidebar,
    text="🍃",
    font=("Arial", 38),
    text_color=WHITE
)
logo.place(x=95, y=28)

brand = ctk.CTkLabel(
    sidebar,
    text="FOCUS FLOW",
    font=("Arial", 22, "bold"),
    text_color=WHITE
)
brand.place(x=48, y=78)

planner_text = ctk.CTkLabel(
    sidebar,
    text="Study Planner",
    font=("Arial", 13),
    text_color="#EADDD0"
)
planner_text.place(x=82, y=110)

# SIDEBAR BUTTONS
sidebar_buttons = {}
def create_sidebar_button(text, icon, y, command):
    button = ctk.CTkButton(
        sidebar,
        text=f"{icon}   {text}",
        width=210,
        height=48,
        corner_radius=12,
        fg_color=SIDEBAR_COLOR,
        hover_color=SIDEBAR_HOVER,
        text_color=WHITE,
        font=("Arial", 15, "bold"),
        anchor="w",
        command=command
    )
    button.place(x=20, y=y)
    sidebar_buttons[text] = button
    return button
# PAGE VARIABLES
current_page = None
current_page_name = None
pages = {}
time_left = 25 * 60
timer_running = False
timer_label = None
# SIDEBAR ACTIVE STATE
def set_active_button(active_name):
    for name, button in sidebar_buttons.items():
        if name == active_name:
            button.configure(
                fg_color=ACTIVE_COLOR,
                hover_color=ACTIVE_COLOR
            )
        else:
            button.configure(
                fg_color=SIDEBAR_COLOR,
                hover_color=SIDEBAR_HOVER
            )
# COMMON PAGE FRAME
def create_page():
    page = ctk.CTkFrame(
        content_area,
        width=750,
        height=650,
        corner_radius=0,
        fg_color=BG_COLOR
    )
    return page
# WELCOME BANNER
def create_welcome_banner(parent):
    banner = ctk.CTkFrame(
        parent,
        width=680,
        height=145,
        corner_radius=18,
        fg_color=LIGHT_CREAM,
        border_width=1,
        border_color=BORDER_COLOR
    )
    banner.place(x=35, y=25)
    leaf = ctk.CTkLabel(
        banner,
        text="🍃",
        font=("Arial", 48),
        text_color=PRIMARY_BROWN
    )
    leaf.place(x=35, y=28)
    title = ctk.CTkLabel(
        banner,
        text="FOCUS FLOW",
        font=("Arial", 28, "bold"),
        text_color=DARK_BROWN
    )
    title.place(x=105, y=25)
    subtitle = ctk.CTkLabel(
        banner,
        text="Welcome To Your Study Planner",
        font=("Arial", 18),
        text_color=PRIMARY_BROWN
    )
    subtitle.place(x=107, y=70)
    quote = ctk.CTkLabel(
        banner,
        text="Small steps\n"
             "every day\n"
             "lead to big results ♥",
        font=("Arial", 14, "italic"),
        text_color=DARK_BROWN,
        justify="left"
    )
    quote.place(x=505, y=30)
    return banner
# DASHBOARD PAGE
def create_dashboard_page():
    page = create_page()

    create_welcome_banner(page)
    # -------------------------
    # DATABASE STATS
    # -------------------------
    conn = sqlite3.connect("FocusFlow.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Subjects")
    total_subjects = cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM Subjects
        WHERE topic_name IS NOT NULL
        AND TRIM(topic_name) != ''
    """)
    total_topics = cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM Subjects
        WHERE status = 'Completed'
    """)
    completed = cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM Subjects
        WHERE status != 'Completed'
        OR status IS NULL
    """)
    pending = cursor.fetchone()[0]
    conn.close()  
    progress = 0
    if total_subjects > 0:
        progress = int((completed / total_subjects) * 100)
    # -------------------------
    # STAT CARD FUNCTION
    # -------------------------
    def stat_card(x, title, value, subtitle, icon):

        card = ctk.CTkFrame(
            page,
            width=160,
            height=125,
            corner_radius=15,
            fg_color=WHITE,
            border_width=1,
            border_color=BORDER_COLOR
        )
        card.place(x=x, y=190)

        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            width=42,
            height=42,
            corner_radius=21,
            fg_color=PRIMARY_BROWN,
            text_color=WHITE,
            font=("Arial", 20)
        )
        icon_label.place(x=15, y=18)

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 12, "bold"),
            text_color=DARK_BROWN
        )
        title_label.place(x=65, y=18)

        value_label = ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            text_color=PRIMARY_BROWN
        )
        value_label.place(x=65, y=43)

        sub_label = ctk.CTkLabel(
            card,
            text=subtitle,
            font=("Arial", 10),
            text_color=TEXT_GRAY
        )
        sub_label.place(x=65, y=82)
    stat_card(
        35,
        "Total Subjects",
        total_subjects,
        "Active Subjects",
        "📚"
    )
    stat_card(
        205,
        "Total Topics",
        total_topics,
        "Topics Added",
        "☷"
    )
    stat_card(
        375,
        "Completed",
        completed,
        "Subjects Done",
        "✓"
    )
    stat_card(
        545,
        "Progress",
        f"{progress}%",
        "Overall Progress",
        "▥"
    )
    # TODAY'S SUBJECTS CARD
    subject_card = ctk.CTkFrame(
        page,
        width=445,
        height=385,
        corner_radius=17,
        fg_color=WHITE,
        border_width=1,
        border_color=BORDER_COLOR
    )
    subject_card.place(x=35, y=335)

    heading = ctk.CTkLabel(
        subject_card,
        text="📚  Today's Subjects",
        font=("Arial", 20, "bold"),
        text_color=DARK_BROWN
    )
    heading.place(x=22, y=18)

    view_all = ctk.CTkButton(
        subject_card,
        text="View All →",
        width=90,
        height=30,
        corner_radius=10,
        fg_color="transparent",
        hover_color=LIGHT_CREAM,
        text_color=PRIMARY_BROWN,
        font=("Arial", 12, "bold"),
        command=lambda: show_page("view")
    )
    view_all.place(x=335, y=18)

    line = ctk.CTkFrame(
        subject_card,
        width=400,
        height=1,
        fg_color=BORDER_COLOR
    )
    line.place(x=22, y=57)

    # Get latest subjects
    conn = sqlite3.connect("FocusFlow.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT subject_name, topic_name, status
        FROM Subjects
        ORDER BY subject_id DESC
        LIMIT 6
    """)

    subjects = cursor.fetchall()
    conn.close()

    if not subjects:

        empty = ctk.CTkLabel(
            subject_card,
            text="No subjects added yet.",
            font=("Arial", 14),
            text_color=TEXT_GRAY
        )
        empty.place(x=135, y=170)

    else:

        y = 75

        for subject_name, topic_name, status in subjects:

            status_text = status if status else "Pending"

            row = ctk.CTkFrame(
                subject_card,
                width=400,
                height=43,
                corner_radius=8,
                fg_color=LIGHT_CREAM
            )
            row.place(x=22, y=y)

            subject_label = ctk.CTkLabel(
                row,
                text=subject_name,
                font=("Arial", 13, "bold"),
                text_color=DARK_BROWN,
                anchor="w"
            )
            subject_label.place(x=12, y=3)

            topic_label = ctk.CTkLabel(
                row,
                text=topic_name,
                font=("Arial", 10),
                text_color=TEXT_GRAY,
                anchor="w"
            )
            topic_label.place(x=12, y=22)

            status_label = ctk.CTkLabel(
                row,
                text=status_text,
                font=("Arial", 10, "bold"),
                text_color=(
                    "#5C7448"
                    if status_text == "Completed"
                    else PRIMARY_BROWN
                )
            )
            status_label.place(x=315, y=13)
            y  = 49
    # MOTIVATION CARD
    motivation_card = ctk.CTkFrame(
        page,
        width=230,
        height=385,
        corner_radius=17,
        fg_color=LIGHT_CREAM,
        border_width=1,
        border_color=BORDER_COLOR
    )
    motivation_card.place(x=500, y=335)
    motivation_title = ctk.CTkLabel(
        motivation_card,
        text="You're doing\ngreat!",
        font=("Arial", 24, "bold"),
        text_color=DARK_BROWN,
        justify="left"
    )
    motivation_title.place(x=25, y=35)
    motivation_text = ctk.CTkLabel(
        motivation_card,
        text="Every bit of effort\n"
             "counts.\n\n"
             "Keep going! ♥",
        font=("Arial", 15),
        text_color=PRIMARY_BROWN,
        justify="left"
    )
    motivation_text.place(x=25, y=115)
    books = ctk.CTkLabel(
        motivation_card,
        text="📚\n🌿",
        font=("Arial", 45),
        text_color=PRIMARY_BROWN
    )
    books.place(x=125, y=265)
    return page
# ADD SUBJECT PAGE
def create_add_subject_page():
    page = create_page()
    create_welcome_banner(page)
    card = ctk.CTkFrame(
        page,
        width=680,
        height=390,
        corner_radius=17,
        fg_color=WHITE,
        border_width=1,
        border_color=BORDER_COLOR
    )
    card.place(x=35, y=190)

    title = ctk.CTkLabel(
        card,
        text="📚  Add New Subject",
        font=("Arial", 23, "bold"),
        text_color=DARK_BROWN
    )
    title.place(x=30, y=25)

    subtitle = ctk.CTkLabel(
        card,
        text="Add a subject and its topic to your study planner.",
        font=("Arial", 13),
        text_color=TEXT_GRAY
    )
    subtitle.place(x=30, y=65)

    subject_label = ctk.CTkLabel(
        card,
        text="Subject Name",
        font=("Arial", 14, "bold"),
        text_color=DARK_BROWN
    )
    subject_label.place(x=30, y=115)

    subject_entry = ctk.CTkEntry(
        card,
        width=600,
        height=45,
        corner_radius=10,
        fg_color=BG_COLOR,
        border_color=BORDER_COLOR,
        text_color=DARK_BROWN,
        placeholder_text="Enter subject name..."
    )
    subject_entry.place(x=30, y=145)

    topic_label = ctk.CTkLabel(
        card,
        text="Topic Name",
        font=("Arial", 14, "bold"),
        text_color=DARK_BROWN
    )
    topic_label.place(x=30, y=205)

    topic_entry = ctk.CTkEntry(
        card,
        width=600,
        height=45,
        corner_radius=10,
        fg_color=BG_COLOR,
        border_color=BORDER_COLOR,
        text_color=DARK_BROWN,
        placeholder_text="Enter topic name..."
    )
    topic_entry.place(x=30, y=235)

    def save_subject():

        subject = subject_entry.get().strip()
        topic = topic_entry.get().strip()
        if not subject:
            ctk.CTkMessagebox if False else None
            from tkinter import messagebox
            messagebox.showwarning(
                "Missing Subject",
                "Please enter subject name."
            )
            return
        if not topic:
            from tkinter import messagebox
            messagebox.showwarning(
                "Missing Topic",
                "Please enter topic name."
            )
            return
        conn = sqlite3.connect("FocusFlow.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Subjects
            (subject_name, topic_name, status)
            VALUES (?, ?, ?)
        """, (subject, topic, "Pending"))
        conn.commit()
        conn.close()
        from tkinter import messagebox
        messagebox.showinfo(
            "Success",
            "Subject added successfully!"
        )
        subject_entry.delete(0, "end")
        topic_entry.delete(0, "end")
    save_button = ctk.CTkButton(
        card,
        text="Save Subject",
        width=210,
        height=45,
        corner_radius=12,
        fg_color=PRIMARY_BROWN,
        hover_color=SIDEBAR_HOVER,
        text_color=WHITE,
        font=("Arial", 15, "bold"),
        command=save_subject
    )
    save_button.place(x=235, y=315)

    return page
# VIEW SUBJECTS PAGE
def create_view_subjects_page():
    page = create_page()
    title = ctk.CTkLabel(
        page,
        text="📚  My Subjects",
        font=("Arial", 27, "bold"),
        text_color=DARK_BROWN
    )
    title.place(x=35, y=28)
    subtitle = ctk.CTkLabel(
        page,
        text="View and manage all your subjects.",
        font=("Arial", 13),
        text_color=TEXT_GRAY
    )
    subtitle.place(x=38, y=70)
    card = ctk.CTkFrame(
        page,
        width=680,
        height=520,
        corner_radius=17,
        fg_color=WHITE,
        border_width=1,
        border_color=BORDER_COLOR
    )
    card.place(x=35, y=105)
    # Header
    headers = [
        ("Subject Name", 25),
        ("Topic Name", 220),
        ("Status", 420),
        ("Action", 535)
    ]
    for text, x in headers:
        label = ctk.CTkLabel(
            card,
            text=text,
            font=("Arial", 12, "bold"),
            text_color=DARK_BROWN
        )
        label.place(x=x, y=18)
    line = ctk.CTkFrame(
        card,
        width=630,
        height=1,
        fg_color=BORDER_COLOR
    )
    line.place(x=25, y=48)
    # Scrollable area
    scroll = ctk.CTkScrollableFrame(
        card,
        width=630,
        height=445,
        corner_radius=10,
        fg_color=WHITE,
        scrollbar_button_color=PRIMARY_BROWN,
        scrollbar_button_hover_color=SIDEBAR_HOVER
    )
    scroll.place(x=20, y=55)
    conn = sqlite3.connect("FocusFlow.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT rowid, subject_name, topic_name, status
        FROM Subjects
        ORDER BY rowid DESC
    """)
    subjects = cursor.fetchall()
    conn.close()
    if not subjects:
        empty = ctk.CTkLabel(
            scroll,
            text="No subjects found.",
            font=("Arial", 15),
            text_color=TEXT_GRAY
        )
        empty.pack(pady=100)
    else:
        for row_id, subject, topic, status in subjects:
            row = ctk.CTkFrame(
                scroll,
                width=610,
                height=62,
                corner_radius=10,
                fg_color=LIGHT_CREAM
            )
            row.pack(fill="x", pady=5)

            subject_label = ctk.CTkLabel(
                row,
                text=subject,
                font=("Arial", 13, "bold"),
                text_color=DARK_BROWN,
                anchor="w"
            )
            subject_label.place(x=12, y=8)
            topic_label = ctk.CTkLabel(
                row,
                text=topic,
                font=("Arial", 11),
                text_color=TEXT_GRAY,
                anchor="w"
            )
            topic_label.place(x=195, y=8)

            current_status = status if status else "Pending"
            status_label = ctk.CTkLabel(
                row,
                text=current_status,
                width=90,
                height=27,
                corner_radius=9,
                fg_color=(
                    "#DDE8D2"
                    if current_status == "Completed"
                    else "#EAD8C5"
                ),
                text_color=(
                    "#4E6840"
                    if current_status == "Completed"
                    else PRIMARY_BROWN
                ),
                font=("Arial", 10, "bold")
            )
            status_label.place(x=385, y=17)
            def toggle_status(
                rid=row_id,
                status_lbl=status_label
            ):
                conn2 = sqlite3.connect("FocusFlow.db")
                cursor2 = conn2.cursor()
                cursor2.execute(
                    "SELECT status FROM Subjects WHERE rowid=?",
                    (rid,)
                )
                result = cursor2.fetchone()

                if result:
                    old_status = result[0] or "Pending"
                    if old_status == "Completed":
                        new_status = "Pending"
                    else:
                        new_status = "Completed"
                    cursor2.execute(
                        """
                        UPDATE Subjects
                        SET status=?
                        WHERE rowid=?
                        """,
                        (new_status, rid)
                    )
                    conn2.commit()
                    status_lbl.configure(
                        text=new_status,
                        fg_color=(
                            "#DDE8D2"
                            if new_status == "Completed"
                            else "#EAD8C5"
                        ),
                        text_color=(
                            "#4E6840"
                            if new_status == "Completed"
                            else PRIMARY_BROWN
                        )
                    )
                conn2.close()
            action_button = ctk.CTkButton(
                row,
                text=(
                    "Pending"
                    if current_status == "Completed"
                    else "Complete"
                ),
                width=95,
                height=32,
                corner_radius=9,
                fg_color=PRIMARY_BROWN,
                hover_color=SIDEBAR_HOVER,
                text_color=WHITE,
                font=("Arial", 10, "bold"),
                command=toggle_status
            )
            action_button.place(x=500, y=15)
    return page
# POMODORO PAGE
def create_pomodoro_page():
    global timer_label
    page = create_page()
    title = ctk.CTkLabel(
        page,
        text="⏱  Pomodoro Timer",
        font=("Arial", 28, "bold"),
        text_color=DARK_BROWN
    )
    title.place(x=35, y=30)
    subtitle = ctk.CTkLabel(
        page,
        text="Stay focused with a 25-minute study session.",
        font=("Arial", 13),
        text_color=TEXT_GRAY
    )
    subtitle.place(x=38, y=72)
    card = ctk.CTkFrame(
        page,
        width=680,
        height=500,
        corner_radius=20,
        fg_color=WHITE,
        border_width=1,
        border_color=BORDER_COLOR
    )
    card.place(x=35, y=110)

    timer_label = ctk.CTkLabel(
        card,
        text="25:00",
        font=("Arial", 55, "bold"),
        text_color=PRIMARY_BROWN
    )
    timer_label.place(x=245, y=80)
    focus_text = ctk.CTkLabel(
        card,
        text="Focus Time",
        font=("Arial", 15),
        text_color=TEXT_GRAY
    )
    focus_text.place(x=295, y=150)
    def format_time(seconds):
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes:02d}:{secs:02d}"
    def update_timer():
        global time_left, timer_running
        if timer_running:
            if time_left > 0:
                time_left -= 1
                if timer_label is not None:
                    timer_label.configure(
                        text=format_time(time_left)
                    )
                app.after(1000, update_timer)
            else:
                timer_running = False
                from tkinter import messagebox
                messagebox.showinfo(
                    "Pomodoro Complete",
                    "Great job! Your 25-minute session is complete."
                )
    def start_timer():
        global timer_running
        if not timer_running:
            timer_running = True
            update_timer()

    def pause_timer():
        global timer_running
        timer_running = False
    def reset_timer():
        global time_left, timer_running
        timer_running = False
        time_left = 25 * 60
        if timer_label is not None:
            timer_label.configure(text="25:00")
    start_button = ctk.CTkButton(
        card,
        text="▶  Start",
        width=210,
        height=48,
        corner_radius=12,
        fg_color=PRIMARY_BROWN,
        hover_color=SIDEBAR_HOVER,
        text_color=WHITE,
        font=("Arial", 15, "bold"),
        command=start_timer
    )
    start_button.place(x=235, y=210)
    pause_button = ctk.CTkButton(
        card,
        text="Ⅱ  Pause",
        width=210,
        height=48,
        corner_radius=12,
        fg_color=LIGHT_CREAM,
        hover_color=BORDER_COLOR,
        text_color=DARK_BROWN,
        font=("Arial", 15, "bold"),
        command=pause_timer
    )
    pause_button.place(x=235, y=270)
    reset_button = ctk.CTkButton(
        card,
        text="↻  Reset",
        width=210,
        height=48,
        corner_radius=12,
        fg_color=LIGHT_CREAM,
        hover_color=BORDER_COLOR,
        text_color=DARK_BROWN,
        font=("Arial", 15, "bold"),
        command=reset_timer
    )
    reset_button.place(x=235, y=330)

    return page
# PROGRESS PAGE
def create_progress_page():
    page = create_page()
    title = ctk.CTkLabel(
        page,
        text="📊  Study Progress",
        font=("Arial", 28, "bold"),
        text_color=DARK_BROWN
    )
    title.place(x=35, y=30)
    subtitle = ctk.CTkLabel(
        page,
        text="Track your study progress and completed subjects.",
        font=("Arial", 13),
        text_color=TEXT_GRAY
    )
    subtitle.place(x=38, y=72)
    # Database
    conn = sqlite3.connect("FocusFlow.db")
    cursor = conn.cursor
    cursor.execute("SELECT COUNT(*) FROM Subjects")
    total = cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM Subjects
        WHERE status='Completed'
    """)
    completed = cursor.fetchone()[0]
    cursor.execute("""
        SELECT COUNT(*)
        FROM Subjects
        WHERE status!='Completed'
        OR status IS NULL
    """)
    pending = cursor.fetchone()[0]
    conn.close()
    percentage = 0
    if total > 0:
        percentage = int((completed / total) * 100)
    # Main progress card
    progress_card = ctk.CTkFrame(
        page,
        width=680,
        height=480,
        corner_radius=20,
        fg_color=WHITE,
        border_width=1,
        border_color=BORDER_COLOR
    )
    progress_card.place(x=35, y=110)
    percent_label = ctk.CTkLabel(
        progress_card,
        text=f"{percentage}%",
        font=("Arial", 55, "bold"),
        text_color=PRIMARY_BROWN
    )
    percent_label.place(x=275, y=45)
    progress_text = ctk.CTkLabel(
        progress_card,
        text="Overall Progress",
        font=("Arial", 16, "bold"),
        text_color=DARK_BROWN
    )
    progress_text.place(x=270, y=115)
    progress_bar = ctk.CTkProgressBar(
        progress_card,
        width=550,
        height=18,
        corner_radius=9,
        fg_color=LIGHT_CREAM,
        progress_color=PRIMARY_BROWN
    )
    progress_bar.place(x=65, y=165)

    progress_bar.set(percentage / 100)

    # Statistics
    def progress_stat(x, title_text, value_text):

        box = ctk.CTkFrame(
            progress_card,
            width=175,
            height=115,
            corner_radius=13,
            fg_color=LIGHT_CREAM
        )
        box.place(x=x, y=225)

        value = ctk.CTkLabel(
            box,
            text=value_text,
            font=("Arial", 27, "bold"),
            text_color=PRIMARY_BROWN
        )
        value.place(x=65, y=20)

        label = ctk.CTkLabel(
            box,
            text=title_text,
            font=("Arial", 12, "bold"),
            text_color=DARK_BROWN
        )
        label.place(x=48, y=65)
    progress_stat(45, "Total Subjects", str(total))
    progress_stat(250, "Completed", str(completed))
    progress_stat(455, "Pending", str(pending))

    message = ctk.CTkLabel(
        progress_card,
        text=(
            "Keep going! Every completed subject brings "
            "you one step closer to your goal. ♥"
        ),
        font=("Arial", 13),
        text_color=TEXT_GRAY
    )
    message.place(x=145, y=390)
    return page
# PAGE FACTORIES
page_factories = {
    "dashboard": create_dashboard_page,
    "add": create_add_subject_page,
    "view": create_view_subjects_page,
    "pomodoro": create_pomodoro_page,
    "progress": create_progress_page
}
# SHOW PAGE
def show_page(page_name):
    global current_page
    global current_page_name

    # Remove old page only
    if current_page is not None:
        current_page.destroy()
        current_page = None
    # Create fresh page every time
    # This makes database changes immediately visible.
    new_page = page_factories[page_name]()
    current_page = new_page
    current_page_name = page_name

    set_active_button(
        {
            "dashboard": "Dashboard",
            "add": "Add Subject",
            "view": "View Subjects",
            "pomodoro": "Pomodoro Timer",
            "progress": "Progress"
        }[page_name]
    )
    # Slide down animation
    new_page.place(x=0, y=-650)
    animate_page(new_page, -650)
# PAGE ANIMATION
def animate_page(page, y):
    if y < 0:
        y += 40
        if y > 0:
            y = 0
        page.place(x=0, y=y)
        app.after(
            10,
            lambda: animate_page(page, y)
        )
    else:
        page.place(x=0, y=0)
# LOGOUT
def logout():
    from tkinter import messagebox
    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )
    if answer:
        app.destroy()
        subprocess.Popen(
            [sys.executable, "login.py"]
        )
# SIDEBAR
create_sidebar_button(
    "Dashboard",
    "⌂",
    155,
    lambda: show_page("dashboard")
)
create_sidebar_button(
    "Add Subject",
    "＋",
    215,
    lambda: show_page("add")
)
create_sidebar_button(
    "View Subjects",
    "📚",
    275,
    lambda: show_page("view")
)
create_sidebar_button(
    "Pomodoro Timer",
    "⏱",
    335,
    lambda: show_page("pomodoro")
)
create_sidebar_button(
    "Progress",
    "▥",
    395,
    lambda: show_page("progress")
)
# Separator
separator = ctk.CTkFrame(
    sidebar,
    width=205,
    height=1,
    fg_color="#BCA18B"
)
separator.place(x=22, y=475)
create_sidebar_button(
    "Logout",
    "↪",
    500,
    logout
)
# START DASHBOARD
show_page("dashboard")
app.mainloop()
