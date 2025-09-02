
# Online Marketplace (OLX Clone) — Django Project

## Overview
This is a full-stack **Django** project that implements an Online Marketplace (similar to OLX).  
It includes user authentication, user profiles, listing creation with multiple images, browsing & search, a simple database-backed chat, and Stripe payment checkout example. The project is intended as an educational, production-ready starting point for real-world classifieds platforms.

---

## Features
- User signup/login/logout
- User profiles with avatar, phone, bio, city
- Create, update, list, and detail views for listings (with multiple images)
- Category model for organizing listings
- Search listings by title, description, and location
- Simple synchronous chat (DB-backed)
- Stripe checkout integration example
- Admin panel to manage listings and users
- Static & media handling for development
- Recommended improvements for production

---

## Tech stack
- Python 3.8
- Django 4.2 (LTS)
- SQLite (default development DB)
- Pillow (image handling)
- Stripe (payments)
- Optional: Django Channels (for real-time chat), PostgreSQL, AWS S3

---

## Quickstart (local development)

1. Clone the repository (or create project folder):
```bash
git clone online_marketplace_django
cd online_marketplace_django
```

2. Create and activate virtual environment:
```bash
python3.8 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
# or if you don't have requirements.txt:
pip install django==4.2 pillow stripe
```

4. Apply migrations and create superuser:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

5. Run development server:
```bash
python manage.py runserver
```

6. Open `http://127.0.0.1:8000/` in your browser.

---

## Project layout (important files)
```
online_marketplace/
├── marketplace/           # Django project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/              # auth & profile
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── templates/accounts/
├── listings/              # listings CRUD and images
│   ├── models.py
│   ├── views.py
│   └── templates/listings/
├── chat/                  # simple DB-backed chat
├── payments/              # stripe sample checkout
├── core/                  # homepage, common templates
├── media/                 # uploaded media (avatars, listings)
├── static/                # static assets (css/js)
└── manage.py
```

---

## Important settings (settings.py)
Make sure to set:
```py
DEBUG = True  # set False in production
ALLOWED_HOSTS = []

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Stripe keys (use environment variables in production)
STRIPE_PUBLIC_KEY = os.getenv('STRIPE_PUBLIC_KEY', 'pk_test_xxx')
STRIPE_SECRET_KEY = os.getenv('STRIPE_SECRET_KEY', 'sk_test_xxx')
```

---

## Key models (summary)

### Profile
- user (OneToOneField to User)
- phone, bio, city, avatar, created_at

### Category
- name, slug

### Listing
- seller (FK to User), title, description, price, category, location, is_active, created_at

### ListingImage
- listing (FK), image, caption

### Message
- sender, recipient, content, created_at

### Promotion / SavedListing (optional)
- Save and promotion support (SavedListing, Promotion models)

---

## Templates (where to put them)
- `templates/base.html` — base layout & nav
- `templates/core/home.html` — homepage with latest listings
- `templates/accounts/signup.html`, `login.html`, `profile.html`, `profile_detail.html`
- `templates/listings/listing_list.html`, `listing_detail.html`, `listing_form.html`
- `templates/chat/room.html`
- `templates/payments/checkout.html`, `success.html`

---

## Example views

### Profile views (accounts/views.py)
```py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, ProfileForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form':form})

@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully')
            return redirect('accounts:profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'accounts/profile.html', {'form':form})

@login_required
def profile_detail(request):
    profile = request.user.profile
    return render(request, 'accounts/profile_detail.html', {'profile':profile})
```

---

## Example form (accounts/forms.py)
```py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ('username','email','password1','password2')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('phone','bio','city','avatar')
        widgets = {
            'phone': forms.TextInput(attrs={'class':'form-control'}),
            'bio': forms.Textarea(attrs={'class':'form-control'}),
            'city': forms.TextInput(attrs={'class':'form-control'}),
            'avatar': forms.FileInput(attrs={'class':'form-file-input'}),
        }
```

---

## Stripe checkout example (payments/views.py)
```py
import stripe
from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from listings.models import Listing

stripe.api_key = settings.STRIPE_SECRET_KEY

def checkout(request, listing_pk):
    listing = get_object_or_404(Listing, pk=listing_pk)
    if request.method == 'POST':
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
    return render(request, 'payments/checkout.html', {'listing': listing})
```

---

## Production notes & improvements
1. Use PostgreSQL for production and configure connection pooling.
2. Replace local media with Amazon S3 using `django-storages`.
3. Secure secret keys with environment variables or a secrets manager.
4. Add Django Channels for real-time chat and notifications.
5. Add email confirmation and password reset flows.
6. Add unit tests and CI pipeline.
7. Configure Nginx + Gunicorn or use a PaaS (Heroku, Render, AWS Elastic Beanstalk).
8. Add pagination and rate-limiting for abuse protection.

---

## Troubleshooting & FAQ

**Q:** Uploaded images not showing?  
**A:** Ensure `MEDIA_URL` and `MEDIA_ROOT` are configured and `urlpatterns` in `settings.DEBUG` serve media files:
```py
from django.conf import settings
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

**Q:** Stripe test checkout fails?  
**A:** Confirm `STRIPE_SECRET_KEY` and `STRIPE_PUBLIC_KEY` are set in your environment.

---

## License
This project is provided for learning and development. Use and modify it freely. No warranty. Attribution appreciated.

---

## Contact / Help
If you want, I can:
- Generate the full project files (one app at a time) so you can copy-paste.
- Provide Docker + docker-compose setup.
- Add Channels-based real-time chat implementation.
- Add unit tests and CI configuration.
