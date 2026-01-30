from django.db import models
from issues.models import Issue

# Create your models here.
class Fine(models.Model):
    issue = models.OneToOneField(Issue, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=6, decimal_places=2)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Fine for Issue {self.issue.id}: ${self.amount} - {'Paid' if self.paid else 'Unpaid'}"