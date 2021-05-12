from django.shortcuts import render, get_object_or_404
from django.contrib import messages
<<<<<<< HEAD
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect, Http404
=======
from django.conf import settings
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_text
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from mailer import send_mail
from django.utils.crypto import get_random_string
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.hashers import make_password
from django.contrib.auth import logout
from django.contrib.auth import get_user_model
<<<<<<< HEAD
User = get_user_model()
from .forms import (PersonalDetailForm,AcademicQualificationForm,EmployemntForm, 
                    ProfessionalMembershipForm,PublicServantForm,ProfessionalQualificationForm,RefereeForm,SkillsAndResponsbilitiesForm,StatutoryAttachmentForm)
=======
from users.models import User
from src.token_generator import account_activation_token

from .forms import (PersonalDetailForm,AcademicQualificationForm,EmployemntForm, 
                    ProfessionalMembershipForm,DeclarationForm,PublicServantForm,ProfessionalQualificationForm,RefereeForm,SkillsAndResponsbilitiesForm,StatutoryAttachmentForm)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
from django.http import JsonResponse
from django.template.loader import render_to_string
from .models import *
from django.forms.formsets import formset_factory
from django.forms.models import modelformset_factory
import datetime
from src import settings
<<<<<<< HEAD
today = datetime.datetime.today()
=======
from django.db.models import Q
from users.forms import RegisterForm
today = datetime.datetime.today()


>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
def index(request):
    vacancies = Vacancy.objects.filter(deadline__gt=today)
    return render(request,'applicants/openings.html',{'vacancies':vacancies})


# def check(request):
#     return render(request,'applicants/personal_details.html')
<<<<<<< HEAD
=======

def load_wards(request):
    county_id = request.GET.get('county')
    wards = Ward.objects.filter(county_id=county_id)
    return render(request, 'applicants/ward_dropdown_list_options.html', {'wards': wards})

>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
def load_constituencies(request):
    county_id = request.GET.get('county')
    constituencies = Constituency.objects.filter(county_id=county_id)
    return render(request, 'applicants/constituency_dropdown_list_options.html', {'constituencies': constituencies})

def cancel_application(request,id, pk):
    ApplicationTrack.objects.get(id=id,applicant__id=pk).delete()
    messages.add_message(request, messages.SUCCESS, 'You have successfully withdrwan your application. you can submit a new one')
<<<<<<< HEAD
    return HttpResponseRedirect('/my-applications/')
=======
    return HttpResponseRedirect('/applicants/my-applications/')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a


@login_required
def check(request):
    user = request.user
<<<<<<< HEAD
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 
    # elif user.applicationtrack:
    # 	return HttpResponseRedirect('/dashboard/') 
    # elif user.applicationtrack:
    elif user.is_applicant:
        return HttpResponseRedirect('/profile/')
=======
    if user.is_staff and user.is_active == True:
        return HttpResponseRedirect('/staffdashboard/') 

    elif user.is_applicant:
        if user.is_active == True:
            return HttpResponseRedirect('/applicants/profile/')
        else:
            return HttpResponseRedirect('/accounts/inactive/')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    else:
        raise Http404


<<<<<<< HEAD
# def profile(request):
#     user=request.user
#     if user.is_staff:
#         return HttpResponseRedirect('/staffdashboard/')
#     try:
#         PersonalDetail.objects.get() 	
#         return render(request,'applicants/profile.html', {})
#     except PersonalDetail.DoesNotExist:
#         return HttpResponseRedirect('/personal_detail/')
=======
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a


