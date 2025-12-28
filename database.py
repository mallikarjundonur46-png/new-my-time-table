import sqlite3

# Create connection (SQLite auto-creates DB file)
conn = sqlite3.connect("user.db", check_same_thread=False)
cursor = conn.cursor()

# ================= USERS TABLE =================
def create_users_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()

def verify_or_create_user(username):
    """
    Automatically registers the user if not exists.
    Returns True if user exists or created.
    """
    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    if row:
        return True
    else:
        # Auto-register
        cursor.execute("INSERT INTO users (username) VALUES (?)", (username,))
        conn.commit()
        return True

# ================= TIMETABLE TABLE =================
def create_timetable_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            day TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            subject TEXT NOT NULL
        )
    """)
    conn.commit()

def clear_day_timetable(username, day):
    cursor.execute(
        "DELETE FROM timetable WHERE username=? AND day=?",
        (username, day)
    )
    conn.commit()

def add_timetable_entry(username, day, start_time, end_time, subject):
    cursor.execute("""
        INSERT INTO timetable (username, day, start_time, end_time, subject)
        VALUES (?, ?, ?, ?, ?)
    """, (username, day, start_time, end_time, subject))
    conn.commit()

def get_user_timetable(username):
    cursor.execute("""
        SELECT day, start_time, end_time, subject
        FROM timetable
        WHERE username=?
        ORDER BY start_time
    """, (username,))
    
    rows = cursor.fetchall()
    timetable = {}

    for day, start, end, subject in rows:
        if day not in timetable:
            timetable[day] = []
        timetable[day].append({
            "start": start,
            "end": end,
            "subject": subject
        })

    return timetable