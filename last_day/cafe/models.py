from datetime import timedelta
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class MenuItem(models.Model):
    class FoodType(models.TextChoices):
        VEG = "veg", "Veg"
        NON_VEG = "non_veg", "Non-Veg"

    name = models.CharField(max_length=120, unique=True)
    food_type = models.CharField(
        max_length=7,
        choices=FoodType.choices,
        default=FoodType.VEG,
    )
    category = models.CharField(max_length=60, default="Other")
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name


class Reservation(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        CANCELLED = "cancelled", "Cancelled"

    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    party_size = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    table_number = models.PositiveSmallIntegerField(
        choices=[(number, f"Table {number}") for number in range(1, 13)],
        null=True,
        blank=True,
    )
    reserved_for = models.DateTimeField()
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["reserved_for", "customer_name"]

    def __str__(self):
        return f"{self.customer_name} - {self.reserved_for:%Y-%m-%d %H:%M}"

    @classmethod
    def has_table_conflict(cls, table_number, reserved_for, exclude_pk=None):
        if not table_number or not reserved_for:
            return False
        conflicts = cls.objects.filter(
            table_number=table_number,
            status__in=[cls.Status.PENDING, cls.Status.CONFIRMED],
            reserved_for__gt=reserved_for - timedelta(minutes=90),
            reserved_for__lt=reserved_for + timedelta(minutes=90),
        )
        if exclude_pk:
            conflicts = conflicts.exclude(pk=exclude_pk)
        return conflicts.exists()


class Expense(models.Model):
    description = models.CharField(max_length=160)
    category = models.CharField(max_length=60, default="Other")
    amount = models.DecimalField(max_digits=9, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    spent_on = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-spent_on", "-created_at"]

    def __str__(self):
        return f"{self.description} - {self.amount}"


class Order(models.Model):
    class PaymentStatus(models.TextChoices):
        UNPAID = "unpaid", "Unpaid"
        PAID = "paid", "Paid"

    customer_name = models.CharField(max_length=120, blank=True)
    payment_status = models.CharField(max_length=8, choices=PaymentStatus.choices, default=PaymentStatus.UNPAID)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Bill #{self.pk}"

    @property
    def total(self):
        return sum(
            (line.unit_price * line.quantity for line in self.items.all()),
            Decimal("0.00"),
        )


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    item_name = models.CharField(max_length=120)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])

    @property
    def line_total(self):
        return self.unit_price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.item_name}"
