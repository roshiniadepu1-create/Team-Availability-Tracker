from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__, template_folder='template')

# DATABASE SETUP
def init_db():
    conn = sqlite3.connect('team.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            available INTEGER
        )
    ''')

    cursor.execute("SELECT * FROM team")

    if len(cursor.fetchall()) == 0:
        members = [
            ('Srinija', 1),
            ('Rahul', 0),
            ('Priya', 1),
            ('Kiran', 0)
        ]
        cursor.executemany(
            "INSERT INTO team(name, available) VALUES (?, ?)",
            members
        )

    conn.commit()
    conn.close()

init_db()

# HOME PAGE
@app.route('/')
def home():
    conn = sqlite3.connect('team.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM team")
    members = cursor.fetchall()
    conn.close()
    return render_template('index.html', members=members)

# TOGGLE AVAILABILITY
@app.route('/toggle/<int:id>')
def toggle(id):
    conn = sqlite3.connect('team.db')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT available FROM team WHERE id=?",
        (id,)
    )
    current = cursor.fetchone()[0]
    new_value = 0 if current == 1 else 1
    cursor.execute(
        "UPDATE team SET available=? WHERE id=?",
        (new_value, id)
    )
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)