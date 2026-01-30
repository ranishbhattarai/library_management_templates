from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from issues.models import Issue
from .models import Book
from django.db.models import Q

# Create your views here.
def home(request):
    books = Book.objects.all()
    query = request.GET.get('q')
    
    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__name__icontains=query) |
            Q(category__icontains=query)
        )
    
    sort = request.GET.get('sort')
    if sort == 'title':
        books = books.order_by('title')
    elif sort == 'author':
        books = books.order_by('author__name')

    book_status = {}

    if request.user.is_authenticated and hasattr(request.user, 'student'):
        issues = Issue.objects.filter(student=request.user.student, status__in=['requested', 'issued']).select_related('book')

        for issue in issues:
            book_status[issue.book.id] = issue.status
    
    context = {
        'books': books,
        'book_status': book_status
    }
    
    return render(request, 'books/home.html', context)


@login_required
def request_book(request):
    """Request a book"""
    if request.method == 'POST':
        # Check if user has a student profile
        if not hasattr(request.user, 'student'):
            from django.contrib import messages
            messages.error(request, 'You need a student profile to request books. Please contact admin.')
            return redirect('home')
        
        book_id = request.POST.get('book_id')
        try:
            book = Book.objects.get(id=book_id)
            # Check if student already has this book requested or issued
            existing_issue = Issue.objects.filter(
                student=request.user.student,
                book=book,
                status__in=['requested', 'issued']
            ).exists()
            
            if not existing_issue:
                Issue.objects.create(
                    student=request.user.student,
                    book=book,
                    status='requested'
                )
                from django.contrib import messages
                messages.success(request, f'Successfully requested "{book.title}"')
            else:
                from django.contrib import messages
                messages.info(request, 'You have already requested this book.')
        except Book.DoesNotExist:
            from django.contrib import messages
            messages.error(request, 'Book not found.')
    
    return redirect('home')