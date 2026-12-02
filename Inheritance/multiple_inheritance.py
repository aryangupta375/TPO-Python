# First parent class
class Person:
    def person_info(self, name, age):
        print("Inside Person class")
        print("Name:", name, ", Age:", age)


# Second parent class
class Company:
    def company_info(self, name, location):
        print("Inside Company class")
        print("Company Name:", name, ", Location:", location)


# Employee inherits from BOTH Person and Company (two names in brackets)
class Employee(Person, Company):
    def employee_info(self, salary, skills):
        print("Inside Employee class")
        print("Salary:", salary, ", Skills:", skills)


emp = Employee()

# Methods from both parents and from Employee itself
emp.person_info("Aryan", 25)
emp.company_info("Google", "California")
emp.employee_info(50000, "Python")