import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            secret_note TEXT
        )
    ''')
    try:
        cursor.execute("INSERT INTO users (username, password, secret_note) VALUES ('admin', 'Admin@123', 'Top Secret Key: 98765')")
        cursor.execute("INSERT INTO users (username, password, secret_note) VALUES ('john', 'john2026', 'Personal Note: Hello World')")
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login-vulnerable', methods=['POST'])
def login_vulnerable():
    username = request.form['username']
    password = request.form['password']

    # VULNERABLE: Direct string concatenation (SQL Injection Prone)
    query = f"SELECT username, secret_note FROM users WHERE username = '{username}' AND password = '{password}'"

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        if result:
            return render_template('index.html', vul_status="Success", vul_msg=f"Bypassed! Data Retrieved: {result}", query=query)
        else:
            return render_template('index.html', vul_status="Failed", vul_msg="Invalid Credentials", query=query)
    except Exception as e:
        conn.close()
        return render_template('index.html', vul_status="Error", vul_msg=str(e), query=query)

@app.route('/login-secure', methods=['POST'])
def login_secure():
    username = request.form['username']
    password = request.form['password']

    # SECURE: Parameterized Queries (SQL Injection Protected)
    query = "SELECT username, secret_note FROM users WHERE username = ? AND password = ?"

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (username, password))
    result = cursor.fetchall()
    conn.close()

    if result:
        return render_template('index.html', sec_status="Success", sec_msg=f"Logged in safely: {result}", query=query)
    else:
        return render_template('index.html', sec_status="Failed", sec_msg="Invalid Credentials", query=query)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
