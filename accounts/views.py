from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .form import SignupForm, LoginForm
from django.contrib import messages



# Signup View
def signup_view(request):

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully')
            return redirect('loginurl')

    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {'form': form})



def login_view(request):

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(username=username, password=password)

            if user is not None:

                login(request, user)

                # Admin Login
                if user.is_superuser or user.role == 'admin':
                    return redirect('manage_events')

                # Organizer Login
                elif user.role == 'organizer':
                    return redirect('organizer_dashboard')

                # Customer Login
                else:
                    return redirect('customer_dashboard')

            else:
                form.add_error(None, 'Invalid username or password.')

    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


# Logout View
def logout_view(request):

    logout(request)

    messages.success(request, 'Logged out successfully')

    return redirect('loginurl')

