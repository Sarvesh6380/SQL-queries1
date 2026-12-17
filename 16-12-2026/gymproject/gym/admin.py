from django.contrib import admin
from .models import GymMember


@admin.register(GymMember)
class GymMemberAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "membership_type", "age", "date_of_joining", "duration")
    list_filter = ("membership_type", "date_of_joining")
    search_fields = ("name",)