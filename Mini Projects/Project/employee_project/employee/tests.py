from django.test import TestCase
from .models import Employee

# Create your tests here.
class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="Priya",
            email="Priya@gmail.com",
            department="IT",
            salary=50000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "Aryan")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "arya@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "IT")

    def test_employee_salary(self):
        self.assertEqual(self.employee.salary, 50000)

    def test_string_representation(self):
     self.assertEqual(str(self.employee), "sonal")