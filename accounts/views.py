from django.shortcuts import render, redirect, get_object_or_404
from . models import *
from . forms import *
from django.contrib.auth.decorators import login_required
from django.views import View
from django.contrib import messages
from django.contrib.auth import logout as auth_logout



class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        context = {
            "form":form
        }
        return render(request, "register.html", context)
    

    def post(self, request):
        if request.method == 'POST':
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Your Accounts Were Created Successfully")
                return redirect("accounts:login")
        
        else:
            form = RegisterForm()
        return render(request, "register.html", {"form":form})
    




@login_required
def create_profile(request):
    profile  = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile Were Created Successfully")
            return redirect("accounts:profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "profile.html", {"form":form, "profile":profile})



@login_required
def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect("home")



@login_required
def profile_detail(request):
    profile = request.user.profile
    return render(request, "profile_detail.html", {"profile": profile})