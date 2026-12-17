from rest_framework import serializers
from .models import Member, MembershipPlan


class MembershipPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipPlan
        fields = ["id", "plan_name", "monthly_fee"]

    def validate_monthly_fee(self, value):
        if value < 0:
            raise serializers.ValidationError("Monthly fee cannot be negative.")
        return value


class MemberSerializer(serializers.ModelSerializer):
    plan_name = serializers.CharField(source="plan.plan_name", read_only=True)

    class Meta:
        model = Member
        fields = [
            "id",
            "full_name",
            "email",
            "phone",
            "plan",
            "plan_name",
            "is_active",
            "joined_date",
        ]