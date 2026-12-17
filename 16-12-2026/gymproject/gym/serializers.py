from rest_framework import serializers
from .models import GymMember


class GymMemberSerializer(serializers.ModelSerializer):
    membership_type_label = serializers.CharField(
        source="get_membership_type_display",
        read_only=True,
    )

    class Meta:
        model = GymMember
        fields = [
            "id",
            "name",
            "membership_type",
            "membership_type_label",
            "age",
            "date_of_joining",
            "duration",
        ]