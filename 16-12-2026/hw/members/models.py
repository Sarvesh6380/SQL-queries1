from django.db import models


class MembershipPlan(models.Model):
    plan_name = models.CharField(max_length=100, unique=True)
    monthly_fee = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.plan_name


class Member(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    plan = models.ForeignKey(
        MembershipPlan,
        on_delete=models.CASCADE,
        related_name="members",
    )
    is_active = models.BooleanField(default=True)
    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.plan.plan_name})"