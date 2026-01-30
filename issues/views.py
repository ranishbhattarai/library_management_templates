from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from datetime import date

from issues.models import Issue

# Create your views here.

@login_required
def my_issues(request):
    """View user's book issues"""
    # Check if user has a student profile
    if not hasattr(request.user, 'student'):
        return render(request, 'accounts/my_issues.html', {
            'issues': [],
            'today': date.today(),
            'message': 'You need a student profile to view books.'
        })
    
    filter_type = request.GET.get('filter')
    issues = Issue.objects.filter(student=request.user.student).select_related('book', 'student')
    
    if filter_type == 'requested':
        issues = issues.filter(status='requested')
    elif filter_type == 'issued':
        issues = issues.filter(status='issued')
    
    context = {
        'issues': issues,
        'today': date.today(),
    }
    return render(request, 'accounts/my_issues.html', context)
