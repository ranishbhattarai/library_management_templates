from django.urls import path
from . import views
from issues.views import my_issues

urlpatterns = [
    path('my-books/', my_issues, name='my_issues'),
    path('check-student-id/', views.check_student_id, name='check_student_id'),
    path('signup/', views.signup, name='signup'),
]
