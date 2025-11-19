from profile import Profile
from django.contrib.auth.models import User

from django.contrib import messages

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import ProfileEditForm, RegisterForm, ProfileForm
from accounts import views
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save() 
            user_type = form.cleaned_data.get("user_type")
            Profile.objects.create(user=user, user_type=user_type)

            messages.success(request, "Account created successfully.")
            return redirect("login")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user:
            from accounts.models import Profile
            Profile.objects.get_or_create(user=user)

            login(request, user)
            return redirect("invoices:dashboard")
        else:
            return render(request, "accounts/login.html", {"error": "Invalid credentials"})
    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            if user.profile.first_login:
                user.profile.first_login = False
                user.profile.save()
                return redirect("new_user_dashboard")

            return redirect("old_user_dashboard")

    return render(request, "accounts/login.html")

@login_required
def profile_view(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=request.user.profile)
    
    return render(request, "accounts/profile.html", {"form": form})


@login_required
def edit_profile(request):
    user = request.user
    profile = request.user.profile

    if request.method == "POST":
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.save()

        form = ProfileEditForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("profile")

    else:
        form = ProfileEditForm(instance=profile)

    return render(request, "accounts/edit_profile.html", {
        "form": form,
        "user": user
    })
