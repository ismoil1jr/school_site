from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author', 'text']
        widgets = {
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ismingiz',
                'required': True
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Izohingizni yozing...',
                'rows': 4,
                'required': True
            }),
        }
        labels = {
            'author': 'Ismingiz',
            'text': 'Izoh',
        }

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ismingiz',
            'required': True
        })
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email manzilingiz'
        })
    )
    phone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+998 __ ___ __ __',
            'required': True
        })
    )
    subject = forms.ChoiceField(
        choices=[
            ('question', 'Savol'),
            ('suggestion', 'Taklif'),
            ('feedback', 'Fikr-mulohaza'),
            ('other', 'Boshqa')
        ],
        widget=forms.Select(attrs={
            'class': 'form-control',
            'required': True
        })
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Xabaringizni yozing...',
            'rows': 5,
            'required': True
        })
    )