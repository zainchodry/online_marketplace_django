from django.urls import path
from . import views

app_name = "payments"
urlpatterns = [
    path("checkout/<int:listing_pk>/", views.checkout, name="checkout"),
    path("success/", views.success, name="success"),
]



