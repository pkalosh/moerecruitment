
from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from django.utils.translation import ugettext_lazy as _
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from applicants.models import *
from dal import autocomplete
from functools import partial
DateInput = partial(forms.DateInput, {'class': 'datepicker'})
from django_summernote.admin import SummernoteModelAdmin
from django_summernote.widgets import SummernoteWidget, SummernoteInplaceWidget
from adminspanel.models import ScreeningTracking,Broadcast,Document
from .widgets import ClearableMultipleFilesInput
from .fields import MultipleFilesField
QUESTION=(
    ('YES', 'YES'),
    ('NO', 'NO'),
    )



class RejectForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
            super(RejectForm, self).__init__(*args, **kwargs)
            self.fields['reason'].required = True
    class Meta:
        model = ScreeningTracking
        fields =('reason',)


class PendingForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
            super(PendingForm, self).__init__(*args, **kwargs)
            self.fields['reason_pending'].required = True
    class Meta:
        model = ScreeningTracking
        fields =('reason_pending',)



class BroadcastForm(forms.ModelForm):
    class Meta:
        widgets = {
            'message': SummernoteWidget(),
            'bar': SummernoteInplaceWidget(),
        }
        model = Broadcast
        fields = ('cohort','recipient','subject','message')


class DocumentForm(forms.ModelForm):
    # doc = forms.FileField(widget=forms.ClearableFileInput(attrs={'multiple': True}))
    doc = MultipleFilesField(widget=ClearableMultipleFilesInput(attrs={'multiple': True}))
    class Meta:
        model = Document
        fields = ('doc',)