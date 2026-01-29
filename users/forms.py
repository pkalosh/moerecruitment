from django import forms
from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from functools import partial
from django.urls import reverse
from django.contrib.auth import authenticate, login
from django.utils.safestring import mark_safe

from users.models import User, EmailActivation
from .signals import user_logged_in

DateInput = partial(forms.DateInput, {'class': 'datepicker'})

INDETIFICATION = [
    ('ID', "ID"),
    ('PASSPORT', "PASSPORT"),
    ('REFUGEE PASS', "REFUGEE PASS")
]


class ReactivateEmailForm(forms.Form):
    email = forms.EmailField()

    def clean_email(self):
        email = self.cleaned_data.get('email')
        qs = EmailActivation.objects.email_exists(email)
        if not qs.exists():
            register_link = reverse('register')
            msg = mark_safe(
                f'This email does not exist. Would you like to register? '
                f'Click <a href="{register_link}">Register</a>.'
            )
            raise ValidationError(msg)
        return email


class UserAdminCreationForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Password Confirmation", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('email', 'first_name',)

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords do not match")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class UserAdminChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField()

    class Meta:
        model = User
        fields = ('email', 'first_name', 'password', 'is_active')

    def clean_password(self):
        return self.initial['password']


class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput())

    def __init__(self, request, *args, **kwargs):
        self.request = request
        super().__init__(*args, **kwargs)

    def clean(self):
        data = self.cleaned_data
        email = data.get('email')
        password = data.get('password')
        user = authenticate(self.request, username=email, password=password)

        if user is None:
            raise ValidationError("Invalid credentials")

        if getattr(user, 'verified_by', None):
            # Log in the user
            login(self.request, user)
            self.user = user

            # Trigger custom signal
            user_logged_in.send(sender=user.__class__, instance=user, request=self.request)

        return data


class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Password Confirmation", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords do not match")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.is_active = True
        user.username = self.cleaned_data['email']
        user.is_applicant = True
        if commit:
            user.save()
        return user

    # ⚡ REQUIRED FOR DJANGO ALLAUTH
    def signup(self, request, user):
        """
        Called by Allauth after creating the user.
        Sets additional fields and saves the user.
        """
        user.first_name = self.cleaned_data.get('first_name')
        user.last_name = self.cleaned_data.get('last_name')
        user.username = self.cleaned_data.get('email')
        user.is_active = True
        user.is_applicant = True
        user.set_password(self.cleaned_data['password1'])
        user.save()
        return user
