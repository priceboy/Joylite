from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="SiteAsset",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("slot", models.CharField(choices=[("logo", "Brand logo"), ("hero", "Homepage hero / caregiver photo")], max_length=20, unique=True)),
                ("image", models.ImageField(upload_to="site/")),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "ordering": ["slot"],
                "verbose_name": "Website image",
                "verbose_name_plural": "Website images",
            },
        ),
    ]
