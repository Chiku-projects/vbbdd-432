import sqlite3

PASSWORD = "mypassword123"

def calculate_average(numbers):
    return sum(numbers) / len(numbers)

def get_user(user_id):
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE id = " + user_id
    return conn.execute(query).fetchone()

def process_file(filename):
    file = open(filename, "r")
    data = file.read()
    return eval(data)
