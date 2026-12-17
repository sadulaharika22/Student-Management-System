students = [
    {
        "id": 101,
        "name": "Ravi",
        "age": 21,
        "course": "Python",
        "marks": 85,
        "attendance": 90
    },
    {
        "id": 102,
        "name": "Priya",
        "age": 22,
        "course": "C#",
        "marks": 92,
        "attendance": 95
    }
]
teacher_username = "teacher"
teacher_password = "demo_password"
#Unique student id functions
def check_student_id(student_id):
    for i in students:
        if i["id"] == student_id:
            return False
    return True


def get_unique_id():
    while True:
        try:
            student_id = int(input("Enter student ID: "))
            if student_id <=0:
                print("Student ID must be a positive number.")
                continue
            if check_student_id(student_id):
                return student_id
            else:
                print("ID already exists. Try again.")

        except ValueError:
            print("Please enter a valid numeric ID.")
#now add student
def add_student():
    student_id = get_unique_id()

    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Name cannot be empty!")

    while True:
        try:
            age = int(input("Enter age: "))
            if 5 <= age <= 100:
                break
            print("Age must be between 5 and 100!")
        except ValueError:
            print("Please enter a valid age.")

    while True:
        course = input("Enter course: ").strip()
        if course:
            break
        print("Course cannot be empty!")

    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                break
            print("Marks must be between 0 and 100!")
        except ValueError:
            print("Please enter valid marks.")

    while True:
        try:
            attendance = int(input("Enter attendance (0-100): "))
            if 0 <= attendance <= 100:
                break
            print("Attendance must be between 0 and 100!")
        except ValueError:
            print("Please enter valid attendance.")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    print("Student added successfully!")
# display students
def display_students():
    if not students:
        print("No students found.")
        return

    for i in students:
        print("Student ID:", i["id"])
        print("Name:", i["name"])
        print("Age:", i["age"])
        print("Course:", i["course"])
        print("Marks:", i["marks"])
        print("Attendance:", i["attendance"])
        print("------------------------")
# set student password
def set_student_password():
    try:
        student_id = int(input("Enter your Student ID: "))
    except ValueError:
        print("Please enter a valid Student ID.")
        return

    for student in students:
        if student["id"] == student_id:

            password = input("Create your password: ")
            confirm_password = input("Confirm your password: ")

            if password == confirm_password and password:
                student["password"] = password
                print("Password created successfully!")
            else:
                print("Passwords do not match or are empty.")

            return

    print("Student ID not found.")
# search student
def search_student():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")
        return

    found = False

    for i in students:
        if i["id"] == student_id:
            print("Student found!")
            print("Student ID:", i["id"])
            print("Name:", i["name"])
            print("Age:", i["age"])
            print("Course:", i["course"])
            print("Marks:", i["marks"])
            print("Attendance:", i["attendance"])
            found = True
            break

    if not found:
        print("Student not found.")
# update student details
def update_student():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")
        return

    found = False

    for i in students:
        if i["id"] == student_id:
            found = True

            print("1. Update name")
            print("2. Update age")
            print("3. Update course")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid choice!")
                return

            if choice == 1:
                new_name = input("Enter new name: ").strip()
                if new_name:
                    i["name"] = new_name
                    print("Name updated successfully!")
                else:
                    print("Name cannot be empty.")

            elif choice == 2:
                try:
                    new_age = int(input("Enter new age: "))
                    if new_age > 0:
                        i["age"] = new_age
                        print("Age updated successfully!")
                    else:
                        print("Age must be greater than zero.")
                except ValueError:
                    print("Please enter a valid age.")

            elif choice == 3:
                new_course = input("Enter new course: ").strip()
                if new_course:
                    i["course"] = new_course
                    print("Course updated successfully!")
                else:
                    print("Course cannot be empty.")
                

            else:
                print("Invalid choice!")

            break

    if not found:
        print("Student not found.")    
