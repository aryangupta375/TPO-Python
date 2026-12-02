# Employee class: stores details of ONE employee
class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


# EmployeeManagementSystem class: keeps MANY Employee objects in a list
class EmployeeManagementSystem:
    def __init__(self):
        self.employees_list = []

    # Make an Employee object and add it to the list
    def add_employee(self, emp_id, name, salary):
        new_employee = Employee(emp_id, name, salary)
        self.employees_list.append(new_employee)
        print("Employee added.")

    # Show all employees
    def display_employees(self):
        if len(self.employees_list) == 0:
            print("No employees found.")
        else:
            for employee in self.employees_list:
                employee.display_info()
                print("--------------------")

    # Search by employee ID. None means "nothing found".
    def find_employee(self, emp_id):
        found = None
        for employee in self.employees_list:
            if employee.emp_id == emp_id:
                found = employee
        return found

    # Menu loop: keeps running until the user chooses Exit
    def run(self):
        running = True
        while running == True:
            print()
            print("1. Add Employee")
            print("2. Display Employees")
            print("3. Find Employee")
            print("4. Exit")
            choice = int(input("Enter your choice: "))

            if choice == 1:
                emp_id = int(input("Enter employee ID: "))
                name = input("Enter employee name: ")
                salary = float(input("Enter employee salary: "))
                self.add_employee(emp_id, name, salary)

            elif choice == 2:
                self.display_employees()

            elif choice == 3:
                emp_id = int(input("Enter employee ID to find: "))
                employee = self.find_employee(emp_id)
                if employee == None:
                    print("Employee not found.")
                else:
                    employee.display_info()

            elif choice == 4:
                print("Exiting the system.")
                running = False

            else:
                print("Invalid choice.")


# Start the program
system = EmployeeManagementSystem()
system.run()