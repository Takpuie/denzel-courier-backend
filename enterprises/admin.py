from django.contrib import admin
from .models import Enterprise
# Register your models here.
@admin.register(Enterprise)
class EnterpriseAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "email",
        "phone",
        "tier",
        "discount_percentage",
        "monthly_shipments",
        "status",
        "created_at",
    )
    list_filter = ("status", "tier", "created_at")
    search_fields = ("company_name", "email", "phone")
    readonly_fields = ("created_at", "updated_at", "tier", "discount_percentage")
    autocomplete_fields = ("user", "account_manager")
    ordering = ("-created_at",)