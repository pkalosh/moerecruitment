from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.http import Http404 
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from applicants.models import *
from .models import *
from django.urls import reverse
from django.contrib import messages
from .forms import CompleteInterViewForm
from django.db.models import Q
from dateutil.relativedelta import *
import random
import string
import datetime
from django.utils.text import slugify
from django.utils import timezone


today = datetime.datetime.now().today()
    
def interview(request,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	status = Interview.objects.first()
	return render(request,'staff/interviews/instructions.html',{'vacancy':vacancy,'status':status})


# @login_required
# def candidates_to_interview(request, slug, id):
# 	status = Interview.objects.first()
# 	if status.status == "NO":
# 		messages.add_message(request, messages.SUCCESS, 'Interview is closed')
# 		url = reverse('interview', kwargs={'slug': slug})
# 		return HttpResponseRedirect(url)
# 	user = request.user
# 	if not user.is_staff:
# 		raise Http404
# 	vacancy = Vacancy.objects.get(slug=slug,id=id)
# 	context_dict={}
# 	context_dict['vacancy']= vacancy
# 	context_dict['shortlisted']= "shortlisted"
# 	applicants = PersonalDetail.objects.filter(applicant__applicationtrack__vacancy=vacancy,applicant__applicationtrack__verified=True,applicant__applicationtrack__interviewed=False,applicant__applicationtrack__shortlistingcompleted=True).order_by('-id')
# 	paginator =Paginator(applicants,400)
# 	page =request.GET.get('page')
# 	try:
# 	    applicants =paginator.page(page)
# 	    context_dict['applicants']=applicants
# 	except PageNotAnInteger:
# 	    applicants=paginator.page(1)
# 	    context_dict['applicants']=applicants
# 	except EmptyPage:
# 	    applicants=paginator.page(paginator.num_pages)
# 	    context_dict['applicants']=applicants
# 	return render(request,'staff/interviews/shortlisted.html',context_dict)

@login_required
def candidates_to_interview(request, slug,id):
	user = request.user
	if not user.is_staff:
		raise Http404
	context_dict ={}

	vacancy = Vacancy.objects.get(slug=slug,id=id)
	context_dict['vacancy']= vacancy
	ids = []
	screened = IntervieTracking.objects.filter(interviewer=user,vacancy=vacancy)
	
	for screen in screened:
		ids.append(screen.applicant.id)
	if request.method == "POST" and "searchdata" in request.POST:
		serial= request.POST['serial']
		# users = User.objects.filter(is_applicant=True).filter()
		# return render(request,'staff/all_applicants.html',{'users':users})
		applicants = ApplicationTrack.objects.filter(vacancy=vacancy,shortlistingcompleted=True,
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
		
		return render(request,'staff/interviews/do_interview_list.html',context_dict)
	elif request.method == "POST" and "all" in request.POST:
		selected_applicants_list = request.POST.getlist('selected_applicants')
		for app in selected_applicants_list:
			applicant2 = User.objects.get(id=app)
			if IntervieTracking.objects.filter(applicant=applicant2,vacancy=vacancy).exists():
				pass
			else:
				IntervieTracking.objects.create(applicant =applicant2,shortlisted=False,rejected=True,pending=False,
					shortlisted_by=request.user, vacancy=vacancy)
				if InterviewsRemaining.objects.filter(applicant=applicant2, vacancy=vacancy).exists():
					app=InterviewsRemaining.objects.filter(applicant=applicant2, vacancy=vacancy).first()
					app.remaining += 1
					app.save()
				else:
					app=InterviewsRemaining.objects.create(applicant=applicant2,remaining=1,vacancy=vacancy)
				acc=ApplicationTrack.objects.get(applicant=applicant2, vacancy=vacancy)

				apps=InterviewsRemaining.objects.get(applicant=applicant2,vacancy=vacancy)
				if apps.remaining == vacancy.screening_panelists:
					total_shortlist_panelists = IntervieTracking.objects.filter(applicant=applicant2, vacancy=vacancy, shortlisted=True).count()
					# total_pending_panelists = ScreeningTracking.objects.filter(applicant=applicant, vacancy=cohort, shortlisted=True).count()
					total_reject_panelists = ScreeningTracking.objects.filter(applicant=applicant2, vacancy=vacancy, rejected=True).count()
					if total_shortlist_panelists >= vacancy.to_shortlist:
						acc.screened_recommended = True
						acc.rejected = False
						acc.pending = False
					# elif total_pending_panelists == cohort.to_pend:
					# 	acc.pending = True
					# 	acc.screened_recommended = False
					# 	acc.rejected = False
					elif total_reject_panelists >= vacancy.to_reject:
						acc.rejected = True
						acc.pending = False
						acc.screened_recommended = False
					acc.save()
		messages.add_message(request, messages.SUCCESS, 'Submitted succssfully')
		url = reverse('general_questions', kwargs={'slug': slug,'id':id})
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
		
		return render(request,'staff/interviews/do_interview_list.html',context_dict)


@login_required
def general_questions(request, pk,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=pk)
	context_dict['applicant']= applicant
	try:
		app=InterviewsRemaining.objects.get(applicant=applicant,vacancy=vacancy)
		if app.remaining ==app.total:
			url = reverse('conduct_interview', kwargs={'slug': slug})
			messages.add_message(request, messages.SUCCESS, 'This Intern has been evaluated by the maximum number of interviewers allowed')
			return HttpResponseRedirect(url)
	except:
		pass
	if IntervieTracking.objects.filter(applicant=applicant,interviewer=user,vacancy=vacancy).exists():
		url = reverse('conduct_interview', kwargs={'slug': slug})
		messages.add_message(request, messages.SUCCESS, 'You have interviewed this intern')
		return HttpResponseRedirect(url)
	if GeneralAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
		# url = reverse('technical_questions', kwargs={'slug': slug,'pk':pk})
		# messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
		# return HttpResponseRedirect(url)
		answers = GeneralAnswer.objects.filter(interviewer=request.user,applicant=applicant)
		context_dict['answers'] =answers
		if request.method == "POST" and 'generaledit' in request.POST:
			data = GeneralAnswer.objects.filter(applicant=applicant,interviewer=request.user)
			for p in data:
				k =str(p.id)
				score= 'editscore'+k
				response ='editresponse'+ k
				remarks ='editremarks'+ k
				hidden = 'hidden' + k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				hidden = request.POST.get(hidden)
				an=GeneralAnswer.objects.get(id=hidden)
				an.score = score
				an.remark=remarks
				an.save()

			url = reverse('technical_questions', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
	else:
		if ApplicantGeneralQuestion.objects.filter(applicant__id=pk).exists():
			questions= ApplicantGeneralQuestion.objects.filter(applicant=applicant)
			context_dict['questions'] =questions
		else:
			ques= GeneralQuestion.objects.first()
			ApplicantGeneralQuestion.objects.create(question=ques,applicant=applicant)
			questions= GeneralQuestion.objects.exclude(id=ques.id).order_by('?').distinct()[:1]
			for question in questions:
				ApplicantGeneralQuestion.objects.create(question=question,applicant=applicant)
			questions= ApplicantGeneralQuestion.objects.filter(applicant=applicant)
			context_dict['questions'] =questions
		if request.method == "POST":
			questions = ApplicantGeneralQuestion.objects.filter(applicant=applicant)
			for p in questions:
				k =str(p.id)
				score= 'score'+k
				response ='response'+ k
				remarks ='remarks'+ k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				GeneralAnswer.objects.create(applicant=applicant,question=p,score=score,
					answer=response,interviewer=request.user,remark=remarks)
			url = reverse('technical_questions', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
		
	return render(request,'staff/interviews/general_questions.html',context_dict)



@login_required
def technical_questions(request, slug,pk):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=pk)
	context_dict['applicant']= applicant
	academic = AcademicQualification.objects.filter(applicant=applicant,vacancy=vacancy).first()
	

		
	if academic.degree.course_group.group == "ICT":
		context_dict['ICT'] = 'ICT'

		# if academic.speciality.speciality == "Project Management, Monitoring and Evaluation Track":
		# 	projectanswers = ProjectManagementAnswer.objects.filter(interviewer=user,applicant=applicant)
		# 	context_dict['projectanswers'] =projectanswers
		# elif academic.speciality.speciality == "Information Security Track":
		# 	infoanswers = InformationSecurityAnswer.objects.filter(interviewer=user,applicant=applicant)
		# 	context_dict['infoanswers'] =infoanswers
		# elif academic.speciality.speciality == "Network and Infrastructure Engineering Track":
		# 	netanswers = NetworksAnswer.objects.filter(interviewer=user,applicant=applicant)
		# 	context_dict['netanswers'] =netanswers
		# elif academic.speciality.speciality == "System/Applications Development Track":
		# 	pass
		# elif academic.speciality.speciality == "Research and Innovation Track":
		# 	pass
		# if academic.degree.course_group.group == "AGRICULTURE":
		# context_dict['AGRICULTURE'] = 'AGRICULTURE'
		# if AgricultureAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
		# 	agricanswers = AgricultureAnswer.objects.filter(interviewer=request.user,applicant=applicant)
		# 	context_dict['agricanswers'] =agricanswers
		# 	if request.method == "POST" and 'agricanswersanswersnedit' in request.POST:
		# 		engineerdata = AgricultureAnswer.objects.filter(applicant=applicant,interviewer=request.user)
		# 		for p in engineerdata:
		# 			k =str(p.id)
		# 			score= 'ageditscore'+k
		# 			response ='ageditresponse'+ k
		# 			remarks ='ageditremarks'+ k
		# 			hidden = 'aghidden' + k
		# 			score =  request.POST.get(score)
		# 			remarks = request.POST.get(remarks)
		# 			response = request.POST.get(response)
		# 			hidden = request.POST.get(hidden)
		# 			an=AgricultureAnswer.objects.get(id=hidden)
		# 			an.score = score
		# 			an.remark=remarks
		# 			an.save()

		# 		url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
		# 		messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
		# 		return HttpResponseRedirect(url)
		# else:
		# 	if ApplicantAgricultureQuestion.objects.filter(applicant__id=pk).exists():
		# 		agriculture= ApplicantAgricultureQuestion.objects.filter(applicant=applicant)[:7]
		# 		context_dict['agriculture'] =agriculture
		# 	else:
		# 		agricultures= AgricultureQuestion.objects.order_by('?').distinct()[:7]
		# 		for question in agricultures:
		# 			ApplicantAgricultureQuestion.objects.create(question=question,applicant=applicant)
		# 		agriculture= ApplicantAgricultureQuestion.objects.filter(applicant=applicant)
		# 		context_dict['agriculture'] =agriculture
		# 	if request.method == "POST" and 'technicalagriculture' in request.POST:
		# 		aquestions = ApplicantAgricultureQuestion.objects.filter(applicant=applicant)
		# 		for p in aquestions:
		# 			k =str(p.id)
		# 			score= 'agriscore'+k
		# 			response ='agriresponse'+ k
		# 			remarks ='agriremarks'+ k
		# 			score =  request.POST.get(score)
		# 			remarks = request.POST.get(remarks)
		# 			response = request.POST.get(response)
		# 			AgricultureAnswer.objects.create(applicant=applicant,question=p,score=score,
		# 				answer=response,interviewer=request.user,remark=remarks)
		# 		url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
		# 		messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
		# 		return HttpResponseRedirect(url)
		if InformationSecurityAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			infoanswers = InformationSecurityAnswer.objects.filter(interviewer=user,applicant=applicant)
			# appsanswers = ApplicationsAnswer.objects.filter(interviewer=user,applicant=applicant)
			projectanswers = ProjectManagementAnswer.objects.filter(interviewer=user,applicant=applicant)
			netanswers = NetworksAnswer.objects.filter(interviewer=user,applicant=applicant)
			context_dict['infoanswers'] =infoanswers
			# context_dict['appsanswers'] =appsanswers
			context_dict['projectanswers'] =projectanswers
			context_dict['netanswers'] =netanswers
			if request.method == "POST" and 'ictedit' in request.POST:
				infodata = InformationSecurityAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in infodata:
					k =str(p.id)
					score= 'esscore'+k
					hidden ='esshidden'+ k
					remarks ='esremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					hidden = request.POST.get(hidden)
					an=InformationSecurityAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()
				# appsdata = ApplicationsAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				# for p in appsdata:
				# 	k =str(p.id)
				# 	score= 'pascore'+k
				# 	hidden ='pashidden'+ k
				# 	remarks ='paremarks'+ k
				# 	score =  request.POST.get(score)
				# 	remarks = request.POST.get(remarks)
				# 	hidden = request.POST.get(hidden)
				# 	an=ApplicationsAnswer.objects.get(id=hidden)
				# 	an.score = score
				# 	an.remark=remarks
				# 	an.save()
				prodata = ProjectManagementAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in prodata:
					k =str(p.id)
					score= 'ppscore'+k
					hidden ='ppshidden'+ k
					remarks ='ppremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					hidden = request.POST.get(hidden)
					an=ProjectManagementAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()
				netdata= NetworksAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in netdata:
					k =str(p.id)
					score= 'nnscore'+k
					hidden ='nnshidden'+ k
					remarks ='nnremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					hidden = request.POST.get(hidden)
					an=NetworksAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)

		else:	
			if ApplicantInformationSecurityQuestion.objects.filter(applicant__id=pk).exists():
				security= ApplicantInformationSecurityQuestion.objects.filter(applicant=applicant)[:1]
				context_dict['security'] =security
			else:
				securities= InformationSecurityQuestion.objects.order_by('?').distinct()[:1]
				for question in securities:
					ApplicantInformationSecurityQuestion.objects.create(question=question,applicant=applicant)
				security= ApplicantInformationSecurityQuestion.objects.filter(applicant=applicant)
				context_dict['security'] =security

			# if InternApplicationsQuestion.objects.filter(applicant__id=pk).exists():
			# 	applications= InternApplicationsQuestion.objects.filter(applicant=applicant)[:1]
			# 	context_dict['applications'] =applications
			# else:
			# 	applications= ApplicationsQuestion.objects.order_by('?').distinct()[:1]
			# 	for question in applications:
			# 		InternApplicationsQuestion.objects.create(question=question,applicant=applicant)
			# 	applications= ApplicantInformationSecurityQuestion.objects.filter(applicant=applicant)[:1]
			# 	context_dict['applications'] =applications


			if ApplicantProjectManagementQuestion.objects.filter(applicant__id=pk).exists():
				projects= ApplicantProjectManagementQuestion.objects.filter(applicant=applicant)[:1]
				context_dict['projects'] =projects
			else:
				projects= ProjectManagementQuestion.objects.order_by('?').distinct()[:1]
				for question in projects:
					ApplicantProjectManagementQuestion.objects.create(question=question,applicant=applicant)
				projects= ApplicantProjectManagementQuestion.objects.filter(applicant=applicant)[:1]
				context_dict['projects'] =projects

			if ApplicantNetworksQuestion.objects.filter(applicant__id=pk).exists():
				networks= ApplicantNetworksQuestion.objects.filter(applicant=applicant)[:1]
				context_dict['networks'] =networks
			else:
				networks= NetworksQuestion.objects.order_by('?').distinct()[:1]
				for question in networks:
					ApplicantNetworksQuestion.objects.create(question=question,applicant=applicant)
				networks= ApplicantNetworksQuestion.objects.filter(applicant=applicant)[:1]
				context_dict['networks'] =networks
			if request.method == "POST" and 'technicalict' in request.POST:
				questions = ApplicantInformationSecurityQuestion.objects.filter(applicant=applicant)
				for p in questions:
					k =str(p.id)
					score= 'sscore'+k
					response ='sresponse'+ k
					remarks ='sremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					InformationSecurityAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				# question = InternApplicationsQuestion.objects.filter(applicant=applicant)
				# for p in question:
				# 	k =str(p.id)
				# 	score= 'aascore'+k
				# 	response ='aaresponse'+ k
				# 	remarks ='aaremarks'+ k
				# 	scores =  request.POST.get(score)
				# 	remarks = request.POST.get(remarks)
				# 	response = request.POST.get(response)
				# 	ApplicationsAnswer.objects.create(applicant=applicant,question=p,score=scores,answer=response,interviewer=request.user,remark=remarks)
				questio = ApplicantProjectManagementQuestion.objects.filter(applicant=applicant)
				for p in questio:
					k =str(p.id)
					score= 'pscore'+k
					response ='presponse'+ k
					remarks ='premarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					ProjectManagementAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)

				questi = ApplicantNetworksQuestion.objects.filter(applicant=applicant)
				for p in questi:
					k =str(p.id)
					score= 'nscore'+k
					response ='nresponse'+ k
					remarks ='nremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					NetworksAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)


	if academic.degree.course_group.group == "AGRICULTURE":
		context_dict['AGRICULTURE'] = 'AGRICULTURE'
		if AgricultureAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			agricanswers = AgricultureAnswer.objects.filter(interviewer=request.user,applicant=applicant)
			context_dict['agricanswers'] =agricanswers
			if request.method == "POST" and 'agricanswersanswersnedit' in request.POST:
				engineerdata = AgricultureAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in engineerdata:
					k =str(p.id)
					score= 'ageditscore'+k
					response ='ageditresponse'+ k
					remarks ='ageditremarks'+ k
					hidden = 'aghidden' + k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					hidden = request.POST.get(hidden)
					an=AgricultureAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)
		else:
			if ApplicantAgricultureQuestion.objects.filter(applicant__id=pk).exists():
				agriculture= ApplicantAgricultureQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['agriculture'] =agriculture
			else:
				agricultures= AgricultureQuestion.objects.order_by('?').distinct()[:3]
				for question in agricultures:
					ApplicantAgricultureQuestion.objects.create(question=question,applicant=applicant)
				agriculture= ApplicantAgricultureQuestion.objects.filter(applicant=applicant)
				context_dict['agriculture'] =agriculture
			if request.method == "POST" and 'technicalagriculture' in request.POST:
				aquestions = ApplicantAgricultureQuestion.objects.filter(applicant=applicant)
				for p in aquestions:
					k =str(p.id)
					score= 'agriscore'+k
					response ='agriresponse'+ k
					remarks ='agriremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					AgricultureAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
				return HttpResponseRedirect(url)

	if academic.degree.course_group.group == "EDUCATION":
		context_dict['EDUCATION'] = 'EDUCATION'
		if EducationAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			educationanswers = EducationAnswer.objects.filter(interviewer=request.user,applicant=applicant)
			context_dict['educationanswers'] =educationanswers
			if request.method == "POST" and 'educationedit' in request.POST:
				educationdata = EducationAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in educationdata:
					k =str(p.id)
					score= 'ededitscore'+k
					response ='ededitresponse'+ k
					remarks ='ededitremarks'+ k
					hidden = 'edhidden' + k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					hidden = request.POST.get(hidden)
					an=EducationAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)
		else:
			if ApplicantEducationQuestion.objects.filter(applicant__id=pk).exists():
				education= ApplicantEducationQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['education'] =education
			else:
				educations= EducationQuestion.objects.order_by('?').distinct()[:3]
				for question in educations:
					ApplicantEducationQuestion.objects.create(question=question,applicant=applicant)
				education= ApplicantEducationQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['education'] =education
			if request.method == "POST" and 'technicaleducation' in request.POST:
				eduquestions = ApplicantEducationQuestion.objects.filter(applicant=applicant)
				for p in eduquestions:
					k =str(p.id)
					score= 'eduscore'+k
					response ='eduresponse'+ k
					remarks ='eduremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					EducationAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
				return HttpResponseRedirect(url)



	if academic.degree.course_group.group == "HEALTH":
		context_dict['HEALTH'] = 'HEALTH'
		if HealthAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			healthanswers = HealthAnswer.objects.filter(interviewer=request.user,applicant=applicant)
			context_dict['healthanswers'] =healthanswers
			if request.method == "POST" and 'hanswersnedit' in request.POST:
				healthdata = HealthAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in healthdata:
					k =str(p.id)
					score= 'heditscore'+k
					response ='heditresponse'+ k
					remarks ='heditremarks'+ k
					hidden = 'hhidden' + k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					hidden = request.POST.get(hidden)
					an=HealthAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)
		else:
			if ApplicantHealthQuestion.objects.filter(applicant__id=pk).exists():
				health= ApplicantHealthQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['health'] =health
			else:
				healths= HealthQuestion.objects.order_by('?').distinct()[:3]
				for question in healths:
					ApplicantHealthQuestion.objects.create(question=question,applicant=applicant)
				health= ApplicantHealthQuestion.objects.filter(applicant=applicant)
				context_dict['health'] =health
			if request.method == "POST" and 'technicalhealth' in request.POST:
				aquestions = ApplicantHealthQuestion.objects.filter(applicant=applicant)
				for p in aquestions:
					k =str(p.id)
					score= 'hscore'+k
					response ='hresponse'+ k
					remarks ='hremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					HealthAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
				return HttpResponseRedirect(url)
	if academic.degree.course_group.group == "RESEARCH":
		context_dict['RESEARCH'] = 'RESEARCH'
		if ResearchAndDevelopmentAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			researchanswers = ResearchAndDevelopmentAnswer.objects.filter(interviewer=request.user,applicant=applicant)
			context_dict['researchanswers'] =researchanswers
			if request.method == "POST" and 'researchedit' in request.POST:
				data = ResearchAndDevelopmentAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in data:
					k =str(p.id)
					score= 'reditscore'+k
					response ='reditresponse'+ k
					remarks ='reditremarks'+ k
					hidden = 'rhidden' + k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					hidden = request.POST.get(hidden)
					an=ResearchAndDevelopmentAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)
		else:
			if ApplicantResearchAndDevelopmentQuestion.objects.filter(applicant__id=pk).exists():
				research= ApplicantResearchAndDevelopmentQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['research'] =research
			else:
				researches= ResearchAndDevelopmentQuestion.objects.order_by('?').distinct()[:3]
				for question in researches:
					ApplicantResearchAndDevelopmentQuestion.objects.create(question=question,applicant=applicant)
				research= ApplicantResearchAndDevelopmentQuestion.objects.filter(applicant=applicant)
				context_dict['research'] =research
			if request.method == "POST" and 'technicalresearch' in request.POST:
				aquestions = ApplicantResearchAndDevelopmentQuestion.objects.filter(applicant=applicant)
				for p in aquestions:
					k =str(p.id)
					score= 'researchscore'+k
					response ='researchresponse'+ k
					remarks ='researchremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					ResearchAndDevelopmentAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
				return HttpResponseRedirect(url)
	if academic.degree.course_group.group == "ENGINEERING":
		context_dict['ENGINEERING'] = 'ENGINEERING'
		if EngineeringAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			engineeringanswers = EngineeringAnswer.objects.filter(interviewer=request.user,applicant=applicant)
			context_dict['engineeringanswers'] =engineeringanswers
			if request.method == "POST" and 'engineeranswersnedit' in request.POST:
				engineerdata = EngineeringAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in engineerdata:
					k =str(p.id)
					score= 'eeditscore'+k
					response ='eeditresponse'+ k
					remarks ='eeditremarks'+ k
					hidden = 'ehidden' + k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					hidden = request.POST.get(hidden)
					an=EngineeringAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)
		else:
			if ApplicantEngineeringQuestion.objects.filter(applicant__id=pk).exists():
				engineering= ApplicantEngineeringQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['engineering'] =engineering
			else:
				engineerings= EngineeringQuestion.objects.order_by('?').distinct()[:3]
				for question in engineerings:
					ApplicantEngineeringQuestion.objects.create(question=question,applicant=applicant)
				engineering= ApplicantEngineeringQuestion.objects.filter(applicant=applicant)
				context_dict['engineering'] =engineering
			if request.method == "POST" and 'technicalengineering' in request.POST:
				aquestions = ApplicantEngineeringQuestion.objects.filter(applicant=applicant)
				for p in aquestions:
					k =str(p.id)
					score= 'engscore'+k
					response ='engresponse'+ k
					remarks ='engremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					EngineeringAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
				return HttpResponseRedirect(url)

	
	if academic.degree.course_group.group == "COMMUNICATION":
		context_dict['COMMUNICATION'] = 'COMMUNICATION'
		if CommunicationAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
			communicationanswers = CommunicationAnswer.objects.filter(interviewer=request.user,applicant=applicant)
			context_dict['communicationanswers'] =communicationanswers
			if request.method == "POST" and 'communicationsedit' in request.POST:
				comdata = CommunicationAnswer.objects.filter(applicant=applicant,interviewer=request.user)
				for p in comdata:
					k =str(p.id)
					score= 'comeditscore'+k
					response ='comeditresponse'+ k
					remarks ='comeditremarks'+ k
					hidden = 'comehidden' + k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					hidden = request.POST.get(hidden)
					an=CommunicationAnswer.objects.get(id=hidden)
					an.score = score
					an.remark=remarks
					an.save()

				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
				return HttpResponseRedirect(url)
		else:
			if ApplicantCommunicationQuestion.objects.filter(applicant__id=pk).exists():
				communication= ApplicantCommunicationQuestion.objects.filter(applicant=applicant)[:3]
				context_dict['communication'] =communication
			else:
				coms= CommunicationQuestion.objects.order_by('?').distinct()[:3]
				for question in coms:
					ApplicantCommunicationQuestion.objects.create(question=question,applicant=applicant)
				communication= ApplicantCommunicationQuestion.objects.filter(applicant=applicant)
				context_dict['communication'] =communication
			if request.method == "POST" and 'technicalcommunication' in request.POST:
				aquestionsc = ApplicantCommunicationQuestion.objects.filter(applicant=applicant)
				for p in aquestionsc:
					k =str(p.id)
					score= 'couscore'+k
					response ='couresponse'+ k
					remarks ='couremarks'+ k
					score =  request.POST.get(score)
					remarks = request.POST.get(remarks)
					response = request.POST.get(response)
					CommunicationAnswer.objects.create(applicant=applicant,question=p,score=score,
						answer=response,interviewer=request.user,remark=remarks)
				url = reverse('problemsolving_questions', kwargs={'slug': slug,'pk':pk})
				messages.add_message(request, messages.SUCCESS, 'Evaluation submitted successfullyk')
				return HttpResponseRedirect(url)

	

	
	return render(request,'staff/interviews/technical_questions.html',context_dict)




