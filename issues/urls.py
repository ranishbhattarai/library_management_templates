from django.urls import path
from . import views

urlpatterns = [
    path('my-books/', views.my_issues, name='my_issues'),
]