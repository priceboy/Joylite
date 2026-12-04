from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=160)),
                ("category", models.CharField(choices=[("mobility", "Mobility"), ("home-care", "Home care"), ("daily-living", "Daily living"), ("comfort", "Comfort & recovery"), ("other", "Other")], default="other", max_length=30)),
                ("description", models.CharField(blank=True, max_length=240)),
                ("price_xaf", models.PositiveIntegerField(blank=True, null=True, help_text="Leave blank to display 'Ask for price'.")),
                ("image", models.ImageField(blank=True, upload_to="products/")),
                ("image_url", models.URLField(blank=True, help_text="Optional external image URL; takes priority over uploaded image.")),
                ("in_stock", models.BooleanField(default=True)),
                ("is_featured", models.BooleanField(default=True)),
                ("whatsapp_message", models.CharField(blank=True, max_length=300)),
                ("sort_order", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["sort_order", "name"]},
        ),
    ]
