from django import forms
from django.forms import ModelForm
from .models import *
RECOMENDCOICE=(
	('RECOMMEND', 'RECOMMEND'),
	('NOT RECOMMENDED', 'NOT RECOMMENDED'),
	)
class CompleteInterViewForm(forms.ModelForm):
	recommended = forms.ChoiceField(choices=RECOMENDCOICE, widget=forms.RadioSelect())
	class Meta:
		model = IntervieTracking
		exclude = ('applicant','interviewer','groomed','communication','date','cohort')
