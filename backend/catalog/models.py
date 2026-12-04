from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ("mobility", "Mobility"),
        ("home-care", "Home care"),
        ("daily-living", "Daily living"),
        ("comfort", "Comfort & recovery"),
        ("other", "Other"),
    ]
    name = models.CharField(max_length=160)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="other")
    description = models.CharField(max_length=240, blank=True)
    price_xaf = models.PositiveIntegerField(null=True, blank=True, help_text="Leave blank to display 'Ask for price'.")
    image = models.ImageField(upload_to="products/", blank=True)
    image_url = models.URLField(blank=True, help_text="Optional external image URL; takes priority over uploaded image.")
    in_stock = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=True)
    whatsapp_message = models.CharField(max_length=300, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

    @property
    def photo_url(self):
        if self.image_url:
            return self.image_url
        if self.image:
            try:
                return self.image.url
            except ValueError:
                return ""
        return ""


class SiteAsset(models.Model):
    SLOT_CHOICES = [
        ("logo", "Brand logo"),
        ("hero", "Homepage hero / caregiver photo"),
    ]
    slot = models.CharField(max_length=20, choices=SLOT_CHOICES, unique=True)
    image = models.ImageField(upload_to="site/")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["slot"]
        verbose_name = "Website image"
        verbose_name_plural = "Website images"

    def __str__(self):
        return self.get_slot_display()

    @property
    def image_url(self):
        try:
            return self.image.url if self.image else ""
        except ValueError:
            return ""
