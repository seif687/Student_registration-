from pywebio.input import *
from pywebio.output import *

# Save directly to Downloads
file_path = "/storage/emulated/0/Download/students.txt"

def main():
    # Step 1: Register new student
    student = input_group("Student Registration", [
        input("Name:", name="name", type=TEXT, required=True),
        input("Age:", name="age", type=NUMBER, required=True),
        input("Email:", name="email", type=TEXT, required=True),
    ])

    # Step 2: Save student into file
    with open(file_path, "a") as f:
        f.write(f"{student['name']},{student['age']},{student['email']}\n")

    put_success("Student saved successfully!")

    # Step 3: Read all students
    students = []
    with open(file_path, "r") as f:
        for line in f:
            name, age, email = line.strip().split(",")
            students.append([name, int(age), email])  # age as number for sorting

    # Step 4: Sort students by name (you can change to 'age')
    students.sort(key=lambda x: x[0])  # sort by name
    # students.sort(key=lambda x: x[1])  # sort by age instead

    # Step 5: Show table with count
    put_text(f"📋 Total Students Registered: {len(students)}")
    put_table([
        ["Name", "Age", "Email"],   # headers
        *students
    ])

# Run the app
if __name__ == "__main__":
    main()