import json


# ------------------ Load Data ------------------
students = []

try:
    with open('students.json','r') as f:
        students = json.load(f)
except FileNotFoundError:
    students = []


# ------------------ Save Data ------------------
def save_data():
    with open('students.json','w') as f:
        json.dump(students,f,indent=4)


# ------------------ Add Student ------------------
def add_student():
    name = input("Enter student's name: ")
    roll = int(input("Enter student's roll number: "))
    marks = int(input("Enter student's marks: "))

    student = {
        'name': name,
        'roll': roll,
        'marks': marks
    }

    students.append(student)
    save_data()
    print(f"\033[92m✅ Student {name} (Roll: {roll}) added successfully!\033[0m")


# ------------------ View Students ------------------
def view_students():
    if len(students) == 0:
        print("\033[93m⚠️ No students found!\033[0m")
        return
    
    print("\n\033[94m--- Student List ---\033[0m")
    for i,student in enumerate(students,start=1):
        print(f"{i}. Name: {student['name']}, Roll no.: {student['roll']}, Marks: {student['marks']}")


# ------------------ Update Marks ------------------
def update_marks():
    roll = int(input("Enter roll no. to update marks: "))
    found = False

    for student in students:
        if student['roll'] == roll:
            new_marks = int(input("Enter new marks: "))
            student['marks'] = new_marks
            save_data()
            print(f"\033[92m✅ Marks of {student['name']} (Roll: {roll}) updated successfully!\033[0m")
            found = True
            break

    if not found:
         print("\033[91m⚠️ Student not found!\033[0m")


# ------------------ Delete Student ------------------
def delete_student():
    roll = int(input("Enter roll no. to delete: "))
    found = False
    
    for student in students:
        if student['roll'] == roll:
            students.remove(student)
            save_data()
            print(f"\033[92m✅ Student {student['name']} (Roll: {roll}) deleted successfully!\033[0m")
            found = True
            break

    if not found:
         print("\033[91m⚠️ Student not found!\033[0m")


# ------------------ Menu ------------------
def show_menu():
    print("\n\033[96m===== Student Management System =====\033[0m")
    print('1. Add Student')
    print('2. View Students')
    print('3. Update Marks')
    print('4. Delete Student')
    print('5. Exit')


# ------------------ Main Program ------------------
while True:
    show_menu()
    choice = int(input('Enter you choice: '))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        update_marks()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("\033[92m👋 Thank you for using the Student Management System!\033[0m")
        break
    else:
        print("\033[91m⚠️ Invalid choice! Please enter 1-5.\033[0m")
