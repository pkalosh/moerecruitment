from django.conf import settings
from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.contrib.auth.decorators import login_required, user_passes_test
from applicants.models import Vacancy,ApplicationTrack,PersonalDetail, County
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
<<<<<<< HEAD
=======
from django.core.mail import get_connection, EmailMultiAlternatives
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
try:
    from django.utils import simplejson as json
except ImportError:
    import json
import os
from django.db.models import Count
from django.http import JsonResponse
from django.template.loader import render_to_string
import random
import string
from django.contrib.auth import get_user_model
User = get_user_model()
from .forms import RejectForm, PendingForm,BroadcastForm,DocumentForm
import datetime
today = datetime.datetime.today()
from .models import *
from django.db.models import Q 
from interviews.models import InterviewsScore
@login_required
def staffdashboard(request):
	user = request.user
	if not user.is_staff:
		raise Http404 
	
	jobs= Vacancy.objects.filter(job_process_completed=False)
	return render(request,'staff/index.html',{'jobs':jobs})


@login_required
def jobdashboard(request,id,slug):
	user = request.user
	job = Vacancy.objects.get(id=id)
	if not user.is_staff:
		raise Http404 
	complete = ApplicationTrack.objects.filter(vacancy=job).count()
	female = ApplicationTrack.objects.filter(vacancy=job,applicant__personaldetail__gender="FEMALE").count()
	male = ApplicationTrack.objects.filter(vacancy=job,applicant__personaldetail__gender="MALE").count()
	disabled = ApplicationTrack.objects.filter(vacancy=job,applicant__applicantquestion__disability="YES").count()
	
	shortlisted = ApplicationTrack.objects.filter(vacancy=job,shortlistingcompleted=True).count()
	confirmed = ApplicationTrack.objects.filter(vacancy=job,confirmed=True).count()
	rejected = ApplicationTrack.objects.filter(vacancy=job,rejected=True).count()
	pending = ApplicationTrack.objects.filter(vacancy=job,pending=True).count()
	screened = ApplicationTrack.objects.filter(vacancy=job,	screened_recommended=True).count()
	
	verified =ApplicationTrack.objects.filter(vacancy=job,verified=True).count()
	selected =ApplicationTrack.objects.filter(vacancy=job,selected=True).count()
	buffered =ApplicationTrack.objects.filter(vacancy=job,buffered=True).count()
	available =ApplicationTrack.objects.filter(vacancy=job,available=True).count()
	interviewed =ApplicationTrack.objects.filter(vacancy=job,interviewed=True).count()
	female1 = ApplicationTrack.objects.filter(vacancy=job,applicant__personaldetail__gender="FEMALE",interviewed=True).count()
	male1 = ApplicationTrack.objects.filter(vacancy=job,applicant__personaldetail__gender="MALE",interviewed=True).count()
	available =ApplicationTrack.objects.filter(vacancy=job,available=True).count()
	
	
	data=PersonalDetail.objects.values('county','county__county').filter(applicant__applicationtrack__vacancy=job).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'county': g['county__county'], 'value': g['total'] } for g in data
	    ]
	return render(request,'staff/job.html',{'complete':complete,'male':male,
		'female':female,'disabled':disabled,'data':items,'job':job,'shortlisted':shortlisted,'confirmed':confirmed,
		'rejected':rejected,'pending':pending,'verified':verified,'selected':selected,'screened':screened,
		'buffered':buffered,'available':available,'interviewed':interviewed,'female1':female1,'male1':male1})


