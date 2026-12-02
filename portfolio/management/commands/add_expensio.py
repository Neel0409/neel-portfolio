from django.core.management.base import BaseCommand
from portfolio.models import Project


class Command(BaseCommand):
    help = "Add or update EXPENSIO portfolio project"

    def handle(self, *args, **kwargs):
        project, created = Project.objects.update_or_create(
            title="EXPENSIO – Daily Expense Tracker",
            defaults={
                "description": "A full-stack daily expense tracking application built with Django. Manage daily expenses and track your spending.",
                "technologies": "Python, Django, HTML, CSS, JavaScript, SQLite",
                "github_url": "https://github.com/Neel0409/EXPENSIO",
                "live_url": "https://neel0409.pythonanywhere.com/",
                "status": "completed",
                "featured": True,
            }
        )

        message = "added" if created else "updated"
        self.stdout.write(
            self.style.SUCCESS(f"EXPENSIO project successfully {message}!")
        )