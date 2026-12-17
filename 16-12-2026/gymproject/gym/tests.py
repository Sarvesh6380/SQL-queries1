from datetime import date
from django.test import TestCase
from .models import GymMember


class GymMemberModelTestCase(TestCase):
    def setUp(self):
        self.member = GymMember.objects.create(
            name="Aarav Patil",
            membership_type=GymMember.MembershipType.PERSONAL_TRAINER,
            age=22,
            date_of_joining=date(2026, 12, 16),
            duration=6,
        )

    def test_member_creation(self):
        self.assertEqual(self.member.name, "Aarav Patil")
        self.assertEqual(self.member.age, 22)
        self.assertEqual(self.member.duration, 6)

    def test_membership_category_display(self):
        self.assertEqual(self.member.get_membership_type_display(), "Personal Trainer")

    def test_string_representation(self):
        self.assertEqual(str(self.member), "Aarav Patil - Personal Trainer (6 mo)")