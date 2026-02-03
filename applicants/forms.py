from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import *
from dal import autocomplete
from functools import partial
DateInput = partial(forms.DateInput, {'class': 'datepicker'})
class PersonalDetailForm(forms.ModelForm):

    birth_date = forms.DateField(widget=DateInput())
    dismissed_from_position = forms.ChoiceField(
        choices=QUESTION,
        widget=forms.RadioSelect(),
        label="Have you ever been Dismissed ?"
    )
    disability = forms.ChoiceField(
        choices=QUESTION,
        widget=forms.RadioSelect(),
        label="Do you have any disability or special needs as defined under the Disability Act?"
    )
    arrested = forms.ChoiceField(
        choices=QUESTION,
        widget=forms.RadioSelect(),
        label="Have you ever been arrested, indicted, or summoned to appear in court as a defendant in a criminal proceeding, or convicted, fined, or imprisoned for the violation of any law?"
    )

    class Meta:
        model = PersonalDetail
        exclude = ('applicant',)
        widgets = {
            'birth_date': forms.DateInput(attrs={'class': 'birth_date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # 🔒 Default empty querysets
        self.fields['constituency'].queryset = Constituency.objects.none()
        self.fields['ward'].queryset = Ward.objects.none()

        self.fields['station_sub_county'].queryset = SubCounty.objects.none()
        self.fields['station_sub_county1'].queryset = SubCounty.objects.none()
        self.fields['station_sub_county2'].queryset = SubCounty.objects.none()

        # --------------------
        # HOME COUNTY
        # --------------------
        if 'county' in self.data:
            try:
                county_id = int(self.data.get('county'))
                self.fields['constituency'].queryset = Constituency.objects.filter(
                    county_id=county_id
                ).order_by('constituent')

                self.fields['ward'].queryset = Ward.objects.filter(
                    county_id=county_id
                ).order_by('ward')

            except (ValueError, TypeError):
                pass

        elif self.instance.pk and self.instance.county:
            self.fields['constituency'].queryset = Constituency.objects.filter(
                county=self.instance.county
            ).order_by('constituent')

            self.fields['ward'].queryset = Ward.objects.filter(
                county=self.instance.county
            ).order_by('ward')

        # --------------------
        # PLACEMENT 1
        # --------------------
        if 'placement_county' in self.data:
            try:
                county_id = int(self.data.get('placement_county'))
                self.fields['station_sub_county'].queryset = SubCounty.objects.filter(
                    county_id=county_id
                )
            except (ValueError, TypeError):
                pass

        elif self.instance.pk and self.instance.placement_county:
            self.fields['station_sub_county'].queryset = SubCounty.objects.filter(
                county=self.instance.placement_county
            )

        # --------------------
        # PLACEMENT 2
        # --------------------
        if 'placement_county1' in self.data:
            try:
                county_id = int(self.data.get('placement_county1'))
                self.fields['station_sub_county1'].queryset = SubCounty.objects.filter(
                    county_id=county_id
                )
            except (ValueError, TypeError):
                pass

        elif self.instance.pk and self.instance.placement_county1:
            self.fields['station_sub_county1'].queryset = SubCounty.objects.filter(
                county=self.instance.placement_county1
            )

        # --------------------
        # PLACEMENT 3
        # --------------------
        if 'placement_county2' in self.data:
            try:
                county_id = int(self.data.get('placement_county2'))
                self.fields['station_sub_county2'].queryset = SubCounty.objects.filter(
                    county_id=county_id
                )
            except (ValueError, TypeError):
                pass

        elif self.instance.pk and self.instance.placement_county2:
            self.fields['station_sub_county2'].queryset = SubCounty.objects.filter(
                county=self.instance.placement_county2
            )

class AcademicQualificationForm(forms.ModelForm):
    class Meta:
        model = AcademicQualification
        exclude = ('applicant','vacancy','subject_1','subject_2')

class SecQualificationForm(forms.ModelForm):
    class Meta:
        model = SecondaryQualification
        exclude = ('applicant','vacancy')

class EmployemntForm(forms.ModelForm):
    start_date = forms.DateField(widget=DateInput())
    end_date = forms.DateField(widget=DateInput())
    
    class Meta:
        model = Employemnt
        exclude = ('applicant',)
        widgets = {
            'start_date': forms.DateInput(attrs={'class':'start_date'}),
            'end_date': forms.DateInput(attrs={'class':'end_date'}),
            'duties': forms.Textarea(attrs={'rows':3, }),
            'exit_reason': forms.Textarea(attrs={'rows':3, }),
        }

class ProfessionalMembershipForm(forms.ModelForm):
    date_of_renewal = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    class Meta:
        model = ProfessionalMembership
        exclude = ('applicant',)
        widgets = {
            'date_of_renewal': forms.DateInput(attrs={'class':'date_of_renewal'}),
        }
       

class ProfessionalQualificationForm(forms.ModelForm):
    start_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    end_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    
    class Meta:
        model = ProfessionalQualification
        exclude = ('applicant','specialization')
        widgets = {
            'start_date': forms.DateInput(attrs={'class':'start_date'}),
            'end_date': forms.DateInput(attrs={'class':'end_date'}),
        }

class RelevantQualificationForm(forms.ModelForm):
    start_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    end_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    
    class Meta:
        model = RelevantQualification
        exclude = ('applicant',)
        widgets = {
            'start_date': forms.DateInput(attrs={'class':'start_date'}),
            'end_date': forms.DateInput(attrs={'class':'end_date'}),
        }


class RefereeForm(forms.ModelForm):
    class Meta:
        model = Referee
        exclude = ('applicant',)

class SkillsAndResponsbilitiesForm(forms.ModelForm):
    class Meta:
        model = SkillsAndResponsbilities
        exclude = ('applicant',)


class PublicServantForm(forms.ModelForm):
    class Meta:
        model = PublicServant
        exclude = ('applicant',)



class DeclarationForm(forms.ModelForm):
    class Meta:
        model = Declaration
        exclude= ('applicant',)

class StatutoryAttachmentForm(forms.ModelForm):
    class Meta:
        model = StatutoryAttachment
        exclude = ('applicant',)

class RejectForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
            super(RejectForm, self).__init__(*args, **kwargs)
            self.fields['reason'].required = True
    class Meta:
        model = ApplicationTrack
        fields =('reason',)


class PendingForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
            super(PendingForm, self).__init__(*args, **kwargs)
            self.fields['reason_pending'].required = True
    class Meta:
        model = ApplicationTrack
        fields =('reason_pending',)
