import sqlite3

conn = sqlite3.connect("assistant.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, task TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, note TEXT)")
conn.commit()

def add_task(task):
    cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    return "Task added"

def get_tasks():
    cursor.execute("SELECT task FROM tasks")
    return cursor.fetchall()

def add_note(note):
    cursor.execute("INSERT INTO notes (note) VALUES (?)", (note,))
    conn.commit()
    return "Note saved"