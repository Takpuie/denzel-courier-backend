from django.contrib import admin
from .models import Shipment, ShipmentUpdate


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        "tracking_id",
        "status",
        "customer",
        "driver",
        "price",
        "estimated_delivery",
        "created_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("tracking_id", "recipient_name", "recipient_phone")
    readonly_fields = ("id", "tracking_id", "created_at", "updated_at")
    autocomplete_fields = ("customer", "driver")
    ordering = ("-created_at",)


@admin.register(ShipmentUpdate)
class ShipmentUpdateAdmin(admin.ModelAdmin):
    list_display = ("shipment", "status", "location", "updated_by", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("shipment__tracking_id", "location", "notes")
    readonly_fields = ("created_at",)
    autocomplete_fields = ("shipment", "updated_by")
    ordering = ("-created_at",)

