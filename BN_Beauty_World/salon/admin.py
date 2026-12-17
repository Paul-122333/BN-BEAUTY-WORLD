from django.contrib import admin
from django.utils.html import format_html
from .models import CarouselSlide, ServiceStyle, Appointment


@admin.register(CarouselSlide)
class CarouselSlideAdmin(admin.ModelAdmin):
    list_display = ("title", "preview", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    fields = (
        "title", "description", "image", "button_text",
        "button_url", "display_order", "is_active"
    )

    @admin.display(description="Image")
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:55px;width:90px;object-fit:cover;border-radius:5px;" />',
                obj.image.url
            )
        return "No image"


@admin.register(ServiceStyle)
class ServiceStyleAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "preview", "is_active", "display_order")
    list_filter = ("category", "is_active")
    list_editable = ("price", "is_active", "display_order")
    search_fields = ("name", "description")

    @admin.display(description="Image")
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px;width:70px;object-fit:cover;border-radius:5px;" />',
                obj.image.url
            )
        return "No image"


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "customer_name", "phone", "service",
        "requested_date", "requested_time", "status"
    )
    list_filter = ("status", "requested_date")
    list_editable = ("status",)
    search_fields = ("customer_name", "phone", "email")
    readonly_fields = ("created_at",)
    date_hierarchy = "requested_date"
