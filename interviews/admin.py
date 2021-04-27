from django.contrib import admin
from .models import *


admin.site.register(GeneralQuestion)
# admin.site.register(BuiltQuestion)
admin.site.register(CommunicationQuestion)
admin.site.register(EducationQuestion)
admin.site.register(InformationSecurityQuestion)
admin.site.register(NetworksQuestion)
admin.site.register(ApplicationsQuestion)
admin.site.register(ProjectManagementQuestion)

admin.site.register(EngineeringQuestion)
admin.site.register(AgricultureQuestion)
admin.site.register(ResearchAndDevelopmentQuestion)
admin.site.register(HealthQuestion)
admin.site.register(Interview)
# admin.site.register(LawQuestion)
admin.site.register(ProblemSolvingQuestion)
admin.site.register(BehaviouralQuestion)
admin.site.register(LeadershipQuestion)
class GeneralAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(GeneralAnswer,GeneralAnswerAdmin)
admin.site.register(InformationSecurityAnswer)
class NetworksAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(NetworksAnswer, NetworksAnswerAdmin)
class ApplicationsAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ApplicationsAnswer,ApplicationsAnswerAdmin)
class ProjectManagementAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ProjectManagementAnswer, ProjectManagementAnswerAdmin)
class EngineeringAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(EngineeringAnswer,EngineeringAnswerAdmin)
class AgricultureAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(AgricultureAnswer,AgricultureAnswerAdmin)
class ResearchAndDevelopmentAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ResearchAndDevelopmentAnswer,ResearchAndDevelopmentAnswerAdmin)
class HealthAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(HealthAnswer,HealthAnswerAdmin)

class ProblemSolvingAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ProblemSolvingAnswer,ProblemSolvingAnswerAdmin)
class BehaviouralAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(BehaviouralAnswer,BehaviouralAnswerAdmin)
class LeadershipAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(LeadershipAnswer,LeadershipAnswerAdmin)
admin.site.register(ApplicantResearchAndDevelopmentQuestion)
class InterviewsRemainingAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(InterviewsRemaining,InterviewsRemainingAdmin)

class IntervieTrackingAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(IntervieTracking,IntervieTrackingAdmin)
admin.site.register(ApplicantGeneralQuestion)

class ApplicantInformationSecurityQuestionAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ApplicantInformationSecurityQuestion,ApplicantInformationSecurityQuestionAdmin)


admin.site.register(ApplicantNetworksQuestion)

admin.site.register(ApplicantApplicationsQuestion)

class ApplicantProjectManagementQuestionAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ApplicantProjectManagementQuestion,ApplicantProjectManagementQuestionAdmin)
class ApplicantEngineeringQuestionAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(ApplicantEngineeringQuestion, ApplicantEngineeringQuestionAdmin)
admin.site.register(ApplicantAgricultureQuestion)
admin.site.register(ApplicantHealthQuestion)
admin.site.register(ApplicantProblemSolvingQuestion)
admin.site.register(ApplicantCommunicationQuestion)
admin.site.register(ApplicantBehaviouralQuestion)
admin.site.register(ApplicantLeadershipQuestion)
admin.site.register(ApplicantEducationQuestion)
class EducationAnswerAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(EducationAnswer,EducationAnswerAdmin)
class InterviewsScoreAdmin(admin.ModelAdmin):
	search_fields=['applicant__username',]
admin.site.register(InterviewsScore,InterviewsScoreAdmin)
admin.site.register(CommunicationAnswer)
