from django import forms
from .models import Listing, ListingImage

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ["title", "description", "price", "category", "location", "is_active"]
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter listing title",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Enter a detailed description",
                "rows": 4,
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter price",
            }),
            "category": forms.Select(attrs={
                "class": "form-select",
            }),
            "location": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter location",
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
        }


class ListingImageForm(forms.ModelForm):
    class Meta:
        model = ListingImage
        fields = ["image", "caption"]
        widgets = {
            "image": forms.ClearableFileInput(attrs={
                "class": "form-control",
            }),
            "caption": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter image caption (optional)",
            }),
        }
