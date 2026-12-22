import csv

def main():
    student = get_student()
    save_student(student)
    print("student registered succesfully.")

def get_name():
    while True:
        name = input("Enter name: ").strip().title()

        if name:
            return name
        else:
            print("name cannot be empty.")

def get_branch():
    while True:
        branch = input("Enter branch: ").strip().upper()

        if branch:
            return branch
        else:
            print("branch cannot be empty.")

def get_marks():
    while True:
        try:
            marks = int(input("Enter marks: "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Enter valid marks.")
        except ValueError:
            print("Enter valid marks.")


def get_student():
    student = {
        "name": get_name(),
        "branch": get_branch(),
        "marks": get_marks()
    }
    return student


def save_student(student):
    with open("student.csv", "a", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["name", "branch", "marks"]
        )
        if file.tell() == 0:
            writer.writeheader()
            
        writer.writerow(student)


if __name__ == "__main__":
    main()