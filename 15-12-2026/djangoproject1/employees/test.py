from decimal import Decimal
from django.test import TestCase
from .models import Employee


class EmployeeModelTestCase(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            name="Om",
            email="Om@gmail.com",
            department="IT",
            salary=Decimal("50000.00"),
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "Om")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "Om@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "IT")

    def test_employee_salary(self):
        self.assertEqual(self.employee.salary, Decimal("50000.00"))

    def test_string_representation(self):
        self.assertEqual(str(self.employee), "Om")