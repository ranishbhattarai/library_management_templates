from django.shortcuts import render
from .models import Fine
from datetime import date
from issues.models import Issue

# Create your views here.
def calculate_fines(issue):
    overdue_days = (date.today() - issue.return_date).days

    if overdue_days > 0:
        Fine.objects.update_or_create(
            issue=issue,
            defaults={'amount': overdue_days * 10}  # Assuming Rs10 per day fine
        )
