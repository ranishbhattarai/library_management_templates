from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('accept-issue/<int:issue_id>/', views.accept_issue, name='accept_issue'),
    path('return-issue/<int:issue_id>/', views.return_issue, name='return_issue'),
]