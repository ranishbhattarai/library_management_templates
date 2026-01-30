from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.middleware.csrf import get_token
from django.contrib import messages
from .models import Student


# Create your views here.
def login_view(request):
    """Custom login view with proper CSRF handling"""
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'accounts/login.html')
    
    # Ensure CSRF token is generated for GET request
    get_token(request)
    return render(request, 'accounts/login.html')


def check_student_id(request):
    student_id = request.GET.get('student_id')
    exists = Student.objects.filter(student_id=student_id).exists()
    return JsonResponse({'exists': exists})


def signup(request):
    """User signup view"""
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        email = request.POST.get('email', '')
        username = request.POST.get('username', '')
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        
        # Validate passwords match
        if password1 != password2:
            return render(request, 'accounts/signup.html', {
                'error': 'Passwords do not match'
            })
        
        # Check if user exists
        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/signup.html', {
                'error': 'Username already exists'
            })
        
        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=first_name,
            last_name=last_name
        )
        
        # Log user in
        login(request, user)
        
        return redirect('home')
    
    return render(request, 'accounts/signup.html')




