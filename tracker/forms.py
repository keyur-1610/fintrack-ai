from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Transaction


# ==========================
# Transaction Form
# ==========================
class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['amount', 'category', 'transaction_type', 'date', 'description']
        widgets = {
            'amount': forms.NumberInput(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
            'category': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
            'transaction_type': forms.Select(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black',
                'rows': 3
            }),
        }


# ==========================
# Custom Signup Form
# ==========================
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'w-full px-3 py-2 rounded-lg text-black'
            }),
        }