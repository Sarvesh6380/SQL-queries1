from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone


class GymMember(models.Model):
    class MembershipType(models.TextChoices):
        PERSONAL_TRAINER = "personal_trainer", "Personal Trainer"
        WITHOUT_PERSONAL_TRAINER = "without_personal_trainer", "Without Personal Trainer"
        ONLY_CARDIO = "only_cardio", "Only Cardio"

    name = models.CharField(max_length=120)
    membership_type = models.CharField(
        max_length=30,
        choices=MembershipType.choices,
        default=MembershipType.WITHOUT_PERSONAL_TRAINER,
    )
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(12), MaxValueValidator(100)]
    )
    date_of_joining = models.DateField(default=timezone.localdate)
    duration = models.PositiveIntegerField(
        help_text="Duration in months",
        validators=[MinValueValidator(1), MaxValueValidator(60)],
    )

    def __str__(self):
        return f"{self.name} - {self.get_membership_type_display()} ({self.duration} mo)"