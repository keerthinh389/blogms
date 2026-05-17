from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User, Permission
from django.contrib import messages
from django.db import IntegrityError

def USER_SIGNUP(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('signup')
            
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('signup')

        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            # Give users full access to their dashboard
            user.is_staff = True
            user.is_superuser = False
            user.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
        except IntegrityError:
            messages.error(request, "Username or email already exists (or is invalid). Please try another.")
            return redirect('signup')

    return render(request, 'main/signup.html')


def ADMIN_SIGNUP(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('admin_signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('admin_signup')
            
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('admin_signup')

        try:
            # Create user with superuser privileges
            user = User.objects.create_superuser(username=username, email=email, password=password)
            user.save()
            messages.success(request, "Admin account created successfully! Please log in.")
            return redirect('admin:index')
        except IntegrityError:
            messages.error(request, "Username or email already exists (or is invalid). Please try another.")
            return redirect('admin_signup')

    return render(request, 'main/admin_signup.html')


def USER_LOGIN(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'main/login.html')


def USER_LOGOUT(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')
