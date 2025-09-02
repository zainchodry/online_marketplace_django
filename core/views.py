from django.shortcuts import render
from listings.models import Listing

def home(request):
    latest = Listing.objects.filter(is_active=True).order_by("-created_at")[:10]
    return render(request, "home.html", {"listings": latest})



