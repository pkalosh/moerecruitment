from django import forms
from django.forms import ModelForm
from django.utils.translation import ugettext_lazy as _
<<<<<<< HEAD
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import *
# from dal import autocomplete
from functools import partial

User = get_user_model()
class SignupForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super(SignupForm, self).__init__(*args, **kwargs)
        self.fields['username'].label = False
    last_name = forms.CharField(max_length=35, label='Last Name')
    first_name = forms.CharField(max_length=35, label='Other Names', )
        

    def signup(self, request, user):
        user.email =self.cleaned_data['email']
        user.username=self.cleaned_data['email']
        user.last_name= self.cleaned_data['last_name']
        user.first_name =self.cleaned_data['first_name']
        user.is_applicant = True
        user.save()
=======
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from functools import partial
DateInput = partial(forms.DateInput, {'class': 'datepicker'})
from src.validators import *
from django.core.validators import MaxValueValidator, MinValueValidator
from django.core.validators import RegexValidator
from .signals import user_logged_in
from django.contrib.auth import authenticate, login
from django.urls import reverse
from users.models import *
from django.utils.safestring import mark_safe

INDETIFICATION=[
    ('ID',"ID"),
    ('PASSPORT',"PASSPORT"),
    ('REFUGEE PASS',"REFUGEE PASS")]


class ReactivateEmailForm(forms.Form):
    email = forms.EmailField()

    def clean_email(self):
        email = self.cleaned_data.get('email')
        qs = EmailActivation.objects.email_exists(email)
        if not qs.exists():
            register_link = reverse('register')
            msg = """This email does not exist, would you like to register?. click <a href="{link}"> Register</a>?
                        """.format(link=register_link)
            raise forms.ValidationError(mark_safe(msg))
        return email

class UserAdminCreationForm(forms.ModelForm):
    #form fro creating password, includes all fields plus repeated password field
    password1   = forms.CharField(label="password", widget=forms.PasswordInput)
    password2   = forms.CharField(label="Password Confirmation", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('email','first_name',)


    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Password do not match")
        return password2

    def save(self, commit=True):
        user = super(UserAdminCreationForm, self).save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user



class UserAdminChangeForm(forms.ModelForm):

    password = ReadOnlyPasswordHashField()

    class Meta:
        model = User
        fields = ('email','first_name', 'password', 'is_active')


    def clean_password(self):
        return self.initial['password']


class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput())

    def __init__(self, request, *args, **kwargs):
        self.request = request
        super(LoginForm, self).__init__(*args, **kwargs)

    def clean(self):
        request = self.request
        data = self.cleaned_data
        email = data.get('email')
        password = data.get('password')
        qs = User.objects.filter(email=email)



        user = authenticate(request, username=email, password=password)
        if user is None:
            raise  forms.ValidationError("Invalid Credentials")
        if user.verified_by:

            login(request, user)
            self.user = user

            user_logged_in.send(user.__class__, instance=user, request=request)
        
        return data


class RegisterForm(forms.ModelForm):
    #form fro creating password, includes all fields plus repeated password field
    password1   = forms.CharField(label="password", widget=forms.PasswordInput)
    password2   = forms.CharField(label="Password Confirmation", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = (
                    'first_name',
                    'last_name',
                    'email',

                    
                )


    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Password do not match")
        return password2

    def save(self, commit=True):
        user = super(RegisterForm, self).save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.is_active = False
        user.username = self.cleaned_data['email']
        user.is_applicant = True # you can send confirmation email
        # obj = EmailActivation.objects.create(user=user)
        # obj.send_activation_email()
        if commit:
            user.save()
        return user
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
