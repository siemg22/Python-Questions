def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]
    except KeyError:
        return "Student not found in the system"


grades = {"Abel": "A", "Hana": "B"}
print(get_grade(grades, "Abel"))
print(get_grade(grades, "Mark"))
