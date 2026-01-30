from django.db import models
from accounts.models import Student
from books.models import Book
# Create your models here.

class Issue(models.Model):
    STATUS=(
        ('requested','Requested'),
        ('issued','Issued'),
        ('returned','Returned'),
        ('overdue','Overdue'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField(null=True, blank=True)
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default='requested')
    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.book.title} issued to {self.student.student_id}"