def personal_detail(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    try:
        details = PersonalDetail.objects.get(applicant=user)        
        if request.method == 'POST' and "saved" in request.POST:
            form=PersonalDetailForm(request.POST ,instance=details )
<<<<<<< HEAD
            if request.POST.get('serving') == 'YES':

                if form.is_valid():
                    form.save()
                    url = reverse('ps_serving')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
            elif request.POST.get('serving') == 'NO':
                if form.is_valid():
                    form.save()
                    url = reverse('profile')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
        if request.method == 'POST' and "proceed" in request.POST:
            form=PersonalDetailForm(request.POST ,instance=details )
            if request.POST.get('serving') == 'YES':
                if form.is_valid():
                    form.save()
                    url = reverse('ps_serving')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
            elif request.POST.get('serving') == 'NO':
                if form.is_valid():
                    form.save()
                    url = reverse('academic_details')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
       
=======

            if form.is_valid():
                form.save()
                url = reverse('applicants:profile')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
        if request.method == 'POST' and "proceed" in request.POST:
            form=PersonalDetailForm(request.POST ,instance=details )
            if form.is_valid():
                form.save()
                url = reverse('applicants:ps_serving')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
   
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
        else:
            form = PersonalDetailForm(instance=details)
    except:
        if request.method == 'POST' and "saved" in request.POST:
            form=PersonalDetailForm(request.POST)
<<<<<<< HEAD
            if request.POST.get('serving') == 'YES':
                if form.is_valid():
                    f=form.save(commit=False)
                    f.applicant=user
                    f.save()
                    url = reverse('ps_serving')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
            elif request.POST.get('serving') == 'NO':
                if form.is_valid():
                    f=form.save(commit=False)
                    f.applicant=user
                    f.save()
                    url = reverse('profile')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
        elif request.method == 'POST' and "proceed" in request.POST:
            form=PersonalDetailForm(request.POST)
            if request.POST.get('serving') == 'YES':
                if form.is_valid():
                    f=form.save(commit=False)
                    f.applicant=user
                    f.save()
                    url = reverse('ps_serving')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
            elif request.POST.get('serving') == 'NO':
                if form.is_valid():
                    f=form.save(commit=False)
                    f.applicant=user
                    f.save()
                    url = reverse('academic_details')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
=======
            if form.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:profile')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
        elif request.method == 'POST' and "proceed" in request.POST:
            form=PersonalDetailForm(request.POST)
            if form.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:ps_serving')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a

        else:
            form=PersonalDetailForm()
    return render(request,'applicants/personal_details.html', {'form':form})


@login_required
def ps_serving(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/')
<<<<<<< HEAD
    servant = PublicServant.objects.filter(applicant=user)
    form=PublicServantForm()
    if request.method == 'POST' and "saved" in request.POST:
        form=PublicServantForm(request.POST)
        if form.is_valid():# and appquestionform.is_valid():
            f=form.save(commit=False)
            f.applicant=user
            f.save()
            url = reverse('academic_details')
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form=PublicServantForm()
        
    return render(request,'applicants/ps-serving.html',{'form':form,'qualifications':servant})
=======
    try:
        servant = PublicServant.objects.get(applicant_id=user.id)
        form=PublicServantForm(instance=servant)
        if request.method == 'POST' and "saved" in request.POST:
            form=PublicServantForm(request.POST, instance=servant)
            if form.is_valid():# and appquestionform.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:academic_details')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
            if request.method == 'POST' and "proceed" in request.POST:
                form=PublicServantForm(request.POST, instance=servant)
                if form.is_valid():# and appquestionform.is_valid():
                    f=form.save(commit=False)
                    f.applicant=user
                    f.save()
                    url = reverse('applicants:academic_details')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
       
        else:
            form=PublicServantForm(instance=servant)
    except:
        form=PublicServantForm()
        if request.method == 'POST' and "saved" in request.POST:
            form=PublicServantForm(request.POST)
            if form.is_valid():# and appquestionform.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:academic_details')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
            if request.method == 'POST' and "proceed" in request.POST:
                form=PublicServantForm(request.POST)
                if form.is_valid():# and appquestionform.is_valid():
                    f=form.save(commit=False)
                    f.applicant=user
                    f.save()
                    url = reverse('applicants:academic_details')
                    messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                    return HttpResponseRedirect(url)
       
        else:
            form=PublicServantForm()
        
    return render(request,'applicants/ps-serving.html',{'form':form})
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a


@login_required
def academic_details(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/')
    qualifications = AcademicQualification.objects.filter(applicant=user)
    form=AcademicQualificationForm()
    if request.method == 'POST' and "added" in request.POST:
        form=AcademicQualificationForm(request.POST)
<<<<<<< HEAD
        print(request.POST)
=======

>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
        if form.is_valid():# and appquestionform.is_valid():
            f=form.save(commit=False)
            f.applicant=user
            f.save()
<<<<<<< HEAD
            url = reverse('academic_details')
=======
            url = reverse('applicants:academic_details')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form=AcademicQualificationForm()
        
    return render(request,'applicants/academic-details.html',{'form':form,'qualifications':qualifications})
   

@login_required
def update_academic(request, pk):
    qualification = get_object_or_404(AcademicQualification, pk=pk)
    if request.method == 'POST':
        form = AcademicQualificationForm(request.POST, instance=qualification)
    else:
        form = AcademicQualificationForm(instance=qualification)
    return save_academic_form(request, form,  'applicants/partial_academic_update.html')

@login_required
def delete_academic(request, pk):
	user =request.user
	qualification = get_object_or_404(AcademicQualification, pk=pk)
	data = dict()
	if request.method == 'POST':
		qualification.delete()
		data['form_is_valid'] = True  # This is just to play along with the existing code
		qualifications = AcademicQualification.objects.filter(applicant=user)
		data['html_book_list'] = render_to_string('applicants/partial_academic_list.html', {
		    'qualifications': qualifications
		})
	else:
		context = {'qualification': qualification,}
		data['html_form'] = render_to_string('applicants/partial_academic_delete.html',
		    context,
		    request=request,
		)
	return JsonResponse(data)
@login_required
def add_academic(request):
    if request.method == 'POST':
        form = AcademicQualificationForm(request.POST)
    else:
        form = AcademicQualificationForm()
    return save_academic_form(request, form, 'applicants/partial_academic_create.html')

def save_academic_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            qualifications = AcademicQualification.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/partial_academic_list.html', {
                'qualifications': qualifications
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)


@login_required
def employment_history(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    employments = Employemnt.objects.filter(applicant=user)
    if request.method == 'POST' and 'added' in request.POST:
        form=EmployemntForm(request.POST)
        if form.is_valid():
            em=form.save(commit=False)
            em.applicant =user
            em.save() 
<<<<<<< HEAD
            url = reverse('employment_history')
=======
            url = reverse('applicants:employment_history')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form = EmployemntForm()
    return render(request,'applicants/employment/employment-history.html',{'employments':employments,'form':form})


@login_required
def add_employment(request):
    if request.method == 'POST':
        form = EmployemntForm(request.POST)
    else:
        form = EmployemntForm()
    return save_employment_form(request, form, 'applicants/employment/partial_employment_create.html')


@login_required
def update_employment(request, pk):
    employment = get_object_or_404(Employemnt, pk=pk)
    if request.method == 'POST':
        form = EmployemntForm(request.POST, instance=employment)
    else:
        form = EmployemntForm(instance=employment)
    return save_employment_form(request, form,  'applicants/employment/partial_employment_update.html')

@login_required
def delete_employment(request, pk):
	user =request.user
	employment = get_object_or_404(Employemnt, pk=pk)
	data = dict()
	if request.method == 'POST':
		employment.delete()
		data['form_is_valid'] = True  # This is just to play along with the existing code
		employments = Employemnt.objects.filter(applicant=user)
		data['html_book_list'] = render_to_string('applicants/employment/partial_employment_list.html', {
		    'employments': employments
		})
	else:
		context = {'employment': employment,}
		data['html_form'] = render_to_string('applicants/employment/partial_employment_delete.html',
		    context,
		    request=request,
		)
	return JsonResponse(data)
def save_employment_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            employments = Employemnt.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/employment/partial_employment_list.html', {
                'employments': employments
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)

#abilities, duties responsibilities


@login_required
def duties_abilities(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/')     
<<<<<<< HEAD
    abilities = SkillsAndResponsbilities.objects.filter(applicant=user)
    if request.method == 'POST' and 'added' in request.POST:
        form=SkillsAndResponsbilitiesForm(request.POST)
        if form.is_valid():
            em=form.save(commit=False)
            em.applicant =user
            em.save() 
            url = reverse('duties_abilities')
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form = SkillsAndResponsbilitiesForm()
    return render(request,'applicants/employment/skills.html',{'abilities':abilities,'form':form})
=======
    try:
        abilities = SkillsAndResponsbilities.objects.get(applicant_id=user.id)
        form=SkillsAndResponsbilitiesForm(instance=abilities)
        if request.method == 'POST' and "added" in request.POST:
            form=SkillsAndResponsbilitiesForm(request.POST, instance=abilities)
            if form.is_valid():# and appquestionform.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:referees')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
        if request.method == 'POST' and "proceed" in request.POST:
            form=SkillsAndResponsbilitiesForm(request.POST, instance=abilities)
            if form.is_valid():# and appquestionform.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:referees')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
   
        else:
            form=SkillsAndResponsbilitiesForm(instance=abilities)
    except:
        form=SkillsAndResponsbilitiesForm()
        if request.method == 'POST' and "added" in request.POST:
            form=SkillsAndResponsbilitiesForm(request.POST)
            if form.is_valid():# and appquestionform.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:referees')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
        if request.method == 'POST' and "proceed" in request.POST:
            form=SkillsAndResponsbilitiesForm(request.POST)
            if form.is_valid():# and appquestionform.is_valid():
                f=form.save(commit=False)
                f.applicant=user
                f.save()
                url = reverse('applicants:referees')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)
   
        else:
            form=SkillsAndResponsbilitiesForm()


    return render(request,'applicants/employment/skills.html',{'form':form})
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a


@login_required
def add_duties_abilities(request):
    if request.method == 'POST':
        form = SkillsAndResponsbilitiesForm(request.POST)
    else:
        form = SkillsAndResponsbilitiesForm()
    return save_duties_abilities_form(request, form, 'applicants/employment/partial_duties_abilities_create.html')


@login_required
def update_duties_abilities(request, pk):
    employment = get_object_or_404(SkillsAndResponsbilities, pk=pk)
    if request.method == 'POST':
        form = SkillsAndResponsbilitiesForm(request.POST, instance=employment)
    else:
        form = SkillsAndResponsbilitiesForm(instance=employment)
    return save_duties_abilities_form(request, form,  'applicants/employment/partial_duties_abilities_update.html')

@login_required
def delete_duties_abilities(request, pk):
    user =request.user
    employment = get_object_or_404(SkillsAndResponsbilities, pk=pk)
    data = dict()
    if request.method == 'POST':
        employment.delete()
        data['form_is_valid'] = True  # This is just to play along with the existing code
        employments = SkillsAndResponsbilities.objects.filter(applicant=user)
        data['html_book_list'] = render_to_string('applicants/employment/partial_duties_abilities_list.html', {
            'employments': employments
        })
    else:
        context = {'employment': employment,}
        data['html_form'] = render_to_string('applicants/employment/partial_duties_abilities_delete.html',
            context,
            request=request,
        )
    return JsonResponse(data)
def save_employment_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            employments = SkillsAndResponsbilities.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/employment/partial_duties_abilities_list.html', {
                'employments': employments
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)








@login_required
def professional_membership(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    memberships = ProfessionalMembership.objects.filter(applicant=user)
    if request.method == 'POST' and 'added' in request.POST:
        form=ProfessionalMembershipForm(request.POST)
        if form.is_valid():
            em=form.save(commit=False)
            em.applicant =user
            em.save() 
<<<<<<< HEAD
            url = reverse('professional_membership')
=======
            url = reverse('applicants:professional_membership')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form = ProfessionalMembershipForm()
    return render(request,'applicants/membership/membership.html',{'memberships':memberships,'form':form})



@login_required
def add_membership(request):
    if request.method == 'POST':
        form = ProfessionalMembershipForm(request.POST)
    else:
        form = ProfessionalMembershipForm()
    return save_memberships_form(request, form, 'applicants/membership/partial_membership_create.html')


@login_required
def update_membership(request, pk):
    membership = get_object_or_404(ProfessionalMembership, pk=pk)
    if request.method == 'POST':
        form = ProfessionalMembershipForm(request.POST, instance=membership)
    else:
        form = ProfessionalMembershipForm(instance=membership)
    return save_membership_form(request, form,  'applicants/membership/partial_membership_update.html')

@login_required
def delete_membership(request, pk):
	user =request.user
	membership = get_object_or_404(ProfessionalMembership, pk=pk)
	data = dict()
	if request.method == 'POST':
		membership.delete()
		data['form_is_valid'] = True  # This is just to play along with the existing code
		memberships = ProfessionalMembership.objects.filter(applicant=user)
		data['html_book_list'] = render_to_string('applicants/membership/partial_membership_list.html', {
		    'memberships': memberships
		})
	else:
		context = {'membership': membership,}
		data['html_form'] = render_to_string('applicants/membership/partial_membership_delete.html',
		    context,
		    request=request,
		)
	return JsonResponse(data)
def save_membership_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            memberships = ProfessionalMembership.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/membership/partial_membership_list.html', {
                'memberships': memberships
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)


@login_required
def professional_qualifications(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    professionals = ProfessionalQualification.objects.filter(applicant=user)
    if request.method == 'POST' and 'added' in request.POST:
        form=ProfessionalQualificationForm(request.POST, request.FILES)
        if form.is_valid():
            em=form.save(commit=False)
            em.applicant =user
            em.save() 
<<<<<<< HEAD
            url = reverse('professional_qualifications')
=======
            url = reverse('applicants:professional_qualifications')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form = ProfessionalQualificationForm()
    return render(request,'applicants/professional/professional.html',{'professionals':professionals,'form':form})



@login_required
def add_professional(request):
    if request.method == 'POST':
        form = ProfessionalQualificationForm(request.POST, request.FILES)
    else:
        form = ProfessionalQualificationForm()
    return save_professionals_form(request, form, 'applicants/professional/partial_professional_create.html')


@login_required
def update_professional(request, pk):
    professional = get_object_or_404(ProfessionalQualification, pk=pk)
    if request.method == 'POST':
        form = ProfessionalQualificationForm(request.POST, request.FILES,instance=professional)
    else:
        form = ProfessionalQualificationForm(instance=professional)
    return save_professional_form(request, form,  'applicants/professional/partial_professional_update.html')

@login_required
def delete_professional(request, pk):
	user =request.user
	professional = get_object_or_404(ProfessionalQualification, pk=pk)
	data = dict()
	if request.method == 'POST':
		professional.delete()
		data['form_is_valid'] = True  # This is just to play along with the existing code
		professionals = ProfessionalQualification.objects.filter(applicant=user)
		data['html_book_list'] = render_to_string('applicants/professional/partial_professional_list.html', {
		    'professionals': professionals
		})
	else:
		context = {'professional': professional,}
		data['html_form'] = render_to_string('applicants/professional/partial_professional_delete.html',
		    context,
		    request=request,
		)
	return JsonResponse(data)
def save_professional_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            professionals = ProfessionalQualification.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/professional/partial_professional_list.html', {
                'professionals': professionals
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)

@login_required
def referees(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    referees = Referee.objects.filter(applicant=user)
<<<<<<< HEAD
    if request.method == 'POST' and 'added' in request.POST:
        form=RefereeForm(request.POST)
        if form.is_valid():
            em=form.save(commit=False)
            em.applicant =user
            em.save() 
            url = reverse('referees')
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form = RefereeForm()
=======
    form=RefereeForm()
    if len(referees) < 2:

        if request.method == 'POST' and 'added' in request.POST:
            form=RefereeForm(request.POST)
            if form.is_valid():
                em=form.save(commit=False)
                em.applicant =user
                em.save() 
                url = reverse('applicants:referees')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                return HttpResponseRedirect(url)

        elif request.method == 'POST' and 'proceed' in request.POST:
            form=RefereeForm(request.POST)
            if form.is_valid():
                em=form.save(commit=False)
                em.applicant =user
                em.save() 
                url = reverse('applicants:referees')
                messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
                messages.add_message(request, messages.SUCCESS, 'Add another Referee before proceeding to the next level')
                return HttpResponseRedirect(url)
    elif len(referees) == 2:
        url = reverse('applicants:documents')
        messages.add_message(request, messages.WARNING, 'You have already submitted 2 referees, delete or update one of the records or proceed to the next step')
        return render(request,'applicants/referee/referee.html',{'referees':referees,'form':form,'url':url})
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    return render(request,'applicants/referee/referee.html',{'referees':referees,'form':form})



@login_required
def add_referee(request):
    if request.method == 'POST':
        form = RefereeForm(request.POST)
    else:
        form = RefereeForm()
    return save_referees_form(request, form, 'applicants/referee/partial_referee_create.html')


@login_required
def update_referee(request, pk):
    referee = get_object_or_404(Referee, pk=pk)
    if request.method == 'POST':
        form = RefereeForm(request.POST, instance=referee)
    else:
        form = RefereeForm(instance=referee)
    return save_referee_form(request, form,  'applicants/referee/partial_referee_update.html')

@login_required
def delete_referee(request, pk):
	user =request.user
	referee = get_object_or_404(Referee, pk=pk)
	data = dict()
	if request.method == 'POST':
		referee.delete()
		data['form_is_valid'] = True  # This is just to play along with the existing code
		referees = Referee.objects.filter(applicant=user)
		data['html_book_list'] = render_to_string('applicants/referee/partial_referee_list.html', {
		    'referees': referees
		})
	else:
		context = {'referee': referee,}
		data['html_form'] = render_to_string('applicants/referee/partial_referee_delete.html',
		    context,
		    request=request,
		)
	return JsonResponse(data)
def save_referee_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            referees = Referee.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/referee/partial_referee_list.html', {
                'referees': referees
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)



@login_required
def documents(request):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    documents = StatutoryAttachment.objects.filter(applicant=user)
    if request.method == 'POST' and 'added' in request.POST:
        form=StatutoryAttachmentForm(request.POST, request.FILES)
        if form.is_valid():
            em=form.save(commit=False)
            em.applicant =user
            em.save() 
<<<<<<< HEAD
            url = reverse('documents')
=======
            url = reverse('applicants:documents')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            messages.add_message(request, messages.SUCCESS, 'Data saved successfully')
            return HttpResponseRedirect(url)
    else:
        form = StatutoryAttachmentForm()
    return render(request,'applicants/documents/documents.html',{'documents':documents,'form':form})




@login_required
def delete_document(request, pk):
	user =request.user
	document = get_object_or_404(StatutoryAttachment, pk=pk)
	data = dict()
	if request.method == 'POST':
		document.delete()
		data['form_is_valid'] = True  # This is just to play along with the existing code
		documents = StatutoryAttachment.objects.filter(applicant=user)
		data['html_book_list'] = render_to_string('applicants/documents/partial_documents_list.html', {
		    'documents': documents
		})
	else:
		context = {'document': document,}
		data['html_form'] = render_to_string('applicants/documents/partial_documents_delete.html',
		    context,
		    request=request,
		)
	return JsonResponse(data)
def save_document_form(request, form, template_name):
    data = dict()
    user = request.user
    if request.method == 'POST':
        if form.is_valid():
            f=form.save(commit=False)
            f.applicant = user
            
            f.save()
            data['form_is_valid'] = True
            documents = StatutoryAttachment.objects.filter(applicant=user)
            data['html_book_list'] = render_to_string('applicants/documents/partial_documents_list.html', {
                'documents': documents
            })
        else:
            data['form_is_valid'] = False
    context = {'form': form}
    data['html_form'] = render_to_string(template_name, context, request=request)
    return JsonResponse(data)

<<<<<<< HEAD
=======
@login_required
def positions(request):
    user = request.user
    pos = Vacancy.objects.filter((Q(deadline__gt=today)))
    form = DeclarationForm()
    if request.method == 'POST' and len(request.POST.getlist('position')) == 0:
        messages.add_message(request, messages.WARNING, "Kindly select one of the active positions")
    elif request.method == 'POST' and len(request.POST.getlist('position')) > 0:

        positions = request.POST.getlist('position')
        dec = request.POST.get('declare')
        if dec == 'on' and len(positions) == 0:
            messages.add_message(request, messages.WARNING, "Kindly select one of the active positions")
        elif dec == 'on' and len(positions) > 0:
            for pos in positions:
                vacancy = Vacancy.objects.get(id=int(pos))
                if ApplicationTrack.objects.filter(applicant=user, vacancy=vacancy).exists():
                    messages.add_message(request, messages.WARNING, 'You have already applied for this position')
                    return HttpResponseRedirect('/applicants/positions/')
                if not PersonalDetail.objects.filter(applicant=user).exists():
                    messages.add_message(request, messages.WARNING, 'You must update your personal details before proceeding')
                    return HttpResponseRedirect('/applicants/profile/')
                if not AcademicQualification.objects.filter(applicant=user).exists():
                    messages.add_message(request, messages.WARNING, 'You must update your academic qualifications before proceeding')
                    return HttpResponseRedirect('/applicants/academic-details/')
                if not Employemnt.objects.filter(applicant=user).exists():
                    messages.add_message(request, messages.WARNING, 'You must update your employment history before proceeding')
                    return HttpResponseRedirect('/applicants/employment-history/')
                if not Referee.objects.filter(applicant=user).count() == 2:
                    messages.add_message(request, messages.WARNING, 'You must have minimum of  two referee details uploaded before proceeding')
                    return HttpResponseRedirect('/applicants/referees/')
                if not StatutoryAttachment.objects.filter(applicant=user).exists():
                    messages.add_message(request, messages.WARNING, 'You must upload  your statutory documents before proceeding')
                    return HttpResponseRedirect('/applicants/documents/')
                import uuid 
                s ="M.O.E"
                x =uuid.uuid4().hex[:6].upper()
                xx =s+x
                ApplicationTrack.objects.create(applicant=user, vacancy=vacancy, reference=xx)
                messages.add_message(request, messages.SUCCESS, "You have Successfully submitted Your application(s) for selected position(s)")
            return HttpResponseRedirect('/applicants/my-applications/')
        else:
            messages.add_message(request, messages.WARNING, "Kindly check declaration checkbox ")

    return render(request, 'applicants/positions.html', {'pos':pos, 'form':form})


# @login_required
# def declaration(request):
#     user=request.user
#     if user.is_staff:
#         return HttpResponseRedirect('/staffdashboard/')
#     if request.method == 'POST' and 'added' in request.POST:
#         form=DeclarationForm(request.POST, request.FILES)
#         if form.is_valid():
#             em=form.save(commit=False)
#             em.applicant =user
#             em.save() 
#             url = reverse('/')
#             messages.add_message(request, messages.SUCCESS, 'You have successfully submitted your application')
#             return HttpResponseRedirect(url)
#     else:
#         form = DeclarationForm()
#     return render(request,'applicants/declaration.html',{'form':form})
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a


@login_required
def complete(request, slug,id):
    user=request.user
    if user.is_staff:
        return HttpResponseRedirect('/staffdashboard/') 	
    vacancy = Vacancy.objects.get(slug =slug,id=id)
    try:
        Vacancy.objects.filter((Q(active=False)|Q(deadline__lt=today))).get(slug=slug,id=id)
        messages.add_message(request, messages.WARNING, 'Application Has been closed')
        return HttpResponseRedirect('/')
    except:
        pass
    if ApplicationTrack.objects.filter(applicant=user, vacancy=vacancy).exists():
        messages.add_message(request, messages.WARNING, 'You have already applied for this position')
<<<<<<< HEAD
        return HttpResponseRedirect('/')
    if not PersonalDetail.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your personal details before proceeding')
        return HttpResponseRedirect('/profile/')
    if not AcademicQualification.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your academic qualifications before proceeding')
        return HttpResponseRedirect('/academic-details/')
    if not Employemnt.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your employment history before proceeding')
        return HttpResponseRedirect('/employment-history/')
    if not Referee.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your referees details before proceeding')
        return HttpResponseRedirect('/referees/')
    if not StatutoryAttachment.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must upload  your statutory documents before proceeding')
        return HttpResponseRedirect('/documents/')
=======
        return HttpResponseRedirect('/applicants/positions/')
    if not PersonalDetail.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your personal details before proceeding')
        return HttpResponseRedirect('/applicants/profile/')
    if not AcademicQualification.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your academic qualifications before proceeding')
        return HttpResponseRedirect('/applicants/academic-details/')
    if not Employemnt.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your employment history before proceeding')
        return HttpResponseRedirect('/applicants/employment-history/')
    if not Referee.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must update your referees details before proceeding')
        return HttpResponseRedirect('/applicants/referees/')
    if not StatutoryAttachment.objects.filter(applicant=user).exists():
        messages.add_message(request, messages.WARNING, 'You must upload  your statutory documents before proceeding')
        return HttpResponseRedirect('/applicants/documents/')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    import uuid 
    s ="M.O.E"
    x =uuid.uuid4().hex[:6].upper()
    xx =s+x
    ApplicationTrack.objects.create(applicant=user, vacancy=vacancy, reference=xx)
    # template_html = 'email/complete.html'
    # template_text = 'email/complete.txt'
    # name= user.first_name
    # subject= "Application successfully"
    # email=user.email
    # from_email = settings.DEFAULT_FROM_EMAIL
    # text_content = render_to_string(template_text, {"subject":subject,
    #             'email':email,'name':name,'reference':xx})
    # html_content = render_to_string(template_html, {"subject":subject,
    #             'email':email,'name':name,'reference':xx})
    # mail.send(
    #     [email],
    #     from_email,
    #         subject=subject,
    #     html_message=html_content,
    #     )
    messages.add_message(request, messages.SUCCESS, 'You have successfully submitted your application')

<<<<<<< HEAD
    return HttpResponseRedirect('/')
=======
    return HttpResponseRedirect('/applicants/positions/')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a


@login_required()
def my_applications(request):
	user = request.user
	applications = ApplicationTrack.objects.filter(applicant=user).order_by('-id')
	return render(request,'applicants/my_applications.html',{'applications':applications})
