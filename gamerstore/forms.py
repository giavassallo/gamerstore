from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Store, Product


# form for vendor registration in app
class VendorRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user_type = 'vendor'
        if commit:
            user.save()
        return user


# form for buyer registration in app
class BuyerRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user_type = 'buyer'
        if commit:
            user.save()
        return user


# form for new stores in app
class StoreForm(forms.ModelForm):
    class Meta:
        model = Store
        fields = ['name', 'description', 'image']


# form for new products in app
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'stock', 'image']
