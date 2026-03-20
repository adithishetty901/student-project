from flask import Flask, render_template, request, redirect
import mysql.connector
import time

app = Flask(__name__)

db_config = {
    "host": "localhost",
    "user": "appuser",
    "password": "1234",
    "database": "student_db"
}

# Retry DB connection (important for deployment)
def get_connection():
    while True:
        try:
            conn = mysql.connector.connect(**db_config)
            return conn
        except:
            print("MySQL not ready... retrying")
            time.sleep(5)

def init_db():
    # Create DB if not exists
    conn = mysql.connector.connect(
        host="localhost",
        user="appuser",
        password="1234"
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
    conn.commit()
    conn.close()

    # Create table
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            course VARCHAR(100)
        )
    """)
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)",
        (name, email, course)
    )
    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)