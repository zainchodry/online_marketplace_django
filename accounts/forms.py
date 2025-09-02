from django import forms
from . models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User



class RegisterForm(UserCreationForm):
    username = forms.CharField(label = 'Full Name', widget = forms.TextInput(attrs = {'class':'form-control'}))
    email = forms.EmailField(label = 'Email', widget = forms.EmailInput(attrs = {'class':'form-control'}))
    password1 = forms.CharField(label = 'Password', widget = forms.PasswordInput(attrs = {'class':'form-control'}))
    password2 = forms.CharField(label = 'Confirm-Password', widget = forms.PasswordInput(attrs = {'class':'form-control'}))


    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']





class LoginForm(AuthenticationForm):
    username = forms.CharField(label = 'Email', widget = forms.EmailInput(attrs = {'class':'form-control'}))
    password = forms.CharField(label = 'PAssword', widget=forms.PasswordInput(attrs = {'class':'form-control'}))



    def clean(self):   
        email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        try:
            user = User.objects.get(email=email)
            self.cleaned_data['username'] = user.username

        except User.DoesNotExist:
            raise forms.ValidationError("Invalid Email or Password")

        return super().clean()





class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("phone","bio","city","avatar")


        widgets = {
        'phone': forms.TextInput(attrs={'class': 'form-control'}),
        'bio': forms.Textarea(attrs={'class': 'form-control'}),
        'city': forms.TextInput(attrs={'class': 'form-control'}),
        'avatar': forms.FileInput(attrs={'class': 'form-file-input'})
    }


        labels = {
            'phone':'Phone',
            'bio': 'Bio',
            'city': 'City',
            'avatar': 'Avatar'
        }


        