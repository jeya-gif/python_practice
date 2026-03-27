import sqlite3

def add_user(name, age):
    conn = sqlite3.connect('users_db.db')
    print("Connected to SQLite database.")
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS users (name TEXT, age INTEGER)')
    cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', (name, age))
    conn.commit()
    print(f"Added user: {name}, Age: {age}")
    conn.close()

def get_users():
    conn = sqlite3.connect('users_db.db')
    print("Connected to SQLite database.")
    cursor = conn.cursor()
    cursor.execute('SELECT name, age FROM users')
    users = cursor.fetchall()
    print("Users in database:")
    for user in users:
        print(f"Name: {user[0]}, Age: {user[1]}")
    conn.close()

if __name__ == "__main__":
    get_users()
