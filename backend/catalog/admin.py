from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price_xaf", "in_stock", "is_featured", "updated_at")
    list_filter = ("category", "in_stock", "is_featured")
    search_fields = ("name", "description")
    list_editable = ("price_xaf", "in_stock", "is_featured")
    ordering = ("sort_order", "name")
    fieldsets = (
        ("Product details", {"fields": ("name", "category", "description", "sort_order")}),
        ("Pricing & availability", {"fields": ("price_xaf", "in_stock", "is_featured")}),
        ("Product image", {"fields": ("image", "image_url")}),
        ("WhatsApp enquiry", {"fields": ("whatsapp_message",)}),
    )

admin.site.site_header = "Joylite Health Group"
admin.site.site_title = "Joylite Admin"
admin.site.index_title = "Manage your medical shop"
