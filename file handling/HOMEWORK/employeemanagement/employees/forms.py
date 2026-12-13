from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["emp_name", "emp_salary", "emp_experience", "department"]

    def clean_emp_salary(self):
        salary = self.cleaned_data.get("emp_salary")
        if salary is not None and salary <= 0:
            raise forms.ValidationError("Salary must be greater than 0.")
        return salary