@login_required
def shortlisted(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	if request.method == "POST" and "btn1" in request.POST:
		inte = request.POST['intern']
		comment = request.POST['comment']
		applicant = User.objects.get(id=int(inte))

		f = ApplicationTrack.objects.get(applicant=applicant,job=job)
		f.shortlisted_by =request.user
		f.date_shortlisted = today
		f.rejected = True
		f.shortlisted = False 
		f.reason = comment
		f.save()
		messages.add_message(request, messages.SUCCESS, 'Reject Submitted succssfully')
		url = reverse('shortlisted', kwargs={'slug': job.slug,'id':job.id})
		return HttpResponseRedirect(url)
	context_dict['shortlisted']= "shortlisted"

	applicants = PersonalDetail.objects.filter(applicant__applicationtrack__vacancy=job,applicant__applicationtrack__shortlistingcompleted=True)
	for obj in applicants:
			birth = obj.applicant.personaldetail.birth_date
			obj.age = relativedelta(today, birth)
	paginator =Paginator(applicants,400)
	page =request.GET.get('page')
	try:
	    applicants =paginator.page(page)
	    context_dict['applicants']=applicants
	except PageNotAnInteger:
	    applicants=paginator.page(1)
	    context_dict['applicants']=applicants
	except EmptyPage:
	    applicants=paginator.page(paginator.num_pages)
	    context_dict['applicants']=applicants
	context_dict['job']= job
	return render(request,'staff/shortlists/shortlisted.html',context_dict)



@login_required
def pending(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	context_dict['job']= job
	context_dict['pending']= "pending"
	applicants = PersonalDetail.objects.filter(applicant__applicationtrack__vacancy=job,applicant__applicationtrack__pending=True).order_by('-id')
	# applicants=ApplicationTrack.objects.filter(vacancy=vacancy,pending=True).order_by('-id')
	context_dict['applicants']=applicants
	return render(request,'staff/shortlists/shortlisted.html',context_dict)
@login_required
def to_shortlist(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	context_dict['shortlisted']= "shortlisted"

	applicants = PersonalDetail.objects.filter(applicant__applicationtrack__vacancy=job,applicant__applicationtrack__screened_recommended=True).order_by('-id')
	paginator =Paginator(applicants,400)
	page =request.GET.get('page')
	try:
	    applicants =paginator.page(page)
	    context_dict['applicants']=applicants
	except PageNotAnInteger:
	    applicants=paginator.page(1)
	    context_dict['applicants']=applicants
	except EmptyPage:
	    applicants=paginator.page(paginator.num_pages)
	    context_dict['applicants']=applicants
	context_dict['job']= job
	return render(request,'staff/shortlists/shortlisted.html',context_dict)

@login_required
def rejected(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	context_dict['job']= job
	context_dict['rejected']= "rejected"
	applicants = ApplicationTrack.objects.filter(vacancy=job,rejected=True).order_by('-id')
	# paginator =Paginator(applicants,50)
	# page =request.GET.get('page')
	# try:
	#     applicants =paginator.page(page)
	#     context_dict['applicants']=applicants
	# except PageNotAnInteger:
	#     applicants=paginator.page(1)
	#     context_dict['applicants']=applicants
	# except EmptyPage:
	#     applicants=paginator.page(paginator.num_pages)
	context_dict['applicants']=applicants
	return render(request,'staff/shortlists/shortlisted.html',context_dict)


@login_required
def applicants(request,id, slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	context_dict['job']= job
	applicants = User.objects.filter(applicationtrack__vacancy=job,is_staff=False).order_by('email')
	for obj in applicants:
		birth = obj.personaldetail.birth_date
		obj.age = relativedelta(today, birth)
	context_dict['applicants']=applicants
	return render(request,'staff/applicants/applicants_list.html',context_dict)



@login_required
def female_applicants(request,id,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	context_dict['job']= job
	applicants = User.objects.filter(personaldetail__gender="FEMALE",applicationtrack__vacancy=job,is_staff=False).order_by('-id')
	context_dict['applicants']=applicants
	return render(request,'staff/applicants/applicants_list.html',context_dict)


@login_required
def male_applicants(request,id, slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	context_dict['job']= job
	applicants = User.objects.filter(personaldetail__gender="MALE",applicationtrack__vacancy=job,is_staff=False).order_by('-id')
	context_dict['applicants']=applicants
	return render(request,'staff/applicants/applicants_list.html',context_dict)


@login_required
def applicant_profile(request, pk):
    applicant = get_object_or_404(PersonalDetail, applicant__pk=pk)
    data = dict()
    context = {'applicant':applicant}
    data['html_form'] = render_to_string('staff/applicants/partial_applicant_profile.html',
    	context,
    	request=request
    	)
    return JsonResponse(data)



@login_required
def conduct_shortlisting(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	group = user.groups.all()
	groups = list(group)
	context_dict['vacancy']= vacancy

	ids=[]
	screened = ShortlistingTracking.objects.filter(shortlisted_by=user,vacancy=vacancy)
	for screen in screened:
		ids.append(screen.applicant.id)
	applicants = ApplicationTrack.objects.filter(vacancy=vacancy,screened_recommended=True,shortlisted=False).exclude(applicant__id__in=ids).order_by('applicant__email')
	context_dict['applicants']=applicants
	return render(request,'staff/shortlists/short_list.html',context_dict)
from dateutil.relativedelta import *
from datetime import date
@login_required
def do_shortlisting(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	context_dict ={}
	form = RejectForm()
	form2 = PendingForm()

	context_dict['form'] =form
	context_dict['form2'] =form2
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict['vacancy']= vacancy
	ids = []
	screened = ScreeningTracking.objects.filter(shortlisted_by=user,vacancy=vacancy)
	
	for screen in screened:
		ids.append(screen.applicant.id)
	if request.method == "POST" and "searchdata" in request.POST:
		serial= request.POST['serial']
		# users = User.objects.filter(is_applicant=True).filter()
		# return render(request,'staff/all_applicants.html',{'users':users})
		applicants = ApplicationTrack.objects.filter(vacancy=vacancy,screened_recommended=False,
		rejected=False,pending=False).filter(Q(applicant__email__icontains=serial)|Q(applicant__first_name__icontains=serial)| Q(applicant__last_name__icontains=serial)).exclude(applicant__id__in=ids).order_by('date_submitted')
		# context_dict['applicants']= applicants
		paginator =Paginator(applicants,80)
		page =request.GET.get('page')
		try:
			applicants =paginator.page(page)
			context_dict['applicants']=applicants
		except PageNotAnInteger:
			applicants=paginator.page(1)
			context_dict['applicants']=applicants
		except EmptyPage:
			applicants=paginator.page(paginator.num_pages)
		for obj in applicants:
			birth = obj.applicant.personaldetail.birth_date
			obj.age = relativedelta(today, birth)
		
		return render(request,'staff/shortlists/do_short_list.html',context_dict)
	elif request.method == "POST" and "all" in request.POST:
		selected_applicants_list = request.POST.getlist('selected_applicants')
		for app in selected_applicants_list:
			applicant2 = User.objects.get(id=app)
			if ScreeningTracking.objects.filter(applicant=applicant2,shortlisted_by=user,vacancy=vacancy).exists():
				pass
			else:
				ScreeningTracking.objects.create(applicant =applicant2,shortlisted=False,rejected=True,pending=False,
					shortlisted_by=request.user, vacancy=vacancy)
				if ScreeningRemaining.objects.filter(applicant=applicant2, vacancy=vacancy).exists():
					app=ScreeningRemaining.objects.filter(applicant=applicant2, vacancy=vacancy).first()
					app.remaining += 1
					app.save()
				else:
					app=ScreeningRemaining.objects.create(applicant=applicant2,remaining=1,vacancy=vacancy)
				acc=ApplicationTrack.objects.get(applicant=applicant2, vacancy=vacancy)

				apps=ScreeningRemaining.objects.get(applicant=applicant2,vacancy=vacancy)
				if apps.remaining == vacancy.screening_panelists:
					total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant2, vacancy=vacancy, shortlisted=True).count()
					# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
					total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant2, vacancy=vacancy, rejected=True).count()
					if total_shortlist_panelists >= vacancy.to_shortlist:
						acc.screened_recommended = True
						acc.rejected = False
						acc.pending = False
					# elif total_pending_panelists == vacancy.to_pend:
					# 	acc.pending = True
					# 	acc.screened_recommended = False
					# 	acc.rejected = False
					elif total_reject_panelists >= vacancy.to_reject:
						acc.rejected = True
						acc.pending = False
						acc.screened_recommended = False
					acc.save()
		messages.add_message(request, messages.SUCCESS, 'Submitted succssfully')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':id})
		return HttpResponseRedirect(url)
	else:
		applicants = ApplicationTrack.objects.filter(vacancy=vacancy,screened_recommended=False,
			rejected=False,pending=False).exclude(applicant__id__in=ids).order_by('date_submitted')
		# context_dict['applicants']= applicants
		paginator =Paginator(applicants,80)
		page =request.GET.get('page')
		try:
			applicants =paginator.page(page)
			context_dict['applicants']=applicants
		except PageNotAnInteger:
			applicants=paginator.page(1)
			context_dict['applicants']=applicants
		except EmptyPage:
			applicants=paginator.page(paginator.num_pages)
		for obj in applicants:
			birth = obj.applicant.personaldetail.birth_date
			obj.age = relativedelta(today, birth)
		
		return render(request,'staff/shortlists/do_short_list.html',context_dict)


@login_required
def shortlist_applicant(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	if ShortlistingTracking.objects.filter(shortlisted_by=request.user,applicant=applicant,vacancy=vacancy).exists():
			url = reverse('shortlist', kwargs={'slug': slug,'id':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this candidate for this job')
			return HttpResponseRedirect(url)
	b = ApplicationTrack.objects.filter(applicant=applicant,vacancy=vacancy,screened_recommended=True).first()
	if request.method == "POST":
		qualification = request.POST['qualification']
		experience = request.POST['experience']
		professional = request.POST['professional']
		ict = request.POST['ict']
		communication = request.POST['communication']
		statutory = request.POST['statutory']
		general_comment = request.POST['general_comment']
		total = int(qualification) + int(experience) + int(professional) + int(ict) + int(communication) + int(statutory)
		




		if ShortlistingRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
			app=ShortlistingRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
			app.remaining += 1
			app.save()
		else:
			app=ShortlistingRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
		acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy,screened_recommended=True)
		acc.qualification_shortlist +=int(qualification)
		acc.qualification_shortlist_divider +=1
		acc.experience_shortlist +=int(experience)
		acc.experience_shortlist_divider +=1
		acc.professional_shortlist +=int(professional)
		acc.professional_shortlist_divider +=1
		acc.ict_shortlist +=int(ict)
		acc.ict_shortlist_divider +=1
		acc.communication_shortlist +=int(communication)
		acc.statutory_shortlist +=int(statutory)
		acc.communication_shortlist_divider +=1
		acc.statutory_shortlist_divider +=1
		if app.remaining == vacancy.short_listing_panelists:
			acc.shortlistingcompleted = True
		acc.save()
		ShortlistingEvaluation.objects.create(applicant=applicant,shortlisted_by=user,vacancy=vacancy,
			qualification=qualification,experience=experience,professional=professional,
			ict=ict,communication=communication,statutory=statutory,general_comment=general_comment, total=total)
		ShortlistingTracking.objects.create(applicant=applicant, shortlisted_by=user,vacancy=vacancy)
		url = reverse('shortlist', kwargs={'slug': slug,'id':pk})
		messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfully')
		return HttpResponseRedirect(url)
	else:
		return render(request,'staff/shortlists/app_short_list.html',context_dict)




@login_required
def applicantshortlist(request, slug, pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	context_dict['vacancy']= vacancy

	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	# b = ScreeningTracking.objects.filter(applicant=applicant,vacancy=vacancy).first()
	try:
		apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
		if apps.remaining ==vacancy.screening_panelists:
			messages.add_message(request, messages.WARNING, 'Applicant has been evaluated by the maximum number of panelists allowed')
			url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
			return HttpResponseRedirect(url)
	except:
		pass
	form = RejectForm()
	form2 = PendingForm()

	context_dict['form'] =form
	context_dict['form2'] =form2
	if request.method == "POST" and "rej"+str(applicant.id) in request.POST:
		form = RejectForm(request.POST)
		reason = request.POST['reason']
		if form.is_valid():
			if ScreeningTracking.objects.filter(applicant=applicant,shortlisted_by=user,vacancy=vacancy).exists():
				messages.add_message(request, messages.WARNING, 'You had submitted your screening response for this candidate. You can not screen hi twice')
				url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
				return HttpResponseRedirect(url)
			else:
				ScreeningTracking.objects.create(applicant =applicant,shortlisted=False,rejected=True,pending=False,
					shortlisted_by=request.user, vacancy=vacancy,reason = reason)
				if ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
					app=ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
					app.remaining += 1
					app.save()
				else:
					app=ScreeningRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
				acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)

				apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
				if apps.remaining == vacancy.screening_panelists:
					total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
					# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
					total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, rejected=True).count()
					if total_shortlist_panelists >= vacancy.to_shortlist:
						acc.screened_recommended = True
						acc.rejected = False
						acc.pending = False
					# elif total_pending_panelists == vacancy.to_pend:
					# 	acc.pending = True
					# 	acc.screened_recommended = False
					# 	acc.rejected = False
					elif total_reject_panelists >= vacancy.to_reject:
						acc.rejected = True
						acc.pending = False
						acc.screened_recommended = False
					acc.save()
			messages.add_message(request, messages.SUCCESS, 'Submitted succssfully')
			url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
			return HttpResponseRedirect(url)

	elif request.method == "POST" and "pen"+str(applicant.id) in request.POST:
		form2 = PendingForm(request.POST)
		if form2.is_valid():
			reason_pending = request.POST['reason_pending']
			if ScreeningTracking.objects.filter(applicant=applicant,shortlisted_by=user,vacancy=vacancy).exists():
				messages.add_message(request, messages.WARNING, 'You had submitted your screening response for this candidate. You can not screen hi twice')
				url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
				return HttpResponseRedirect(url)
			else:
				ScreeningTracking.objects.create(applicant =applicant,shortlisted=False,rejected=False,pending=True,
					shortlisted_by=request.user, vacancy=vacancy,reason_pending = reason_pending)
				if ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
					app=ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
					app.remaining += 1
					app.save()
				else:
					app=ScreeningRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
				acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)

				apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
				if apps.remaining == vacancy.screening_panelists:
					total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
					# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, pending=True).count()
					total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, rejected=True).count()
					if total_shortlist_panelists >= vacancy.to_shortlist:
						acc.screened_recommended = True
						acc.rejected = False
						acc.pending = False
					# elif total_pending_panelists >= vacancy.to_pend:
					# 	acc.pending = True
					# 	acc.screened_recommended = False
					# 	acc.rejected = False
					elif total_reject_panelists >= vacancy.to_reject:
						acc.rejected = True
						acc.pending = False
						acc.screened_recommended = False
					acc.save()
				messages.add_message(request, messages.SUCCESS, 'Submitted succssfully')
				url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
				return HttpResponseRedirect(url)
	else:
		return render(request,'staff/shortlists/app_short_list2.html',context_dict)


@login_required
def complete_shortlist_applicant(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug, id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(shortlisted=True,rejected=False,pending=False,date_shortlisted=today,
		shortlisted_by=request.user)
	messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
	url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)


@login_required
def complete_screening(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug, id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	if ScreeningTracking.objects.filter(applicant=applicant,shortlisted_by=user,vacancy=vacancy).exists():
		messages.add_message(request, messages.WARNING, 'You had submitted your screening response for this candidate. You can not screen hi twice')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	else:
		ScreeningTracking.objects.create(applicant =applicant,shortlisted=True,rejected=False,pending=False,
			shortlisted_by=request.user, vacancy=vacancy)

		if ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
			app=ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
			app.remaining += 1
			app.save()
		else:
			app=ScreeningRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
		acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)

		apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
		if apps.remaining == vacancy.screening_panelists:
			total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			if total_shortlist_panelists == vacancy.to_shortlist:
				acc.screened_recommended = True
				acc.rejected = False
				acc.pending = False
			elif total_pending_panelists == vacancy.to_pend:
				acc.pending = True
				acc.screened_recommended = False
				acc.rejected = False
			elif total_reject_panelists == vacancy.to_reject:
				acc.rejected = True
				acc.pending = False
				acc.screened_recommended = False
			acc.save()
		messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)




@login_required
def complete_screeningnew(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug, id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	if ScreeningTracking.objects.filter(applicant=applicant,shortlisted_by=user,vacancy=vacancy).exists():
		messages.add_message(request, messages.WARNING, 'You had submitted your screening response for this candidate. You can not screen hi twice')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	else:
		ScreeningTracking.objects.create(applicant =applicant,shortlisted=True,rejected=False,pending=False,
			shortlisted_by=request.user, vacancy=vacancy)

		if ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
			app=ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
			app.remaining += 1
			app.save()
		else:
			app=ScreeningRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
		acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)

		apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
		if apps.remaining == vacancy.screening_panelists:
			total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, rejected=True).count()
			if total_shortlist_panelists >= vacancy.to_shortlist:
				acc.screened_recommended = True
				acc.rejected = False
				acc.pending = False
			# elif total_pending_panelists == vacancy.to_pend:
			# 	acc.pending = True
			# 	acc.screened_recommended = False
			# 	acc.rejected = False
			elif total_reject_panelists >= vacancy.to_reject:
				acc.rejected = True
				acc.pending = False
				acc.screened_recommended = False
			acc.save()
		messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)







@login_required
def straight_reject(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug, id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	if ScreeningTracking.objects.filter(applicant=applicant,shortlisted_by=user,vacancy=vacancy).exists():
		messages.add_message(request, messages.WARNING, 'You had submitted your screening response for this candidate. You can not screen hi twice')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	else:
		ScreeningTracking.objects.create(applicant =applicant,shortlisted=False,rejected=True,pending=False,
			shortlisted_by=request.user, vacancy=vacancy)
		if ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
			app=ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
			app.remaining += 1
			app.save()
		else:
			app=ScreeningRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
		acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)

		apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
		if apps.remaining == vacancy.screening_panelists:
			total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, rejected=True).count()
			if total_shortlist_panelists >= vacancy.to_shortlist:
				acc.screened_recommended = True
				acc.rejected = False
				acc.pending = False
			# elif total_pending_panelists == vacancy.to_pend:
			# 	acc.pending = True
			# 	acc.screened_recommended = False
			# 	acc.rejected = False
			elif total_reject_panelists >= vacancy.to_reject:
				acc.rejected = True
				acc.pending = False
				acc.screened_recommended = False
			acc.save()
	messages.add_message(request, messages.SUCCESS, 'Submitted succssfully')
	url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)






@login_required
def straight_reject_all(request, slug,pk):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug, id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	if ScreeningTracking.objects.filter(applicant=applicant,shortlisted_by=user,vacancy=vacancy).exists():
		messages.add_message(request, messages.WARNING, 'You had submitted your screening response for this candidate. You can not screen hi twice')
		url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	else:
		ScreeningTracking.objects.create(applicant =applicant,shortlisted=False,rejected=True,pending=False,
			shortlisted_by=request.user, vacancy=vacancy)
		if ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
			app=ScreeningRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
			app.remaining += 1
			app.save()
		else:
			app=ScreeningRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
		acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)

		apps=ScreeningRemaining.objects.get(applicant=applicant,vacancy=vacancy)
		if apps.remaining == vacancy.screening_panelists:
			total_shortlist_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, shortlisted=True).count()
			total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=vacancy, rejected=True).count()
			if total_shortlist_panelists >= vacancy.to_shortlist:
				acc.screened_recommended = True
				acc.rejected = False
				acc.pending = False
			# elif total_pending_panelists == vacancy.to_pend:
			# 	acc.pending = True
			# 	acc.screened_recommended = False
			# 	acc.rejected = False
			elif total_reject_panelists >= vacancy.to_reject:
				acc.rejected = True
				acc.pending = False
				acc.screened_recommended = False
			acc.save()
	messages.add_message(request, messages.SUCCESS, 'Submitted succssfully')
	url = reverse('do_shortlist', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)




