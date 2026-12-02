# Student class: stores details of ONE student
class Student:
    def __init__(self, name, grade, roll_no):
        self.name = name
        self.grade = grade
        self.roll_no = roll_no

    def display_info(self):
        print("Name:", self.name)
        print("Grade:", self.grade)
        print("Roll No:", self.roll_no)


# StudentManagementSystem class: keeps MANY Student objects in a list
class StudentManagementSystem:
    def __init__(self):
        self.students_list = []

    # Make a Student object and add it to the list
    def add_student(self, name, grade, roll_no):
        new_student = Student(name, grade, roll_no)
        self.students_list.append(new_student)
        print("Student added.")

    # Show all students
    def display_students(self):
        if len(self.students_list) == 0:
            print("No students found.")
        else:
            for student in self.students_list:
                student.display_info()
                print("--------------------")

    # Search by roll number. None means "nothing found".
    def find_student(self, roll_no):
        found = None
        for student in self.students_list:
            if student.roll_no == roll_no:
                found = student
        return found

    # Menu loop: keeps running until the user chooses Exit
    def run(self):
        running = True
        while running == True:
            print()
            print("1. Add Student")
            print("2. Display Students")
            print("3. Find Student")
            print("4. Exit")
            choice = int(input("Enter your choice: "))

            if choice == 1:
                name = input("Enter student name: ")
                grade = input("Enter student grade: ")
                roll_no = int(input("Enter student roll number: "))
                self.add_student(name, grade, roll_no)

            elif choice == 2:
                self.display_students()

            elif choice == 3:
                roll_no = int(input("Enter student roll number to find: "))
                student = self.find_student(roll_no)
                if student == None:
                    print("Student not found.")
                else:
                    student.display_info()

            elif choice == 4:
                print("Exiting the system.")
                running = False

            else:
                print("Invalid choice.")


# Start the program
system = StudentManagementSystem()
system.run()