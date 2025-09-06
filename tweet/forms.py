from django import forms
from tweet.models import Tweet

class XForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['text', 'image']
