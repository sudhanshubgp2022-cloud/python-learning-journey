import csv

def main():
    students = load_students()
    
    while True:
        print("======================================")
        print("     STUDENT MANAGEMENT SYSTEM V3     ")
        print("======================================")

        print("1. Add student")
        print("2. Display All students")
        print("3. Search student")
        print("4. Display Topper")
        print("5. Exit")

        choice = get_choice()
        if choice == 1:
            add_students(students)
        elif choice == 2:
           display_student(students)
        elif choice == 3:
            print(search_student(students))
        elif choice == 4:
            print(display_topper(students))
        elif choice == 5:
            print("Thank You.")
            break


def load_students():
    students = []
    
    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            for student in reader:
                student["marks"] = int(student["marks"])
                students.append(student)
            return students
    except FileNotFoundError:
            return students


def get_name():
     while True:
        name = input("Enter your name: ").strip()
        if name:
            return name.title()
        else:
            print("Enter a valid name.")

def get_branch():
    while True:
        branch = input("Enter your branch: ").strip()
        if branch:
            return branch.upper()
        else:
            print("Enter a valid branch")

def get_marks():
    while True:
        try:
            marks = int(input("Enter your marks: "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Enter valid marks.")
        except ValueError:
            print("Enter valid marks.")

def get_choice():
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 1 <= choice <= 5:
                return choice
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid choice.")

def get_student():
    student = {
        "name": get_name(),
        "branch": get_branch(),
        "marks": get_marks()
    }
    return student

def save_student(student):
    with open("students.csv", "a", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["name", "branch", "marks"]
        )
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow(student)

def add_students(students):
    student = get_student()
    save_student(student)
    students.append(student)
    print("student added succesfully.")

def display_student(students):
    if students:
        print("====== STUDENT RECORDS ======")
        count = 0
        total_marks = 0
        for student in students:
            count += 1
            status = "PASS" if student["marks"] >= 60 else "FAIL"    
            print(f"{count}. {student['name']} | {student['branch']} | {student['marks']} | {status}")  
            total_marks += student["marks"]      
        print(f"Total students: {len(students)}")
        print(f"Average marks: {total_marks / len(students):.2f}")
    else:
        print("No students found.")

def search_student(students):
    if students:
        while True:
            name = input("Enter student name: ").strip()
            if name:
                for student in students:
                    if student['name'].lower() == name.lower():
                        return (f"{student}")
                return("student not found")
            else:
                print("Enter a valid name.")
    else:
        return("Student list is empty")


def display_topper(students):
    
    if students:
        topper = students[0]
        for student in students:
            if topper["marks"] < student["marks"]:
                topper = student
        return(f"{topper}")
    else:
        return("List is empty.")
       
            

if __name__ == "__main__":
    main()
            


    

        