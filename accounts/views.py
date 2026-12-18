from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth import authenticate,login,logout
from . form import SignupForm,SigninForm
from django.contrib import messages

# Create your views here.

def signup_view(request):
    if request.method=='POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user=form.save()
            messages.success(request,'Account created successfully')
            return redirect('signin')
        else:
            form=SignupForm()
            return render(request,'accounts/signup.html',{'form':form})


def signin_view(request):
    if request.method=='POST':
        form= SigninForm(request.POST)

        if form.is_valid()
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user = authenticate(username=username,password=password)

            if user is not None:
                login(request,user)
                messages.success(request,'Login successful!!!')
                return redirect('homeurl')
            else:
                messages.error(request,'Invalid username or password')
            
        else:  
            form=SigninForm()
            return render(request,'accounts/signin.html',{'form':form})
