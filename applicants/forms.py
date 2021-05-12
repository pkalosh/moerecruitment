from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from django.utils.translation import ugettext_lazy as _
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import *
from dal import autocomplete
from functools import partial
DateInput = partial(forms.DateInput, {'class': 'datepicker'})

class PersonalDetailForm(forms.ModelForm):
<<<<<<< HEAD
    birth_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    dismissed_from_position = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Have you ever been Dismissed ?")
    disability = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Do you have any disability or special needs as defined under the Disability Act?")
    arrested = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Have you ever been arrested, indicted, or summoned to appear in court as a defendant in a criminal proceeding, or convicted, fined, or imprisoned for the violation of any law?")
    serving = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Are you a Serving Officer(Working in Public Service?) ")
=======
    birth_date = forms.DateField(widget=DateInput())
    dismissed_from_position = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Have you ever been Dismissed ?")
    disability = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Do you have any disability or special needs as defined under the Disability Act?")
    arrested = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Have you ever been arrested, indicted, or summoned to appear in court as a defendant in a criminal proceeding, or convicted, fined, or imprisoned for the violation of any law?")
    #serving = forms.ChoiceField(choices=QUESTION,widget=forms.RadioSelect(),label="Are you a Serving Officer(Working in Public Service?) ")
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    
    class Meta:
        model = PersonalDetail
        exclude = ('applicant',)
        widgets = {
            'birth_date': forms.DateInput(attrs={'class':'birth_date'}),
        }

    

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['constituency'].queryset = Constituency.objects.none()
<<<<<<< HEAD
=======
        self.fields['ward'].queryset = Ward.objects.none()
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
        self.fields['birth_date'].label = 'Date of Birth'
        self.fields['tribe'].required = True


        if 'county' in self.data:
            try:
                county_id = int(self.data.get('county'))
                self.fields['constituency'].queryset = Constituency.objects.filter(county_id=county_id).order_by('constituent')
<<<<<<< HEAD
=======
                self.fields['ward'].queryset = Ward.objects.filter(county_id=county_id).order_by('ward')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            except (ValueError, TypeError):
                pass  # invalid input from the client; ignore and fallback to empty City queryset
        elif self.instance.pk:
            self.fields['constituency'].queryset = self.instance.county.constituency_set.order_by('constituent')
<<<<<<< HEAD
=======
            self.fields['ward'].queryset = self.instance.county.ward_set.order_by('ward')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
        # widgets = {
        #     'constituency': autocomplete.ModelSelect2(url='constituency-autocomplete', 
        #         attrs={'data-placeholder': 'Constituency ...',},
        #         ),
        #     'county_birth': autocomplete.ModelSelect2(url='county-autocomplete', 
        #         attrs={'data-placeholder': 'County ...',},
        #         ),

        # }

class AcademicQualificationForm(forms.ModelForm):
    class Meta:
        model = AcademicQualification
<<<<<<< HEAD
        exclude = ('applicant',)

class EmployemntForm(forms.ModelForm):
    start_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    end_date = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
=======
        exclude = ('applicant','vacancy')

class EmployemntForm(forms.ModelForm):
    start_date = forms.DateField(widget=DateInput())
    end_date = forms.DateField(widget=DateInput())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    
    class Meta:
        model = Employemnt
        exclude = ('applicant',)
        widgets = {
            'start_date': forms.DateInput(attrs={'class':'start_date'}),
            'end_date': forms.DateInput(attrs={'class':'end_date'}),
            'duties': forms.Textarea(attrs={'rows':3, }),
<<<<<<< HEAD
=======
            'exit_reason': forms.Textarea(attrs={'rows':3, }),
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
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
<<<<<<< HEAD
    date_of_current_appointment = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    effective_date_of_previous_appointment = forms.DateField(widget=DateInput(),help_text="MM/DD/YYYY")
    class Meta:
        model = PublicServant
        exclude = ('applicant',)
        widgets = {
            'date_of_current_appointment': forms.DateInput(attrs={'class':'date_of_current_appointment'}),
            'effective_date_of_previous_appointment': forms.DateInput(attrs={'class':'effective_date_of_previous_appointment'}),
        }



=======
    class Meta:
        model = PublicServant
        exclude = ('applicant',)



class DeclarationForm(forms.ModelForm):
    class Meta:
        model = Declaration
        exclude= ('applicant',)

>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
class StatutoryAttachmentForm(forms.ModelForm):
    class Meta:
        model = StatutoryAttachment
        exclude = ('applicant',)