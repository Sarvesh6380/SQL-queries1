from django.contrib import admin
from .models import Member, MembershipPlan


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = ("id", "plan_name", "monthly_fee")
    search_fields = ("plan_name",)


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "plan", "is_active", "joined_date")
    list_filter = ("plan", "is_active")
    search_fields = ("full_name", "email", "plan__plan_name")