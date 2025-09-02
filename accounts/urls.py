from django.urls import path
from . forms import LoginForm
from django.contrib.auth import views as auth_views
from . views import *

app_name = "accounts"

urlpatterns = [
    path('register', RegisterView.as_view(), name = 'register'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name = "login.html", authentication_form = LoginForm), name = 'login'),
    path('logout', logout, name = 'logout'),
    path('profile/rdit', create_profile, name = 'edit_profile'),
    path("profile/", profile_detail, name="profile"),


]
