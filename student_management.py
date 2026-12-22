def main():

    students = []
    while True:
    
     print("\n=====STUDENT MANAGEMENT SYSTEM=====")
     print("1. add student")
     print("2. display all student")
     print("3. search student")
     print("4. Display topper")
     print("5. Exit ")

     choice = int(input("Enter your choice : "))
     
     if choice == 1:
        add_students(students)
     elif choice == 2:
        display_students(students)
     elif choice == 3:
        search_students(students)
     elif choice == 4:
        display_topper(students)
     elif choice == 5:
        print("good bye!")
        break
     else:
        print("Invalid choice.")
        


def add_students(students):
   name = input("Enter your name : ").strip().title()
   branch = input("Enter your branch : ")
   marks = int(input("Enter your marks : "))

   student = {
      "name" : name,
      "branch" : branch,
      "marks" : marks
   }
   students.append(student)
   print("student added sucessfully.")

def display_students(students):

   if not students:
        print("NO students found")
   else:
      for student in students:
          print(f"Name : {student['name']}")
          print(f"Branch : {student['branch']}")
          print(f"marks : {student['marks']}")     

def search_students(students):

   name = input("Enter student's name : ").strip()

   for student in students:
      if student["name"].lower() == name.lower():
          print(f"name : {student['name']}",f"Branch : {student['branch']}", f"Marks : {student['marks']}", sep='\n') 
          return
      
   print("Student not found.")

def display_topper(students):

    if not students:
       print("NO student found.")
    else:
       topper = students[0]
       for student in students:
          if student["marks"] > topper["marks"]:
             topper = student
       print(f"Name : {topper['name']}")
       print(f"Branch : {topper['branch']}")
       print(f"marks : {topper['marks']}")
             

main()

        

