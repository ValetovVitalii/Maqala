from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Comment # Comment-ті де импорттауды ұмытпа

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Электронды пошта",
        widget=forms.EmailInput(attrs={'placeholder': 'example@mail.com'})
    )
    profile_picture = forms.ImageField(required=False, label="Профиль суреті")

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'profile_picture']

# Профильді өзгерту формасы
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'bio', 'profile_picture']
        labels = {
            'username': 'Пайдаланушы аты',
            'email': 'Электронды пошта',
            'bio': 'Мен туралы',
            'profile_picture': 'Профиль суреті'
        }

# Сенің views.py-да іздеп тұрған CommentForm класы
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        labels = {'text': ''}
        widgets = {
            'text': forms.Textarea(attrs={
                'placeholder': 'Пікіріңізді жазыңыз...',
                'rows': 3,
                'maxlength': 1000
            })
        }