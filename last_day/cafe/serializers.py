from django.utils import timezone
from rest_framework import serializers

from .models import Expense, MenuItem, Order, OrderItem, Reservation


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = "__all__"


class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = "__all__"

    def validate(self, attrs):
        table_number = attrs.get("table_number", getattr(self.instance, "table_number", None))
        reserved_for = attrs.get("reserved_for", getattr(self.instance, "reserved_for", None))
        status = attrs.get("status", getattr(self.instance, "status", Reservation.Status.PENDING))
        if reserved_for and reserved_for <= timezone.now():
            raise serializers.ValidationError(
                {"reserved_for": "Choose a reservation time in the future."}
            )
        if (
            table_number
            and status != Reservation.Status.CANCELLED
            and Reservation.has_table_conflict(table_number, reserved_for, getattr(self.instance, "pk", None))
        ):
            raise serializers.ValidationError(
                {"table_number": "This table is already reserved near that time."}
            )
        return attrs


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = "__all__"


class OrderItemSerializer(serializers.ModelSerializer):
    line_total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ["id", "item_name", "unit_price", "quantity", "line_total"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    total = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Order
        fields = ["id", "customer_name", "payment_status", "created_at", "items", "total"]