@login_required
def conduct_pending_shortlisting(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	group = user.groups.all()
	groups = list(group)
	context_dict['vacancy']= vacancy
	# if request.method == "POST":
	# 	applicants = request.POST.getlist('applicants')
	# 	for applicant in applicants:
	# 		ApplicationTrack.objects.filter(applicant__id =int(applicant)).update(shortlisted=True,date_shortlisted=today,
	# 			shortlisted_by=request.user)
	# 	messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
	# 	next = request.GET.get('from')
	# 	if next:
	# 		return HttpResponseRedirect(next)
	# else:
	applicants = ApplicationTrack.objects.filter(vacancy=vacancy,pending=True,
		rejected=False,screened_recommended=False).order_by('date_submitted')
	# paginator =Paginator(applicants,100)
	# page =request.GET.get('page')
	# try:
	#     applicants =paginator.page(page)
	#     context_dict['applicants']=applicants
	# except PageNotAnInteger:
	#     applicants=paginator.page(1)
	#     context_dict['applicants']=applicants
	# except EmptyPage:
	#     applicants=paginator.page(paginator.num_pages)
	context_dict['applicants']=applicants
	return render(request,'staff/shortlists/pen_list.html',context_dict)


@login_required
def conduct_rejected_shortlisting(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	group = user.groups.all()
	groups = list(group)
	context_dict['vacancy']= vacancy
	# if request.method == "POST":
	# 	applicants = request.POST.getlist('applicants')
	# 	for applicant in applicants:
	# 		ApplicationTrack.objects.filter(applicant__id =int(applicant)).update(shortlisted=True,date_shortlisted=today,
	# 			shortlisted_by=request.user)
	# 	messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
	# 	next = request.GET.get('from')
	# 	if next:
	# 		return HttpResponseRedirect(next)
	# else:
	applicants = ApplicationTrack.objects.filter(vacancy=vacancy,screened_recommended=False,
		rejected=True,pending=False).order_by('date_submitted')
	# paginator =Paginator(applicants,100)
	# page =request.GET.get('page')
	# try:
	#     applicants =paginator.page(page)
	#     context_dict['applicants']=applicants
	# except PageNotAnInteger:
	#     applicants=paginator.page(1)
	#     context_dict['applicants']=applicants
	# except EmptyPage:
	#     applicants=paginator.page(paginator.num_pages)
	context_dict['applicants']=applicants
	return render(request,'staff/shortlists/rej_list.html',context_dict)

@login_required
def conduct_shortlisted_shortlisting(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	group = user.groups.all()
	groups = list(group)
	context_dict['vacancy']= vacancy
	# if request.method == "POST":
	# 	applicants = request.POST.getlist('applicants')
	# 	for applicant in applicants:
	# 		ApplicationTrack.objects.filter(applicant__id =int(applicant)).update(shortlisted=True,date_shortlisted=today,
	# 			shortlisted_by=request.user)
	# 	messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
	# 	next = request.GET.get('from')
	# 	if next:
	# 		return HttpResponseRedirect(next)
	# else:
	applicants = ApplicationTrack.objects.filter(vacancy=vacancy,screened_recommended=True,
		rejected=False,pending=False).order_by('date_submitted')
	# paginator =Paginator(applicants,100)
	# page =request.GET.get('page')
	# try:
	#     applicants =paginator.page(page)
	#     context_dict['applicants']=applicants
	# except PageNotAnInteger:
	#     applicants=paginator.page(1)
	#     context_dict['applicants']=applicants
	# except EmptyPage:
	#     applicants=paginator.page(paginator.num_pages)
	context_dict['applicants']=applicants
	return render(request,'staff/shortlists/shor_list.html',context_dict)



@login_required
def short_shortlist_applicant(request, slug, pk,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy

	applicant = User.objects.get(id=id)
<<<<<<< HEAD
=======
	print(applicant)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
	context_dict['applicant'] =applicant
	b = ApplicationTrack.objects.filter(applicant=applicant,vacancy=vacancy).first()
	form = RejectForm(instance=b)
	form2 = PendingForm(instance=b)

	context_dict['form'] =form
	context_dict['form2'] =form2
	if request.method == "POST" and "btn1" in request.POST:
		form = RejectForm(request.POST, instance=b)
		if form.is_valid():
			f =form.save(commit=False)
			f.shortlisted_by =request.user
			f.date_shortlisted = today
			f.rejected = True
			f.shortlisted = False 
			f.pending = False
			f.solved = True
			f.save()
		messages.add_message(request, messages.INFO, 'Submitted succssfully')
		url = reverse('conduct_shortlisted_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)

	elif request.method == "POST" and "btn2" in request.POST:
		form2 = PendingForm(request.POST, instance=b)
		if form2.is_valid():
			f =form2.save(commit=False)
			f.shortlisted_by =request.user
			f.date_shortlisted = today
			f.pending = True
			f.rejected = False
			f.shortlisted = False 
			f.solved = True
			f.save()
		messages.add_message(request, messages.INFO, 'Submitted succsssfully')
		url = reverse('conduct_shortlisted_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	elif request.method == "POST" and "verifyrecommend" in request.POST:
		docs = request.POST.getlist('docs')
		comment= request.POST['verycomment']
		for doc in docs:
			DocumentVerified.objects.create(document=doc,applicant=applicant,verified_by=request.user)
		docss =DocumentVerified.objects.filter(applicant=applicant).count()
		acc=ApplicationTrack.objects.get(applicant=applicant)
		acc.verified =True
		acc.verified_by = request.user
		acc.verification_comment =comment
		acc.verification =docss
		acc.save()
		messages.add_message(request, messages.INFO, 'Submitted successfully')
		url = reverse('verify', kwargs={'slug': slug})
		return HttpResponseRedirect(url)
	elif request.method == "POST" and "verifyreject" in request.POST:
		docs = request.POST.getlist('docs')
		comment= request.POST['verycomment']
		for doc in docs:
			DocumentVerified.objects.create(document=doc,applicant=applicant,verified_by=request.user)
		docss =DocumentVerified.objects.filter(applicant=applicant).count()
		acc=ApplicationTrack.objects.get(applicant=applicant)
		acc.notrecommended =True
		acc.verified_by = request.user
		acc.verification_comment =comment
		acc.verification =docss
		acc.save()
		messages.add_message(request, messages.INFO, 'Submitted successfully')
		url = reverse('conduct_shortlisted_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	else:
		return render(request,'staff/shortlists/apps_short_list.html',context_dict)



@login_required
def rej_shortlist_applicant(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy

	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	b = ApplicationTrack.objects.filter(applicant=applicant,vacancy=vacancy).first()
	form = RejectForm(instance=b)
	form2 = PendingForm(instance=b)

	context_dict['form'] =form
	context_dict['form2'] =form2
	if request.method == "POST" and "btn1" in request.POST:
		form = RejectForm(request.POST, instance=b)
		if form.is_valid():
			f =form.save(commit=False)
			f.shortlisted_by =request.user
			f.date_shortlisted = today
			f.rejected = True
			f.shortlisted = False 
			f.pending = False
			f.save()
		messages.add_message(request, messages.INFO, 'Submitted successfully')
		url = reverse('conduct_rejected_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)

	elif request.method == "POST" and "btn2" in request.POST:
		form2 = PendingForm(request.POST, instance=b)
		if form2.is_valid():
			f =form2.save(commit=False)
			f.shortlisted_by =request.user
			f.date_shortlisted = today
			f.pending = True
			f.rejected = False
			f.shortlisted = False 
			f.save()
		messages.add_message(request, messages.INFO, 'Submitted successfully')
		url = reverse('conduct_rejected_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	elif request.method == "POST" and "verifyrecommend" in request.POST:
		docs = request.POST.getlist('docs')
		comment= request.POST['verycomment']
		for doc in docs:
			DocumentVerified.objects.create(document=doc,applicant=applicant,verified_by=request.user)
		docss =DocumentVerified.objects.filter(applicant=applicant).count()
		acc=ApplicationTrack.objects.get(applicant=applicant)
		acc.verified =True
		acc.verified_by = request.user
		acc.verification_comment =comment
		acc.verification =docss
		acc.save()
		messages.add_message(request, messages.INFO, 'Submitted succssfully')
		url = reverse('verify', kwargs={'slug': slug})
		return HttpResponseRedirect(url)
	elif request.method == "POST" and "verifyreject" in request.POST:
		docs = request.POST.getlist('docs')
		comment= request.POST['verycomment']
		for doc in docs:
			DocumentVerified.objects.create(document=doc,applicant=applicant,verified_by=request.user)
		docss =DocumentVerified.objects.filter(applicant=applicant).count()
		acc=ApplicationTrack.objects.get(applicant=applicant)
		acc.notrecommended =True
		acc.verified_by = request.user
		acc.verification_comment =comment
		acc.verification =docss
		acc.save()
		messages.add_message(request, messages.INFO, 'Submitted succssfully')
		url = reverse('verify', kwargs={'slug': slug})
		return HttpResponseRedirect(url)
	else:
		return render(request,'staff/shortlists/apps2_short_list.html',context_dict)


@login_required
def pen_shortlist_applicant(request, slug, pk,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy

	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	b = ApplicationTrack.objects.filter(applicant=applicant,vacancy=vacancy).first()
	form = RejectForm(instance=b)
	form2 = PendingForm(instance=b)

	context_dict['form'] =form
	context_dict['form2'] =form2
	if request.method == "POST" and "btn1" in request.POST:
		form = RejectForm(request.POST, instance=b)
		if form.is_valid():
			f =form.save(commit=False)
			f.shortlisted_by =request.user
			f.date_shortlisted = today
			f.rejected = True
			f.shortlisted = False 
			f.pending = False
			f.solved =True
			f.save()
		messages.add_message(request, messages.INFO, 'Submitted successfully')
		url = reverse('conduct_pending_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)

	elif request.method == "POST" and "btn2" in request.POST:
		form2 = PendingForm(request.POST, instance=b)
		if form2.is_valid():
			f =form2.save(commit=False)
			f.shortlisted_by =request.user
			f.date_shortlisted = today
			f.pending = True
			f.rejected = False
			f.shortlisted = False
			f.solved=True
			f.save()
		messages.add_message(request, messages.INFO, 'Submitted successfully')
		url = reverse('conduct_pending_shortlisting', kwargs={'slug': slug,'id':pk})
		return HttpResponseRedirect(url)
	elif request.method == "POST" and "verifyrecommend" in request.POST:
		docs = request.POST.getlist('docs')
		comment= request.POST['verycomment']
		for doc in docs:
			DocumentVerified.objects.create(document=doc,applicant=applicant,verified_by=request.user)
		docss =DocumentVerified.objects.filter(applicant=applicant).count()
		acc=ApplicationTrack.objects.get(applicant=applicant)
		acc.verified =True
		acc.verified_by = request.user
		acc.verification_comment =comment
		acc.verification =docss
		acc.save()
		messages.add_message(request, messages.INFO, 'Submitted succssfully')
		url = reverse('verify', kwargs={'slug': slug})
		return HttpResponseRedirect(url)
	elif request.method == "POST" and "verifyreject" in request.POST:
		docs = request.POST.getlist('docs')
		comment= request.POST['verycomment']
		for doc in docs:
			DocumentVerified.objects.create(document=doc,applicant=applicant,verified_by=request.user)
		docss =DocumentVerified.objects.filter(applicant=applicant).count()
		acc=ApplicationTrack.objects.get(applicant=applicant)
		acc.notrecommended =True
		acc.verified_by = request.user
		acc.verification_comment =comment
		acc.verification =docss
		acc.save()
		messages.add_message(request, messages.INFO, 'Submitted succssfully')
		url = reverse('verify', kwargs={'slug': slug})
		return HttpResponseRedirect(url)
	else:
		return render(request,'staff/shortlists/apppen_short_list.html',context_dict)





@login_required
def conduct_shortlisted_solved_shortlisting(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(screened_recommended=False, pending=False,rejected=True)
	messages.add_message(request, messages.SUCCESS, 'Candidate successfully moved to rejected')
	url = reverse('conduct_shortlisted_shortlisting', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)

@login_required
def conduct_rejected_solved_shortlisting(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(solved=True, rejected=True)
	messages.add_message(request, messages.SUCCESS, 'Candidates rejection successfully confirmed')
	url = reverse('conduct_rejected_shortlisting', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)



@login_required
def conduct_pending_solved_shortlisting(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(solved=True, screened_recommended=False, rejected=True, pending=False)
	messages.add_message(request, messages.SUCCESS, 'Candidate  successfully moved to rejected list')
	url = reverse('conduct_pending_shortlisting', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)
@login_required
@login_required
def conduct_shortlisted_solved2_shortlisting(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(solved=True, shortlistingcompleted=True)
	messages.add_message(request, messages.SUCCESS, 'Candidates shortlisted succssfully')
	url = reverse('conduct_shortlisted_shortlisting', kwargs={'slug': slug})
	return HttpResponseRedirect(url)

@login_required
def conduct_shortlisted_solved3_shortlisting(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(solved=True, screened_recommended=True, rejected=False, pending=False)
	messages.add_message(request, messages.SUCCESS, 'Candidate succssfully  moved to list selected for shortlisting')
	url = reverse('conduct_rejected_shortlisting', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)

@login_required
def conduct_shortlisted_solved4_shortlisting(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id).update(solved=True, screened_recommended=True, rejected=False, pending=False)
	messages.add_message(request, messages.SUCCESS, 'Candidates  successfully screened list')
	url = reverse('conduct_pending_shortlisting', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)
@login_required
def move_to_shortlisted(request, slug,pk, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=pk)
	context_dict={}
	group = user.groups.first()
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=id)
	context_dict['applicant'] =applicant
	ApplicationTrack.objects.filter(applicant__id =id,vacancy=vacancy).update(shortlistingcompleted=True, rejected=False, pending=False)
	messages.add_message(request, messages.SUCCESS, 'Candidate shortlisted successfully')
	url = reverse('shortlisting_rankings', kwargs={'slug': slug,'id':pk})
	return HttpResponseRedirect(url)
def basic_results(request,slug, id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	context_dict['job']= vacancy
	scores = ShortlistingEvaluation.objects.filter(applicant__applicationtrack__vacancy=vacancy).order_by('applicant__id')
	context_dict['scores']= scores
	return render(request,'staff/basic_results.html',context_dict)



def shortlisting_rankings(request,slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	context_dict['vacancy']= vacancy
	scores = ApplicationTrack.objects.filter(shortlistingcompleted=True, vacancy=vacancy).order_by('-total')
	paginator =Paginator(scores,400)
	page =request.GET.get('page')
	# for obj in scores:
	# 	obj.gen_avg = float(obj.general)/float(obj.general_divider)
	# 	obj.tec_avg = float(obj.technical)/float(obj.technical_divider)
	# 	obj.prob_avg = float(obj.problem)/float(obj.problem_divider)
	# 	obj.behave_avg = float(obj.behavioral)/float(obj.behavioral_divider)
	# 	obj.lead_avg = float(obj.leadership)/float(obj.leadership_divider)
	# 	obj.skill_avg = float(obj.skill)/float(obj.skill_divider)
	# 	obj.tall = obj.gen_avg + obj.tec_avg + obj.prob_avg + obj.behave_avg + float(obj.lead_avg) + float(obj.skill_avg) + float(obj.verification)
	# context_dict['scores']= scores
	# page =request.GET.get('page')
	try:
	    scores =paginator.page(page)
	    context_dict['scores']= scores
	except PageNotAnInteger:
	    scores=paginator.page(1)
	    context_dict['scores']= scores
	except EmptyPage:
	    scores=paginator.page(paginator.num_pages)
	    context_dict['scores']= scores
	return render(request,'staff/ranking.html',context_dict)



@login_required
def broadcast_messages(request):
	user = request.user

	# vacancy = vacancy.objects.get(slug=slug)
	broadcasts = Broadcast.objects.all()[:10]
	return render(request, 'staff/sent_messages.html', {'broadcasts':broadcasts,})


@login_required
def send_broadcast_message(request,fail_silently=False, user=None, password=None, 
                        connection=None):
	user = request.user
	if request.method == 'POST':
<<<<<<< HEAD
		form = BroadcastForm(request.POST, request.FILES)
		rec = request.POST['recipient']
		message = request.POST['message']
		subject = request.POST['subject']

		# vacancy_retrieved = vacancy.objects.get(id=vacancy)
		em =user.email 
		first_name = user.first_name
		last_name =user.last_name
=======
		form = BroadcastForm(request.POST)
		rec = request.POST['recipient']
		message = request.POST['message']
		subject = request.POST['subject']
		vacancy = request.POST['cohort']

		vacancy_retrieved = Vacancy.objects.get(id=vacancy)
		em =user.email 
		first_name = user.first_name
		last_name =user.last_name

		template_html = 'broadcasts/mail_template.html'
		template_text = 'broadcasts/mail_template.html'
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
		if form.is_valid():
			f = form.save(commit=False)
			f.sent_by = user
			f.save()
			b = Broadcast.objects.latest('timestamp')

<<<<<<< HEAD
			try:
				files = request.FILES.getlist('doc')
				for doc in files:
					Document.objects.create(message=b,doc=doc)
			except:
				pass
			retreived_files = Document.objects.filter(message=b)
=======
			# try:
			# 	files = request.FILES.getlist('doc')
			# 	for doc in files:
			# 		Document.objects.create(message=b,doc=doc)
			# except:
			# 	pass
			# retreived_files = Document.objects.filter(message=b)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
				
			connection = connection or get_connection(username=user, password=password, fail_silently=fail_silently)
			email_list = []
			if rec == 'All Applicants':
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			elif rec == 'Shortlisted Applicants':
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,shortlistingcompleted=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,shortlistingcompleted=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)

			elif rec == "Pending Applicants":
				try:
<<<<<<< HEAD
					vacancy = request.POST['vacancy']
					retrieved_vacancy = vacancy.objects.get(id=int(vacancy))
					attendees = ApplicationTrack.objects.filter(vacancy=vacancy,pending=True)
					for attend in attendees:
						c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
					vacancy = request.POST['cohort']
					retrieved_vacancy = vacancy.objects.get(id=int(vacancy))
					attendees = ApplicationTrack.objects.filter(vacancy=vacancy,pending=True)
					for attend in attendees:
						c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
						text_content = render_to_string(template_text, c)
						html_content = render_to_string(template_html, c)

						# html_message = render_to_string('mail_template.html', {'context': 'values'})
						# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
						message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
						message.attach_alternative(html_content, "text/html")
						for f in retreived_files:
							message.attach(f.doc.name, f.doc.read())
=======
						message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
						message.attach_alternative(html_content, "text/html")
						# for f in retreived_files:
						# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
						email_list.append(message)
					mytuple = tuple(email_list)
					connection.send_messages(mytuple)
				except:
<<<<<<< HEAD
					attendees = ApplicationTrack.objects.filter(vacancy=vacancy,pending=True)
					for attend in attendees:
						c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
					attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,pending=True)
					for attend in attendees:
						c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
						text_content = render_to_string(template_text, c)
						html_content = render_to_string(template_html, c)

						# html_message = render_to_string('mail_template.html', {'context': 'values'})
						# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
						message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
						message.attach_alternative(html_content, "text/html")
						for f in retreived_files:
							message.attach(f.doc.name, f.doc.read())
=======
						message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
						message.attach_alternative(html_content, "text/html")
						# for f in retreived_files:
						# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
						email_list.append(message)
					mytuple = tuple(email_list)
					connection.send_messages(mytuple)

			elif rec == "Rejected Applicants":
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,rejected=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,rejected=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			elif rec == "Interviewed Applicants":
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,interviewcompleted=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,interviewcompleted=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			elif rec == "Passed Aptitude":
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,aptitude_passed=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,aptitude_passed=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			elif rec == "Selected Applicants":
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,selected=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,selected=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			elif rec == "Applicants who have confirmed":
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,confirmed=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,confirmed=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			elif rec == "Applicants who have declined":
<<<<<<< HEAD
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy,declined=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':email_from, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
=======
				attendees = ApplicationTrack.objects.filter(vacancy=vacancy_retrieved,declined=True)
				for attend in attendees:
					c = {'name': attend.applicant.first_name,'from_email':settings.EMAIL_HOST_USER, 'email':attend.applicant.email,'subject':b.subject, 'message':b.message}  
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					text_content = render_to_string(template_text, c)
					html_content = render_to_string(template_html, c)

					# html_message = render_to_string('mail_template.html', {'context': 'values'})
					# email = EmailMultiAlternatives(subject,message,email_from,recipient_list)
<<<<<<< HEAD
					message = EmailMultiAlternatives(subject, text_content, email_from, [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					for f in retreived_files:
						message.attach(f.doc.name, f.doc.read())
=======
					message = EmailMultiAlternatives(subject, text_content, [settings.EMAIL_HOST_USER], [attend.applicant.email])
					message.attach_alternative(html_content, "text/html")
					# for f in retreived_files:
					# 	message.attach(f.doc.name, f.doc.read())
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
					email_list.append(message)
				mytuple = tuple(email_list)
				connection.send_messages(mytuple)
			else:
				pass
			messages.add_message(request, messages.SUCCESS, 'Message Sent Successfully')
<<<<<<< HEAD
			return HttpResponseRedirect('/broadcasts/sent-messages/')
=======
			return HttpResponseRedirect('/communicatin-desk/')
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
            
		# else:
		#     messages.add_message(request, messages.SUCCESS, 'Message Sent Successfully')
		#     return HttpResponseRedirect('/app/broadcast_messages/')
	else:
		form = BroadcastForm()
		docform =DocumentForm()
		# vacancy = Vacancy.objects.get(slug=slug)
		return render(request, 'staff/send_message.html', {'docform': docform,'form':form})



@login_required
def county_reports(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	context_dict['job']= vacancy
	
	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	data=PersonalDetail.objects.values('county','county__code','county__county').filter(applicant__applicationtrack__vacancy=vacancy).annotate(total=Count('county')).order_by('-total')
	
	
	items =[
	    {'county': g['county__county'],'code':g['county__code'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/reports.html',context_dict)


@login_required
def applicants_distribution(request):
	user = request.user
	context_dict ={}
	if not user.is_staff:
		raise Http404

	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	applicants = ApplicationTrack.objects.distinct()
	apps =[]
	for app in applicants:
		apps.append(app.applicant.id)

	print(applicants)
	data=PersonalDetail.objects.values('county','county__code','county__county').filter(applicant__id__in=apps).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'county': g['county__county'],'code':g['county__code'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/reports2.html',context_dict)



@login_required
def shortlisted_distribution(request):
	user = request.user
	context_dict ={}
	if not user.is_staff:
		raise Http404

	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	applicants = ApplicationTrack.objects.filter(shortlistingcompleted=True).distinct()
	apps =[]
	for app in applicants:
		apps.append(app.applicant.id)

	print(applicants)
	data=PersonalDetail.objects.values('county','county__code','county__county').filter(applicant__id__in=apps).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'county': g['county__county'],'code':g['county__code'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/reports2.html',context_dict)




@login_required
def shortlisted_per_tribe_distribution(request):
	user = request.user
	context_dict ={}
	if not user.is_staff:
		raise Http404

	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	applicants = ApplicationTrack.objects.filter(shortlistingcompleted=True).distinct()
	apps =[]
	for app in applicants:
		apps.append(app.applicant.id)

	
	data=PersonalDetail.objects.values('tribe','tribe__tribe').filter(applicant__id__in=apps).annotate(total=Count('tribe')).order_by('-total')
	items =[
	    {'tribe': g['tribe__tribe'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/pertribe.html',context_dict)





@login_required
def shortlisted_per_gender_distribution(request):
	user = request.user
	context_dict ={}
	if not user.is_staff:
		raise Http404

	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	applicants = ApplicationTrack.objects.filter(shortlistingcompleted=True).distinct()
	apps =[]
	for app in applicants:
		apps.append(app.applicant.id)

	data=PersonalDetail.objects.values('gender').filter(applicant__id__in=apps).annotate(total=Count('gender')).order_by('-total')
	items =[
	    {'gender': g['gender'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/pergenderreports.html',context_dict)

@login_required
def tribe_reports(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	context_dict['job']= vacancy
	
	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	data=PersonalDetail.objects.values('tribe','tribe__tribe').filter(applicant__applicationtrack__vacancy=vacancy).annotate(total=Count('tribe')).order_by('-total')
	items =[
	    {'tribe': g['tribe__tribe'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/tribe.html',context_dict)




@login_required
def shortlists_per_county_gender(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	# context_dict['vacancy']= vacancy
	
	data=PersonalDetail.objects.values('county','county__county').filter(gender="MALE",applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__shortlistingcompleted=True).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'data': g['county__county'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':vacancy,'male':'male'}
	
	return render(request,'staff/shortlist_per_county.html',context_dict)


@login_required
def shortlists_female_county(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}


	# context_dict['vacancy']= vacancy
	
	data=PersonalDetail.objects.values('county','county__county').filter(gender="FEMALE",applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__shortlistingcompleted=True).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'data': g['county__county'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':vacancy,'female':'Female'}
	
	return render(request,'staff/shortlist_per_county.html',context_dict)



@login_required
def shortlists_with_disability(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	# context_dict['vacancy']= vacancy
	
	data=PersonalDetail.objects.values('county','county__county').filter(applicant__applicantquestion__disability="YES",applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__shortlistingcompleted=True).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'data': g['county__county'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':vacancy,'disabled':'disabled'}
	
	return render(request,'staff/shortlist_per_county.html',context_dict)


@login_required
def rejected_per_county(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	# context_dict['vacancy']= vacancy
	
	data=PersonalDetail.objects.values('county','county__county').filter(applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__rejected=True).annotate(total=Count('county'))
	items =[
	    {'data': g['county__county'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':vacancy,'rejected':'rejected'}
	
	return render(request,'staff/shortlist_per_county.html',context_dict)

@login_required
def shortlists_per_county(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	# context_dict['vacancy']= vacancy
	
	data=PersonalDetail.objects.values('county','county__county').filter(applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__shortlistingcompleted=True).annotate(total=Count('county'))
	items =[
	    {'data': g['county__county'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':vacancy}
	
	return render(request,'staff/shortlist_per_county.html',context_dict)

@login_required
def shortlisted_per_county(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	context_dict['job']= vacancy
	
	counties = County.objects.order_by('code')
	context_dict['counties'] =counties
	data=PersonalDetail.objects.values('gender').filter(applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__shortlistingcompleted=True).annotate(total=Count('gender'))
	items =[
	    {'gender': g['gender'], 'value': g['total'] } for g in data
	    ]
	context_dict['data'] =items
	return render(request,'staff/genderreports.html',context_dict)

# interview reports

@login_required
def interview_scores(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	applicants = InterviewsScore.objects.filter(
															vacancy=job
															
															)
	context_dict['applicants'] = applicants
	context_dict['job'] = job
	paginator =Paginator(applicants,400)
	page =request.GET.get('page')
	try:
	    applicants =paginator.page(page)
	    context_dict['applicants']=applicants
	except PageNotAnInteger:
	    applicants=paginator.page(1)
	    context_dict['applicants']=applicants
	except EmptyPage:
	    applicants=paginator.page(paginator.num_pages)
	    context_dict['applicants']=applicants
	context_dict['job']= job
	return render(request,'reports/interviewed.html',context_dict)

@login_required
def interviewed(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(id=id)
	context_dict={}
	applicants = ApplicationTrack.objects.filter(vacancy=job, interviewed=True									
															).order_by('-id')
	context_dict['applicants'] = applicants
	context_dict['job'] = job
	paginator =Paginator(applicants,400)
	page =request.GET.get('page')
	try:
	    applicants =paginator.page(page)
	    context_dict['applicants']=applicants
	except PageNotAnInteger:
	    applicants=paginator.page(1)
	    context_dict['applicants']=applicants
	except EmptyPage:
	    applicants=paginator.page(paginator.num_pages)
	    context_dict['applicants']=applicants
	context_dict['job']= job
	return render(request,'reports/interviewed.html',context_dict)


@login_required
def interviewed_with_disability(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	job = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	applicants = PersonalDetail.objects.filter(
												applicant__applicationtrack__vacancy=job,
												applicant__applicantquestion__disability="YES",
												applicant__applicationtrack__shortlistingcompleted=True,
												applicant__applicationtrack__interviewed=True
												# applicant__applicationtrack__interviewcompleted=True
												).order_by('-applicant__applicationtrack__total')
	context_dict['applicants'] = applicants
	for obj in applicants:
			birth = obj.applicant.personaldetail.birth_date
			obj.age = relativedelta(today, birth)
	paginator =Paginator(applicants,400)
	page =request.GET.get('page')
	try:
	    applicants =paginator.page(page)
	    context_dict['applicants']=applicants
	except PageNotAnInteger:
	    applicants=paginator.page(1)
	    context_dict['applicants']=applicants
	except EmptyPage:
	    applicants=paginator.page(paginator.num_pages)
	    context_dict['applicants']=applicants
	context_dict['job']= job
	return render(request,'reports/interviewed_per_county.html',context_dict)


@login_required
def interviewed_per_gender(request, slug,id):
	user = request.user
	context_dict ={}
	if not user.is_staff:
		raise Http404

	counties = County.objects.order_by('code')
	context_dict={}
	job = Vacancy.objects.get(slug=slug,id=id)
	context_dict['counties'] =counties
	applicants = ApplicationTrack.objects.filter(
													# applicant__applicationtrack__interviewcompleted=True,
													applicant__applicationtrack__interviewed=True,
													applicant__applicationtrack__vacancy=job).distinct()
	apps =[]
	for app in applicants:
		apps.append(app.applicant.id)

	data=PersonalDetail.objects.values('gender').filter(
																			applicant__applicationtrack__vacancy=job
																			# applicant__applicationtrack__shortlistd=True

																			).annotate(total=Count('gender'))
	items =[
	    {'data': g['gender'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':job,'male':'male'}
	return render(request,'reports/interviewed_per_county.html',context_dict)

# @login_required
# def interviewed_per_gender(request, slug,id):
# 	user = request.user
# 	if not user.is_staff:
# 		raise Http404

# 	counties = County.objects.order_by('code')
# 	context_dict={}
# 	vacancy = Vacancy.objects.get(slug=slug,id=id)
# 	context_dict['counties'] =counties
# 	# context_dict['vacancy']= vacancy
# 	applicants = ApplicationTrack.objects.filter(
# 													# applicant__applicationtrack__interviewcompleted=True,
# 													applicant__applicationtrack__interviewed=True,
# 													applicant__applicationtrack__vacancy=vacancy).distinct()
# 	apps =[]
# 	for app in applicants:
# 		apps.append(app.applicant.id)
	
# 	data=PersonalDetail.objects.values('gender').filter(
# 															applicant__applicationtrack__vacancy=vacancy,
# 															# applicant__applicationtrack__interviewcompleted=True,
# 															applicant__applicationtrack__interviewed=True

# 														).annotate(total=Count('gender')).order_by('-total')
# 	items =[
# 	    {'data': g['gender'], 'value': g['total'] } for g in data
# 	    ]
# 	context_dict={'data':items,'job':vacancy}
	
# 	return render(request,'reports/percountygenderreports.html',context_dict)


@login_required
def interviewed_per_county(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict={}
	# context_dict['vacancy']= vacancy
	
	data=PersonalDetail.objects.values('county','county__county').filter(
																			applicant__applicationtrack__vacancy=vacancy,
																			applicant__applicationtrack__interviewed=True
																		).annotate(total=Count('county')).order_by('-total')
	items =[
	    {'data': g['county__county'], 'value': g['total'] } for g in data
	    ]
	context_dict={'data':items,'job':vacancy}
	
	return render(request,'reports/interviewed_per_county.html',context_dict)