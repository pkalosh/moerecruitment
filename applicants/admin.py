from django.contrib import admin
from .models import *
from django_summernote.admin import SummernoteModelAdmin

class VacancyAdmin(SummernoteModelAdmin):
    repopulated_fields={'slug':('position',)}
    summernote_fields = ('job_description','job_responsibility','job_skills')
admin.site.register(Vacancy,VacancyAdmin)
admin.site.register(AcademicLevel)
admin.site.register(County)
admin.site.register(Constituency)
admin.site.register(Ward)
admin.site.register(Tribe)
class PersonalDetailAdmin(admin.ModelAdmin):
    search_fields=['applicant__email',]
admin.site.register(PersonalDetail,PersonalDetailAdmin)
# admin.site.register(QualificationLevel)
admin.site.register(JobTerm)
admin.site.register(AcademicQualification)
admin.site.register(ProfessionalQualification)
admin.site.register(ProfessionalMembership)
admin.site.register(Employemnt)
admin.site.register(ApplicantQuestion)
admin.site.register(ProfessionalCertificate)
admin.site.register(Referee)
admin.site.register(SkillGrouping)
admin.site.register(GraduationYear)
admin.site.register(ClassHonour)
admin.site.register(University)
admin.site.register(DegreeQualification)
admin.site.register(Specialization)
admin.site.register(StatutoryAttachment)
admin.site.register(SubCounty)
admin.site.register(StationCounty)
admin.site.register(SecondaryQualification)
class ApplicationTrackRemainingAdmin(admin.ModelAdmin):
    search_fields=['applicant__email',]
    list_filter =['vacancy',]
admin.site.register(ApplicationTrack,ApplicationTrackRemainingAdmin)

admin.site.register(StateDepartment)
admin.site.register(PositionDuties)

admin.site.register(Declaration)
admin.site.register(PublicServant)
admin.site.register(SkillsAndResponsbilities)
admin.site.register(RelevantQualification)
