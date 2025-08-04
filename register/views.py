from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse, HttpResponseBadRequest
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return render(request, 'home.html',{'user': request.user})

def signup(request):
    if request.method == 'POST':
        fname = request.POST.get('firstname')
        lname = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('confirmpassword')

        # Check for password match
        if password != cpassword:
            messages.error(request, "Passwords do not match")
            return render(request, 'signup.html')
        
        # Check if email is already registered
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email is already registered")
            return render(request, 'signup.html')

        # Create user if validations pass
        my_user = User.objects.create_user(username=email, email=email, password=password, first_name=fname, last_name=lname)
        my_user.save()
        messages.success(request, 'User has been created successfully. Please log in.')
        return redirect('login')
    
    return render(request, 'signup.html')

def login(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        password=request.POST.get('password')
        print(uname,password)
        user=authenticate(request,username=uname , password=password)
        if user is not None: 
            auth_login(request, user) 
            return redirect('home') 
        else:
            messages.error(request, "Invalid username or password") 
    return render(request, 'login.html')

def logout(request): 
    auth_logout(request) 
    return redirect('login')
