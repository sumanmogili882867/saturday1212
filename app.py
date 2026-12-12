
students = [100000]

def add_student(name, marks):
    students.append({
        "name": name,
        "marks": marks
    })
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found")
        return

    for student in students:
        print(f"Name: {student['name']}, Marks: {student['marks']}")

