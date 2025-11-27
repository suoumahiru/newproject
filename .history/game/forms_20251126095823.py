from django import forms
from .models import Profile

class ContactForm(forms.Form):
    name = forms.CharField(label='お名前', max_length=100)
    email = forms.EmailField(label='メールアドレス')
    title = forms.CharField(label='件名', max_length=100)
    message = forms.CharField(label='メッセージ', widget=forms.Textarea)


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['icon']