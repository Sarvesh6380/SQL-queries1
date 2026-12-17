from decimal import Decimal
from django.test import TestCase
from .models import Member, MembershipPlan


class MemberModelTestCase(TestCase):
    def setUp(self):
        self.plan = MembershipPlan.objects.create(
            plan_name="Standard",
            monthly_fee=Decimal("999.00"),
        )
        self.member = Member.objects.create(
            full_name="Rohan Deshmukh",
            email="rohan@example.com",
            phone="9876543210",
            plan=self.plan,
            is_active=True,
        )

    def test_member_creation(self):
        self.assertEqual(self.member.full_name, "Rohan Deshmukh")
        self.assertEqual(self.member.email, "rohan@example.com")

    def test_member_plan(self):
        self.assertEqual(self.member.plan.plan_name, "Standard")
        self.assertEqual(self.member.plan.monthly_fee, Decimal("999.00"))

    def test_string_representation(self):
        self.assertEqual(str(self.member), "Rohan Deshmukh (Standard)")