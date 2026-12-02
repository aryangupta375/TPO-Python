# Parent class
class Company:
    # This method gives back (returns) the company name
    def get_company_name(self):
        print("In parent class Company")
        return "Google"


# Employee is the child class of Company
class Employee(Company):
    def info(self):
        # super() means "the parent class"
        # Here it calls the parent's method and stores the returned name
        c_name = super().get_company_name()
        print("Aryan works in", c_name)


# Make an object and call the child's method
emp = Employee()
emp.info()