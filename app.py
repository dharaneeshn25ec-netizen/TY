from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory student storage
students = []
student_id_counter = 1

@app.route('/')
def index():
    return render_template('index.html', students=students)

@app.route('/add', methods=['POST'])
def add_student():
    global student_id_counter
    name = request.form.get('name')
    age = request.form.get('age')
    
    if name and age:
        try:
            student = {
                'id': student_id_counter,
                'name': name,
                'age': int(age)
            }
            students.append(student)
            student_id_counter += 1
        except ValueError:
            pass
    
    return redirect(url_for('index'))

@app.route('/update/<int:student_id>', methods=['POST'])
def update_student(student_id):
    name = request.form.get('name')
    age = request.form.get('age')
    
    for student in students:
        if student['id'] == student_id:
            student['name'] = name
            student['age'] = int(age)
            break
    
    return redirect(url_for('index'))

@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    global students
    students = [s for s in students if s['id'] != student_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
