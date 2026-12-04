import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = "Create the initial Joylite administrator from deployment environment variables."

    def handle(self, *args, **options):
        username = os.environ.get("JOY_ADMIN_USERNAME", "Larissa")
        password = os.environ.get("JOY_ADMIN_PASSWORD")
        if not password:
            raise CommandError("Set JOY_ADMIN_PASSWORD in the hosting environment before running this command.")
        User = get_user_model()
        user, created = User.objects.get_or_create(username=username, defaults={"is_staff": True, "is_superuser": True, "email": os.environ.get("JOY_ADMIN_EMAIL", "")})
        if not created and not user.is_superuser:
            raise CommandError(f"An account named {username} already exists but is not a superuser; refusing to elevate it automatically.")
        user.is_staff = True
        user.is_superuser = True
        if created or os.environ.get("JOY_ADMIN_RESET_PASSWORD", "false").lower() == "true":
            user.set_password(password)
        user.save()
        self.stdout.write(self.style.SUCCESS(f"Administrator {username} is ready."))
