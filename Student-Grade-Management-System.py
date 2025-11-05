# Student Grade Management System
# This application allows users to manage student grades by adding, updating, deleting, and viewing grades.
student_grades = {}

# Add a new student and their grade
def add_student(name, grade):
    student_grades[name] = grade
    # name = grade
    print(f"Student name {name} with grade {grade} has been added.")
    # studdent name xyz with grade 100 has been added.

 # Update an existing student's grade
def update_student(name, grade):
    if name in student_grades:
        student_grades[name] = grade
        print(f"student {name} with grade are updated to {grade}.")

    else:
        print(f"student {name} is not found.")

# Delete a student from the system
def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"student {name} has been successfully deleted.")
    else:
        print(f"student {name} is not found in this list.")


# View all students and their grades
def display_all_students():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"name : {name} / grade : {grade}")
    else:
        print("No students found / added.")


# Main program loop
def main():
    while True:
        print("\n--- Student Grade Management System ---")
        print("1. Add student")
        print("2. Update student")
        print("3. Delete student")
        print("4. View all students")
        print("5. Exit")

        chose= int(input("choose an option (1-5) = "))
        if chose == 1:
            name = input("Enter student name =")
            grade = int(input("Enter student grade = "))
            add_student(name, grade)

        elif chose == 2:
            name = input("Enter student name to update = ")
            grade = int(input("Enter a new grade = " ))
            update_student(name, grade)

        elif chose == 3:
            name = input("Enter student name to delete = ")
            delete_student(name)

        elif chose == 4:
            display_all_students()
        
        elif chose == 5:
            print("Exiting the student grade management system... Goodbye! ")
            break
        else:
            print("Invalid option .. please try again.")
main()
