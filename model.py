import sqlite3

def get_connection():
    return sqlite3.connect("diesel.db")

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diesel (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            vehicle TEXT,
            litres REAL,
            amount REAL
        )
    """)
    conn.commit()
    conn.close()

init_db()

def add_diesel(barge, date, diesel):
    conn = sqlite3.connect("diesel.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS diesel (id INTEGER PRIMARY KEY AUTOINCREMENT, barge TEXT, date TEXT, diesel REAL)")
    cursor.execute("INSERT INTO diesel (barge, date, diesel) VALUES (?,?,?)", (barge, date, diesel))
    conn.commit()
    conn.close()

def get_all_diesel():
    conn = sqlite3.connect("diesel.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM diesel")
    rows = cursor.fetchall()
    conn.close()
    return rows

# NAYA - Edit ke liye
def update_diesel(id, barge, date, diesel):
    conn = sqlite3.connect("diesel.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE diesel SET barge=?, date=?, diesel=? WHERE id=?", (barge, date, diesel, id))
    conn.commit()
    conn.close()

# NAYA - Delete ke liye
def delete_diesel(id):
    conn = sqlite3.connect("diesel.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM diesel WHERE id=?", (id,))
    conn.commit()
    conn.close()
