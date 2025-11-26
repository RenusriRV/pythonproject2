#Student Record Management System 
#Using: dictionary,list,set,tuple
student={}
student_ids=set()
courses=("CSE","CSD","IT","ML","DS","EEE","ECE")
def add_student():
    sid = input("Enter Student ID: ")
    if sid in student_ids:
        print("Student ID already exists!")
        return
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    print("\nAvailable Courses:")
    for i, c in enumerate(courses, 1):
        print(f"{i}. {c}")
    choice = int(input("Choose a course number: "))
    if 1 <= choice <= len(courses):
        course = courses[choice - 1]
    else:
        print("Invalid course selection! Defaulting to CSE")
        course = "CSE"
    student[sid] = {
        "name": name,
        "age": age,
        "course": course
    }
    student_ids.add(sid)
    print("\nStudent added successfully!")


def view_student():
    if not student:
        print("No students available")
        return
    print("\n---Student Records---")
    for sid,details in student.items():
        print(f"ID:{sid}->{details}")

def search_student():
    sid=input("Enter Student ID to search:")
    if sid in student:
        print(f"Student Found: {student[sid]}")
    else:
        print("Student not found")

def delete_student():
    sid=input("Enter student Id to delete: ")
    if sid in student:
        del student[sid]
        student_ids.remove(sid)
        print("student deleted successfully")
    else:
        print("student not found")

while True:
    print("\n---- Student Record Management System----")
    print("1.Add Student")
    print("2.View all students")
    print("3.search student")
    print("4.Delete Student")
    print("5.Exit")
    choice=input("Enter your choice: ")

    if choice=="1":
        add_student()
    elif choice=="2":
        view_student()
    elif choice=="3":
        search_student()
    elif choice=="4":
        delete_student()
    elif choice=="5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!Try again")



    