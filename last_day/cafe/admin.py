from django.contrib import admin

from .models import Expense, MenuItem, Order, OrderItem, Reservation


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ["name", "food_type", "category", "price", "is_available"]
    list_filter = ["food_type", "category", "is_available"]
    search_fields = ["name"]


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ["customer_name", "phone", "party_size", "reserved_for", "status"]
    list_filter = ["status", "reserved_for"]
    search_fields = ["customer_name", "phone"]


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ["description", "category", "amount", "spent_on"]
    list_filter = ["category", "spent_on"]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ["item_name", "unit_price", "quantity"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "customer_name", "payment_status", "created_at"]
    list_filter = ["payment_status", "created_at"]
    inlines = [OrderItemInline]
