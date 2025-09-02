from django.shortcuts import render, get_object_or_404, redirect
from .models import Listing, ListingImage, Category
from .forms import ListingForm, ListingImageForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q

def listing_list(request):
    q = request.GET.get("q","")
    listings = Listing.objects.filter(is_active=True)
    if q:
        listings = listings.filter(Q(title__icontains=q) | Q(description__icontains=q) | Q(location__icontains=q))
    return render(request, "listing_list.html", {"listings":listings, "q":q})

def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk)
    return render(request, "listing_detail.html", {"listing": listing})

@login_required
def listing_create(request):
    if request.method == "POST":
        form = ListingForm(request.POST)
        files = request.FILES.getlist("images")
        if form.is_valid():
            obj = form.save(commit=False)
            obj.seller = request.user
            obj.save()
            for f in files:
                ListingImage.objects.create(listing=obj, image=f)
            return redirect("listings:detail", pk=obj.pk)
    else:
        form = ListingForm()
    return render(request, "listing_form.html", {"form":form})


