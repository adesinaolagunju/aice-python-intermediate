
# Function 1: Determine a student's grade
def get_grade(score):
    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 45:
        return "D"
    if score >= 40:
        return "E"
    return "F"


# Function 2: Get a remark based on the grade
def get_remark(grade):
    if grade == "A":
        return "Excellent performance!"
    if grade == "B":
        return "Very good performance!"
    if grade == "C":
        return "Good performance!"
    if grade == "D":
        return "Fair performance."
    if grade == "E":
        return "Pass. Keep improving!"
    return "Needs improvement. Try again!"


# Function 3: Print a student's result
def print_result(student):
    grade = get_grade(student["score"])
    remark = get_remark(grade)

    print(f"Student: {student['name']}")
    print(f"Score: {student['score']}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print("-" * 35)


# List of students in the cohort
cohort_students = [
    {"name": "Adesina", "score": 85},
    {"name": "Samuel", "score": 72},
    {"name": "Israel", "score": 58},
    {"name": "Goodnews", "score": 43},
]

# Loop through the cohort and print each student's result
for student in cohort_students:
    print_result(student)
