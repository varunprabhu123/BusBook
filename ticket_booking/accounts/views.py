from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.shortcuts import render, redirect 

def register_view(request):
    if request.method == "POST":
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'error':'username already exits'})
        else:
            user=User.objects.create_user(username=username,email=email,password=password)
            user.save()
            return redirect('login')
    return render(request,'register.html')

def login_view(request):
    if request.method == "POST":
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('trip')
        else:
            return render(request,'login.html',{'error':"invalid input"})
    return render(request,'login.html')

def logout_view(request):
    logout(request)  # Clears user session
    return redirect('home')