from django import forms
from django.forms import ModelForm
from django.utils.translation import ugettext_lazy as _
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