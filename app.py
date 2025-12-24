from flask import Flask, render_template, request, redirect, url_for, session, flash

import mysql.connector

app = Flask(__name__)
app.secret_key = "eduresult_secret_key"

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Neha@2005",
    database="eduresult_db"
)
cursor = db.cursor()
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin12"

# Home Page
@app.route('/')
def index():
    return render_template('index.html')
#Login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Hardcoded admin credentials (change as needed)
        if username == 'admin' and password == 'admin123':
            session['admin_logged_in'] = True
            return redirect(url_for('admin'))
        else:
            flash('Invalid username or password', 'danger')
            return redirect(url_for('login'))

    return render_template('login.html')


# Admin Dashboard
@app.route('/admin')
def admin():
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    cursor.execute("SELECT roll_no, name, branch, semester FROM students")
    students = cursor.fetchall()
    return render_template('admin.html', students=students)


# Add Student
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':
        roll = request.form['roll']
        name = request.form['name']
        branch = request.form['branch']
        semester = request.form['semester']

        cursor.execute(
            "INSERT INTO students (roll_no, name, branch, semester) VALUES (%s, %s, %s, %s)",
            (roll, name, branch, semester)
        )
        db.commit()
        return redirect(url_for('admin'))

    return render_template('add_student.html')

# Delete student
@app.route('/delete_student/<roll>')
def delete_student(roll):
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    cursor.execute("DELETE FROM results WHERE roll_no = %s", (roll,))
    cursor.execute("DELETE FROM students WHERE roll_no = %s", (roll,))
    db.commit()

    return redirect(url_for('admin'))

 # Edit Student
@app.route('/edit_student/<roll>', methods=['GET', 'POST'])
def edit_student(roll):
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':
        name = request.form['name']
        branch = request.form['branch']
        semester = request.form['semester']

        cursor.execute("""
            UPDATE students 
            SET name=%s, branch=%s, semester=%s 
            WHERE roll_no=%s
        """, (name, branch, semester, roll))

        db.commit()
        return redirect(url_for('admin'))

    cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll,))
    student = cursor.fetchone()

    return render_template('edit_student.html', student=student)

# Add Result
@app.route('/add_result', methods=['GET', 'POST'])
def add_result():
    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':
        roll = request.form['roll']
        subject = request.form['subject']
        marks = request.form['marks']

        cursor.execute(
            "INSERT INTO results (roll_no, subject, marks) VALUES (%s, %s, %s)",
            (roll, subject, marks)
        )
        db.commit()
        return redirect(url_for('admin'))

    return render_template('add_result.html')

# View Result
@app.route('/view_result', methods=['POST'])
def view_result():
    roll = request.form['roll']

    cursor.execute(
        "SELECT roll_no, name, branch, semester FROM students WHERE roll_no = %s",
        (roll,)
    )
    student = cursor.fetchone()

    cursor.execute(
        "SELECT * FROM results WHERE roll_no = %s",
        (roll,)
    )
    results = cursor.fetchall()

    return render_template('view_result.html', student=student, results=results)

@app.route('/logout')
def logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)

