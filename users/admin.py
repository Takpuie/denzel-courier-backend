from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    list_display = ("username", "email", "role", "status", "is_staff", "is_active", "created_at")
    list_filter = ("role", "status", "is_staff", "is_active")
    search_fields = ("username", "email", "first_name", "last_name", "phone")
    ordering = ("-created_at",)

    fieldsets = UserAdmin.fieldsets + (
        ("Extra Info", {"fields": ("phone", "role", "address", "city", "state", "zip_code", "profile_image", "status")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    readonly_fields = ("created_at", "updated_at")