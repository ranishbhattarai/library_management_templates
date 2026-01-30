from django.shortcuts import redirect, render
from datetime import date, timedelta
from issues.models import Issue
from books.models import Book, Author
from accounts.models import Student
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Count, Q

# Create your views here.

def staff_required(user):
    """Check if user is staff"""
    return user.is_staff

@user_passes_test(staff_required)
def dashboard(request):
    """Staff dashboard view with dynamic data"""
    # Calculate statistics
    total_books = Book.objects.count()
    total_issued = Issue.objects.filter(status='issued').count()
    pending_requests = Issue.objects.filter(status='requested').count()
    total_students = Student.objects.count()
    overdue_books = Issue.objects.filter(
        status='issued',
        return_date__lt=date.today()
    ).count()
    
    # Get issues by status
    pending_issues = Issue.objects.filter(
        status='requested'
    ).select_related('book', 'student__user').order_by('-requested_at')
    
    issued_issues = Issue.objects.filter(
        status='issued'
    ).select_related('book', 'student__user').order_by('-issue_date')
    
    overdue_issues = Issue.objects.filter(
        status='issued',
        return_date__lt=date.today()
    ).select_related('book', 'student__user').order_by('return_date')
    
    returned_issues = Issue.objects.filter(
        status='returned'
    ).select_related('book', 'student__user').order_by('-requested_at')[:20]
    
    # Get recent issues (last 10)
    recent_issues = Issue.objects.select_related('student__user', 'book').order_by('-requested_at')[:10]
    
    # Get top borrowed books
    top_books = Book.objects.annotate(
        times_borrowed=Count('issue')
    ).order_by('-times_borrowed')[:5]
    
    # Get books due soon (next 7 days)
    upcoming_returns = Issue.objects.filter(
        status='issued',
        return_date__lte=date.today() + timedelta(days=7),
        return_date__gte=date.today()
    ).select_related('book', 'student__user').order_by('return_date')[:5]
    
    context = {
        'total_books': total_books,
        'total_issued': total_issued,
        'pending_requests': pending_requests,
        'total_students': total_students,
        'overdue_books': overdue_books,
        'recent_issues': recent_issues,
        'top_books': top_books,
        'upcoming_returns': upcoming_returns,
        'pending_issues': pending_issues,
        'issued_issues': issued_issues,
        'overdue_issues': overdue_issues,
        'returned_issues': returned_issues,
    }
    
    return render(request, 'dashboard/dashboard.html', context)

@user_passes_test(staff_required)
def return_issue(request, issue_id):
    """Mark a book as returned"""
    try:
        issue = Issue.objects.get(id=issue_id)
        issue.status = 'returned'
        issue.book.available_quantity += 1
        issue.book.save()
        issue.save()
        
        from django.contrib import messages
        messages.success(request, f'Book "{issue.book.title}" marked as returned from {issue.student.user.get_full_name or issue.student.user.username}')
        
    except Issue.DoesNotExist:
        from django.contrib import messages
        messages.error(request, 'Issue not found')
    
    return redirect('dashboard')

@user_passes_test(staff_required)
def accept_issue(request, issue_id):
    """Accept a pending book request and issue the book"""
    try:
        issue = Issue.objects.get(id=issue_id)
        
        # Check if book is available
        if issue.book.available_quantity <= 0:
            return render(request, 'dashboard/dashboard.html', {
                'error': f'"{issue.book.title}" is out of stock!'
            })
        
        # Update issue status
        issue.status = 'issued'
        issue.issue_date = date.today()
        
        # Set return date
        if request.method == 'POST' and 'return_date' in request.POST:
            issue.return_date = request.POST['return_date']
        else:
            issue.return_date = date.today() + timedelta(days=14)
        
        # Decrease available quantity
        issue.book.available_quantity -= 1
        issue.book.save()
        issue.save()
        
        from django.contrib import messages
        messages.success(request, f'Book "{issue.book.title}" issued to {issue.student.user.get_full_name or issue.student.user.username}')
        
    except Issue.DoesNotExist:
        from django.contrib import messages
        messages.error(request, 'Issue not found')
    
    return redirect('dashboard')
