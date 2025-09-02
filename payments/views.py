from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from listings.models import Listing
import stripe
from django.views.decorators.csrf import csrf_exempt

stripe.api_key = settings.STRIPE_SECRET_KEY

def checkout(request, listing_pk):
    listing = get_object_or_404(Listing, pk=listing_pk)
    if request.method == "POST":
        domain = request.build_absolute_uri('/')[:-1]
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {'name': listing.title},
                    'unit_amount': int(listing.price * 100),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=domain + '/payments/success/',
            cancel_url=domain + f'/listings/{listing.pk}/',
        )
        return redirect(checkout_session.url, code=303)
    return render(request, "checkout.html", {"listing": listing, "stripe_public_key": settings.STRIPE_PUBLIC_KEY})

def success(request):
    return render(request, "success.html")
