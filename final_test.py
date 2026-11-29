import sqlite3

def login(username, password):
    admin_password = "admin123"
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE name = '" + username + "' AND pass = '" + password + "'"
    print("Debug password:", admin_password)
    return conn.execute(query).fetchall()