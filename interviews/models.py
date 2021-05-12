from django.db import models
# from tinymce.models import models.TextField
from applicants.models import *
from users.models import User


class Interview(models.Model):
	status = models.CharField(max_length=200,choices=QUESTION)
# Create your models here.
class GeneralQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantGeneralQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(GeneralQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.applicant.username

class GeneralAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantGeneralQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='intervewed_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username

		return self.applicant.username


class CommunicationQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantCommunicationQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(CommunicationQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.applicant.username

class CommunicationAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantCommunicationQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='interviewed_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username



class EducationQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantEducationQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(EducationQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.applicant.username

class EducationAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantEducationQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='interviwed_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username

class InformationSecurityQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantInformationSecurityQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(InformationSecurityQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class InformationSecurityAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantInformationSecurityQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='interview_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username






class NetworksQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantNetworksQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(NetworksQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class NetworksAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantNetworksQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='interv_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username		




class ApplicationsQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)
	def __str__(self):
		return self.question

class ApplicantApplicationsQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicationsQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question
class ApplicationsAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantApplicationsQuestion,on_delete=models.CASCADE)
	score = models.IntegerField(default=2,null=True)
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='intervi_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username




class ProjectManagementQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question
class ApplicantProjectManagementQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ProjectManagementQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class ProjectManagementAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantProjectManagementQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='inter_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username



		


class EngineeringQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)
	def __str__(self):
		return self.question

class ApplicantEngineeringQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(EngineeringQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class EngineeringAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantEngineeringQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='int_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username


class AgricultureQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantAgricultureQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(AgricultureQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class AgricultureAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantAgricultureQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username





class HealthQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantHealthQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(HealthQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class HealthAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantHealthQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='view_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username		



class ResearchAndDevelopmentQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question


class ApplicantResearchAndDevelopmentQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ResearchAndDevelopmentQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question


class ResearchAndDevelopmentAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantResearchAndDevelopmentQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='Viwer_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username


class ProblemSolvingQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question


class ApplicantProblemSolvingQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ProblemSolvingQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class ProblemSolvingAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantProblemSolvingQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='viewe_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username


class BehaviouralQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantBehaviouralQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(BehaviouralQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question

class BehaviouralAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantBehaviouralQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='vi_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username


class LeadershipQuestion(models.Model):
	question = models.TextField()
	score = models.IntegerField()
	answer = models.TextField(null=True,blank=True)

	def __str__(self):
		return self.question

class ApplicantLeadershipQuestion(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(LeadershipQuestion,on_delete=models.CASCADE)
	
	def __str__(self):
		return self.question.question


class LeadershipAnswer(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	question = models.ForeignKey(ApplicantLeadershipQuestion,on_delete=models.CASCADE)
	score = models.IntegerField()
	answer = models.TextField(null=True)
	interviewer = models.ForeignKey(User, related_name='v_by',on_delete=models.CASCADE)
	remark = models.CharField(max_length=700, null=True)
	date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.applicant.username



RECOMENDCOICE=(
	('RECOMMEND', 'RECOMMEND'),
	('NOT RECOMMENDED', 'NOT RECOMMENDED'),
	)
class IntervieTracking(models.Model):
	applicant = models.ForeignKey(User,on_delete=models.CASCADE)
	interviewer = models.ForeignKey(User, related_name='applicant_interviewd_by',on_delete=models.CASCADE)
	groomed = models.IntegerField(default=0, verbose_name="Neatly groomed (Not necessarily in suit BUT NEAT)")
	communication = models.IntegerField(default=0, verbose_name="Communication skills/Clarity of expression/confidence/Poised")
	recommended = models.CharField(default=False,choices=RECOMENDCOICE, max_length=700)
	
	general_comment = models.TextField(verbose_name="Which County besides your home county do you prefer to be deployed?")
	date = models.DateTimeField(auto_now_add=True)
	vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
	def __str__(self):
		return self.applicant.username

class InterviewsRemaining(models.Model):
	total = models.IntegerField(default=2)
	applicant = models.ForeignKey(User, related_name="remaining_interviews_per_applicant",on_delete=models.CASCADE)
	remaining = models.IntegerField(default=0)
	vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
<<<<<<< HEAD
=======
	date = models.DateTimeField(auto_now_add=True)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
	def __str__(self):
		return self.applicant.username



class InterviewsScore(models.Model):
	total = models.IntegerField(default=0)
	applicant = models.ForeignKey(User,on_delete=models.CASCADE,related_name="applicant_inter_score")
	interviewer = models.ForeignKey(User,on_delete=models.CASCADE,related_name="interview_scored_by")
	general = models.IntegerField(default=0)
	technical = models.IntegerField(default=0)
	problem = models.IntegerField(default=0)
	behavioral = models.IntegerField(default=0)
	leadership = models.IntegerField(default=0)
	skill = models.IntegerField(default=0)
	vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
<<<<<<< HEAD
=======
	date = models.DateTimeField(auto_now_add=True)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
	
	def __str__(self):
		return self.applicant.username