@login_required
def problemsolving_questions(request, pk,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=pk)
	context_dict['applicant']= applicant
	if ProblemSolvingAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
		answers = ProblemSolvingAnswer.objects.filter(interviewer=request.user,applicant=applicant)
		context_dict['answers'] =answers
		if request.method == "POST" and 'problemedit' in request.POST:
			data = ProblemSolvingAnswer.objects.filter(applicant=applicant,interviewer=request.user)
			for p in data:
				k =str(p.id)
				score= 'editscore'+k
				response ='editresponse'+ k
				remarks ='editremarks'+ k
				hidden = 'hidden' + k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				hidden = request.POST.get(hidden)
				an=ProblemSolvingAnswer.objects.get(id=hidden)
				an.score = score
				an.remark=remarks
				an.save()
			url = reverse('behavioral_questions', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
	else:
		if ApplicantProblemSolvingQuestion.objects.filter(applicant__id=pk).exists():
			questions= ApplicantProblemSolvingQuestion.objects.filter(applicant=applicant)[:1]
			context_dict['questions'] =questions
		else:
			questions= ProblemSolvingQuestion.objects.order_by('?').distinct()[:1]
			for question in questions:
				ApplicantProblemSolvingQuestion.objects.create(question=question,applicant=applicant)
			questions= ApplicantProblemSolvingQuestion.objects.filter(applicant=applicant)[:1]
			context_dict['questions'] =questions
		if request.method == "POST" and 'problemadd' in request.POST:
			questions = ApplicantProblemSolvingQuestion.objects.filter(applicant=applicant)
			for p in questions:
				k =str(p.id)
				score= 'score'+k
				response ='response'+ k
				remarks ='remarks'+ k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				ProblemSolvingAnswer.objects.create(applicant=applicant,question=p,score=score,
					answer=response,interviewer=request.user,remark=remarks)
			url = reverse('behavioral_questions', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
		
	return render(request,'staff/interviews/problem_questions.html',context_dict)


@login_required
def behavioral_questions(request, pk,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=pk)
	context_dict['applicant']= applicant
	if BehaviouralAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
		answers = BehaviouralAnswer.objects.filter(interviewer=request.user,applicant=applicant)
		context_dict['answers'] =answers
		if request.method == "POST" and 'behaveedit' in request.POST:
			data = BehaviouralAnswer.objects.filter(applicant=applicant,interviewer=request.user)
			for p in data:
				k =str(p.id)
				score= 'editscore'+k
				response ='editresponse'+ k
				remarks ='editremarks'+ k
				hidden = 'hidden' + k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				hidden = request.POST.get(hidden)
				an=BehaviouralAnswer.objects.get(id=hidden)
				an.score = score
				an.remark=remarks
				an.save()

			url = reverse('leadership_questions', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
	else:
		if ApplicantBehaviouralQuestion.objects.filter(applicant__id=pk).exists():
			questions= ApplicantBehaviouralQuestion.objects.filter(applicant=applicant)[:1]
			context_dict['questions'] =questions
		else:
			questions= BehaviouralQuestion.objects.order_by('?').distinct()[:1]
			for question in questions:
				ApplicantBehaviouralQuestion.objects.create(question=question,applicant=applicant)
			questions= ApplicantBehaviouralQuestion.objects.filter(applicant=applicant)[:1]
			context_dict['questions'] =questions
		if request.method == "POST" and 'behaveadd' in request.POST:
			questions = ApplicantBehaviouralQuestion.objects.filter(applicant=applicant)
			for p in questions:
				k =str(p.id)
				score= 'score'+k
				response ='response'+ k
				remarks ='remarks'+ k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				BehaviouralAnswer.objects.create(applicant=applicant,question=p,score=score,
					answer=response,interviewer=request.user,remark=remarks)
			url = reverse('leadership_questions', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
		
	return render(request,'staff/interviews/behavioral_questions.html',context_dict)


@login_required
def leadership_questions(request, pk,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=pk)
	context_dict['applicant']= applicant
	if LeadershipAnswer.objects.filter(interviewer=request.user,applicant=applicant).exists():
		answers = LeadershipAnswer.objects.filter(interviewer=request.user,applicant=applicant)
		context_dict['answers'] =answers
		if request.method == "POST" and 'leadedit' in request.POST:
			data = LeadershipAnswer.objects.filter(applicant=applicant,interviewer=request.user)
			for p in data:
				k =str(p.id)
				score= 'editscore'+k
				response ='editresponse'+ k
				remarks ='editremarks'+ k
				hidden = 'hidden' + k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				hidden = request.POST.get(hidden)
				an=LeadershipAnswer.objects.get(id=hidden)
				an.score = score
				an.remark=remarks
				an.save()

			url = reverse('complete_interview', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
	else:
		if ApplicantLeadershipQuestion.objects.filter(applicant__id=pk).exists():
			questions= ApplicantLeadershipQuestion.objects.filter(applicant=applicant)[:1]
			context_dict['questions'] =questions
		else:
			questions= LeadershipQuestion.objects.order_by('?').distinct()[:1]
			for question in questions:
				ApplicantLeadershipQuestion.objects.create(question=question,applicant=applicant)
			questions= ApplicantLeadershipQuestion.objects.filter(applicant=applicant)[:1]
			context_dict['questions'] =questions
		if request.method == "POST" and 'leadadd' in request.POST:
			questions = ApplicantLeadershipQuestion.objects.filter(applicant=applicant)
			for p in questions:
				k =str(p.id)
				score= 'score'+k
				response ='response'+ k
				remarks ='remarks'+ k
				score =  request.POST.get(score)
				remarks = request.POST.get(remarks)
				response = request.POST.get(response)
				LeadershipAnswer.objects.create(applicant=applicant,question=p,score=score,
					answer=response,interviewer=request.user,remark=remarks)
			url = reverse('complete_interview', kwargs={'slug': slug,'pk':pk})
			messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
		
	return render(request,'staff/interviews/leadership_questions.html',context_dict)




@login_required
def complete_interview(request, pk,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	vacancy_id = vacancy.id
	print(vacancy_id)
	context_dict={}
	context_dict['vacancy']= vacancy
	applicant = User.objects.get(id=pk)
	context_dict['applicant']= applicant
	if IntervieTracking.objects.filter(interviewer=request.user,applicant=applicant,vacancy=vacancy).exists():
		url = reverse('conduct_interview', kwargs={'slug': slug,'id':vacancy_id})
		messages.add_message(request, messages.INFO, 'You have evaluated this intern for this section')
		return HttpResponseRedirect(url)
	genera_total =0
	problem_total =0
	behavioral_total =0
	leadership_total =0
	technical_total =0
	generals = GeneralAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
	problems = ProblemSolvingAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
	behaves = BehaviouralAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
	leaderships = LeadershipAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
	academic = AcademicQualification.objects.filter(applicant=applicant,vacancy=vacancy).first()
	if academic.degree.course_group.group == "RESEARCH":
		techs = ResearchAndDevelopmentAnswer.objects.filter(applicant=applicant,interviewer=user)
		for g in techs:
			technical_total += g.score
	elif academic.degree.course_group.group == "AGRICULTURE":
		techs = AgricultureAnswer.objects.filter(applicant=applicant,interviewer=user)[:3]
		for g in techs:
			technical_total += g.score
	elif academic.degree.course_group.group == "ENGINEERING":
		techs = EngineeringAnswer.objects.filter(applicant=applicant,interviewer=user)[:3]
		for g in techs:
			technical_total += g.score
	elif academic.degree.course_group.group == "EDUCATION":
		techs = EducationAnswer.objects.filter(applicant=applicant,interviewer=user)[:3]
		for g in techs:
			technical_total += g.score

	elif academic.degree.course_group.group == "COMMUNICATION":
		techs = CommunicationAnswer.objects.filter(applicant=applicant,interviewer=user)[:3]
		for g in techs:
			technical_total += g.score

	elif academic.degree.course_group.group == "ICT":
		info_total=0
		pros_total=0
		nets_total =0
		apps_total = 0
		infos = InformationSecurityAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
		# apps = ApplicationsAnswer.objects.filter(applicant=applicant,interviewer=user)
		pros = ProjectManagementAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
		nets = NetworksAnswer.objects.filter(applicant=applicant,interviewer=user)[:1]
		for g in infos:
			info_total += g.score
		for g in pros:
			pros_total += g.score
		for g in nets:
			nets_total += g.score
		# for g in apps:
		# 	apps_total += g.score
		technical_total = info_total +  pros_total + nets_total + apps_total
	elif academic.degree.course_group.group == "HEALTH":
		techs = HealthAnswer.objects.filter(applicant=applicant,interviewer=user)[:3]
		for g in techs:
			technical_total += g.score
	for g in generals:
		genera_total += g.score
	for g in problems:
		problem_total += g.score
	for g in behaves:
		behavioral_total += g.score
	for g in leaderships:
		leadership_total += g.score
	
	total = genera_total + problem_total + behavioral_total +leadership_total +technical_total
	context_dict['total']= total
	context_dict['genera_total']= genera_total
	context_dict['problem_total']= problem_total
	context_dict['behavioral_total']= behavioral_total
	context_dict['leadership_total']= leadership_total
	context_dict['technical_total']= technical_total
	if request.method == "POST":
		form = CompleteInterViewForm(request.POST)
		if form.is_valid():
			f = form.save(commit=False)
			groomed = request.POST['groomed']
			communication = request.POST['communication']
			f.applicant =applicant
			f.interviewer =request.user
			f.vacancy=vacancy
			f.groomed =groomed
			f.communication=communication
			skilla = int(groomed)+int(communication)
			if InterviewsRemaining.objects.filter(applicant=applicant, vacancy=vacancy).exists():
				app=InterviewsRemaining.objects.filter(applicant=applicant, vacancy=vacancy).first()
				app.remaining += 1
				app.save()

			else:
				app=InterviewsRemaining.objects.create(applicant=applicant,remaining=1,vacancy=vacancy)
			acc=ApplicationTrack.objects.get(applicant=applicant, vacancy=vacancy)
			acc.interviewed =True
			acc.general +=genera_total
			acc.general_divider +=1
			acc.technical +=technical_total
			acc.technical_divider +=1
			acc.problem +=problem_total
			acc.problem_divider +=1
			acc.behavioral +=behavioral_total
			acc.behavioral_divider +=1
			acc.leadership +=leadership_total
			acc.skill +=skilla
			acc.skill_divider +=1
			acc.leadership_divider +=1
			if app.remaining == 2:
				acc.interviewcompleted = True
			acc.save()
			InterviewsScore.objects.create(applicant=applicant,interviewer=user,vacancy=vacancy,
				general=genera_total,technical=technical_total,problem=problem_total,
				behavioral=behavioral_total,total=total+skilla,leadership=leadership_total,skill=(int(groomed)+int(communication)))
			f.save()
			
			url = reverse('conduct_interview', kwargs={'slug': slug,'id':vacancy_id})
			messages.add_message(request, messages.SUCCESS, 'You have evaluated this intern for this section')
			return HttpResponseRedirect(url)
	else:
		form = CompleteInterViewForm()
		context_dict['form']=form
		return render(request,'staff/interviews/complete_questions.html',context_dict)


def interview_decline(request, slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	scores = ApplicationTrack.objects.filter(vacancy=vacancy,declined=True)
	context_dict['scores']= scores
	return render(request,'staff/interviews/decline_results.html',context_dict)

def basic_results(request,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	scores = InterviewsScore.objects.filter(applicant__applicationtrack__vacancy=vacancy)
	context_dict['scores']= scores
	return render(request,'staff/interviews/basic_results.html',context_dict)


def interview_rankings(request,slug):
	user = request.user
	if not user.is_staff:
		raise Http404
	vacancy = Vacancy.objects.get(slug=slug)
	context_dict={}
	context_dict['vacancy']= vacancy
	scores = ApplicationTrack.objects.filter(interviewed=True, vacancy=vacancy).order_by('total')
	paginator =Paginator(scores,400)
	page =request.GET.get('page')
	for obj in scores:
		obj.gen_avg = float(obj.general)/float(obj.general_divider)
		obj.tec_avg = float(obj.technical)/float(obj.technical_divider)
		obj.prob_avg = float(obj.problem)/float(obj.problem_divider)
		obj.behave_avg = float(obj.behavioral)/float(obj.behavioral_divider)
		obj.lead_avg = float(obj.leadership)/float(obj.leadership_divider)
		obj.skill_avg = float(obj.skill)/float(obj.skill_divider)
		obj.tall = obj.gen_avg + obj.tec_avg + obj.prob_avg + obj.behave_avg + float(obj.lead_avg) + float(obj.skill_avg) + float(obj.verification)
	context_dict['scores']= scores
	page =request.GET.get('page')
	try:
	    scores =paginator.page(page)
	    context_dict['scores']= scores
	except PageNotAnInteger:
	    scores=paginator.page(1)
	    context_dict['scores']= scores
	except EmptyPage:
	    scores=paginator.page(paginator.num_pages)
	    context_dict['scores']= scores
	return render(request,'staff/interviews/ranking.html',context_dict)


