from django import forms
from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError
from functools import partial

from django_summernote.widgets import SummernoteWidget, SummernoteInplaceWidget
from adminspanel.models import ScreeningTracking, Broadcast, Document
from .widgets import ClearableMultipleFilesInput
from .fields import MultipleFilesField  # your custom field

DateInput = partial(forms.DateInput, {'class': 'datepicker'})

QUESTION = (
    ('YES', 'YES'),
    ('NO', 'NO'),
)


class RejectForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['reason'].required = True

    class Meta:
        model = ScreeningTracking
        fields = ('reason',)


class PendingForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['reason_pending'].required = True

    class Meta:
        model = ScreeningTracking
        fields = ('reason_pending',)


class BroadcastForm(forms.ModelForm):
    class Meta:
        model = Broadcast
        fields = ('cohort', 'recipient', 'subject', 'message')
        widgets = {
            'message': SummernoteWidget(),
            'bar': SummernoteInplaceWidget(),
        }


class DocumentForm(forms.ModelForm):
    doc = MultipleFilesField(widget=ClearableMultipleFilesInput(attrs={'multiple': True}))

    class Meta:
        model = Document
        fields = ('doc',)
