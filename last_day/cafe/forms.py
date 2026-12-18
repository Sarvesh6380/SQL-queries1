from django import forms
from django.utils import timezone

from .models import Expense, MenuItem, Reservation


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ["name", "food_type", "category", "description", "price", "is_available"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "food_type": forms.Select(attrs={"class": "form-select"}),
            "category": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "price": forms.NumberInput(attrs={"class": "form-control", "min": "0.01", "step": "0.01"}),
            "is_available": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def clean_name(self):
        name = (self.cleaned_data.get("name") or "").strip()
        if not name:
            raise forms.ValidationError("Menu item name cannot be blank.")
        return name


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = [
            "customer_name",
            "phone",
            "party_size",
            "table_number",
            "reserved_for",
            "status",
            "notes",
        ]
        widgets = {
            "customer_name": forms.TextInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "party_size": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "table_number": forms.Select(attrs={"class": "form-select"}),
            "reserved_for": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "status": forms.Select(attrs={"class": "form-select"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }
        input_formats = ["%Y-%m-%dT%H:%M"]

    def clean_reserved_for(self):
        reserved_for = self.cleaned_data["reserved_for"]
        if reserved_for <= timezone.now():
            raise forms.ValidationError("Choose a reservation time in the future.")
        return reserved_for

    def clean(self):
        cleaned_data = super().clean()
        table_number = cleaned_data.get("table_number")
        reserved_for = cleaned_data.get("reserved_for")
        status = cleaned_data.get("status")
        if table_number and reserved_for and status != Reservation.Status.CANCELLED:
            if Reservation.has_table_conflict(table_number, reserved_for, self.instance.pk):
                self.add_error("table_number", "This table is already reserved near that time.")
        return cleaned_data


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ["description", "category", "amount", "spent_on"]
        widgets = {
            "description": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.TextInput(attrs={"class": "form-control"}),
            "amount": forms.NumberInput(attrs={"class": "form-control", "min": "0.01", "step": "0.01"}),
            "spent_on": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
