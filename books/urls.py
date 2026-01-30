from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('request-book/', views.request_book, name='request_book'),
]
