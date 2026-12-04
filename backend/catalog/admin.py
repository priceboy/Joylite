from django.contrib import admin
from django.utils.html import format_html
from .models import Product, SiteAsset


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


@admin.register(SiteAsset)
class SiteAssetAdmin(admin.ModelAdmin):
    list_display = ("slot", "image_preview", "updated_at")
    list_display_links = ("slot",)
    fields = ("slot", "image", "image_preview", "updated_at")
    readonly_fields = ("image_preview", "updated_at")

    @admin.display(description="Current image")
    def image_preview(self, obj):
        if not obj or not obj.image_url:
            return "No image uploaded yet"
        return format_html(
            '<img src="{}" alt="{}" style="max-height:100px;max-width:220px;object-fit:contain;border-radius:8px;background:#f3f6f3;padding:6px;">',
            obj.image_url,
            obj.get_slot_display(),
        )


admin.site.site_header = "Joylite Health Group"
admin.site.site_title = "Joylite Admin"
admin.site.index_title = "Manage your website and medical shop"
