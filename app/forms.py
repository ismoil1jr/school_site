from django import forms

class CommentForm(forms.Form):
    author = forms.CharField(max_length=100, label="Ismingiz")
    text = forms.CharField(widget=forms.Textarea, label="Izohingiz")