# updates marks by teacher independently      
def update_marks():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    for i in students:
        if i["id"] == student_id:
            while True:
                try:
                    marks = int(input("Enter new marks (0-100): "))

                    if 0 <= marks <= 100:
                        i["marks"] = marks
                        print("Marks updated successfully!")
                        return
                    else:
                        print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Please enter valid marks.")

    print("Student not found.")    
# delete student
def delete_student():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")
        return

    found = False

    for i in students:
        if i["id"] == student_id:
            print("Student found:", i["name"])

            confirm = input(
                "Are you sure you want to delete? (yes/no): "
            ).lower()

            if confirm == "yes":
                students.remove(i)
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled.")

            found = True
            break

    if not found:
        print("Student not found.")                 
# grade calculation 
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"   
# calculate all grades
def calculate_all_grades():
    if not students:
        print("No students found.")
        return

    for i in students:
        grade = calculate_grade(i["marks"])
        print(
            "Name:", i["name"],
            "| Marks:", i["marks"],
            "| Grade:", grade
        )
#update attendance
def update_attendance():
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Invalid input! Please enter a numeric ID.")
        return

    found = False

    for i in students:
        if i["id"] == student_id:
            found = True

            while True:
                try:
                    new_attendance = int(
                        input("Enter new attendance (0-100): ")
                    )

                    if 0 <= new_attendance <= 100:
                        i["attendance"] = new_attendance
                        print("Attendance updated successfully!")
                        break
                    else:
                        print("Attendance must be between 0 and 100.")

                except ValueError:
                    print("Please enter a valid number.")

            break

    if not found:
        print("Student not found.")
#teacher login
def login():
    print("\n===== LOGIN =====")
    print("1. Teacher Login")
    print("2. Student Login")

    choice = input("Enter your choice: ")

    if choice == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == teacher_username and password == teacher_password:
            print("Teacher login successful!")
            return "teacher"
        else:
            print("Invalid username or password.")
            return None

    elif choice == "2":
        try:
            student_id = int(input("Enter Student ID: "))
        except ValueError:
            print("Please enter a valid numeric ID.")
            return None

        for student in students:
            if student["id"] == student_id:

                if "password" not in student:
                    print("First-time login!")
                    password = input("Create your password: ")
                    confirm = input("Confirm your password: ")

                    if not password.strip():
                        print("Password cannot be empty.")
                        return None

                    if password != confirm:
                        print("Passwords do not match.")
                        return None

                    student["password"] = password
                    print("Password created successfully!")

                else:
                    password = input("Enter your password: ")

                    if student["password"] != password:
                        print("Incorrect password.")
                        return None

                print("Student login successful!")
                return student

        print("Student ID not found.")
        return None

    else:
        print("Invalid choice!")
        return None        
# teacher menu to connect all functions together
def teacher_menu():
    while True:
        print("\n===== TEACHER MENU =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student Details")
        print("5. Update Marks")
        print("6. Update Attendance")
        print("7. Delete Student")
        print("8. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            update_marks()
        elif choice == "6":
            update_attendance()
        elif choice == "7":
            delete_student()
        elif choice == "8":
            print("Teacher logged out successfully!")
            return
        else:
            print("Invalid choice!")
#student menu
def student_menu(student):
    while True:
        print("\n===== STUDENT MENU =====")
        print("1. View My Profile")
        print("2. View My Marks and Grade")
        print("3. View My Attendance")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Student ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])

        elif choice == "2":
            grade = calculate_grade(student["marks"])
            print("Marks:", student["marks"])
            print("Grade:", grade)

        elif choice == "3":
            print("Attendance:", student["attendance"], "%")

        elif choice == "4":
            print("Student logged out successfully!")
            return

        else:
            print("Invalid choice!")            
#MAIN MENU to select teacher or students loggin
def main():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Login")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        role = login()

        if role == "teacher":
            teacher_menu()
            return

        elif role is not None:
            student_menu(role)
            return
        else:
            print("Login failed. Application closed")    

    elif choice == "2":
        print("Thank you for using Student Management System!")

    else:
        print("Invalid choice!")


main()