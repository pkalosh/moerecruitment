from django.db import models
from applicants.models import Vacancy
from django.contrib.auth import get_user_model
User = get_user_model()
RECOMENDCOICE=(
	('RECOMMEND', 'RECOMMEND'),
	('NOT RECOMMENDED', 'NOT RECOMMENDED'),
	)
class ShortlistingEvaluation(models.Model):
    qualification = models.IntegerField(default=0, verbose_name="Relevant Qualifications")
    experience = models.IntegerField(default=0, verbose_name="Relevant Experience")
    professional = models.IntegerField(default=0, verbose_name="Professional Qualifications, Licenses and Memberships")
    ict = models.IntegerField(default=0, verbose_name="ICT Skills")
    communication = models.IntegerField(default=0, verbose_name="Communication Skills")
    statutory = models.IntegerField(default=0, verbose_name="Statutory Requirements")
    # parameter = models.Foreig,Key(ShortlistingParameter, on_delete=models.CASCADE)
    total = models.IntegerField(default=0)
    applicant = models.ForeignKey(User,on_delete=models.CASCADE)
    shortlisted_by = models.ForeignKey(User,on_delete=models.CASCADE,related_name="scored_by")
    general_comment = models.TextField(verbose_name="General Comment(Also comment on the candidates mastery of the skill area)")
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
    date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.applicant.email

class ShortlistingRemaining(models.Model):
    total = models.IntegerField(default=2)
    applicant = models.ForeignKey(User,on_delete=models.CASCADE)
    remaining = models.IntegerField(default=0)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
    date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.applicant.email

class ShortlistingTracking(models.Model):
    applicant = models.ForeignKey(User,on_delete=models.CASCADE)
    shortlisted_by = models.ForeignKey(User, related_name='intern_interviewd_by',on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
    def __str__(self):
        return self.applicant.email



class ScreeningRemaining(models.Model):
    applicant = models.ForeignKey(User,on_delete=models.CASCADE)
    remaining = models.IntegerField(default=0)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
    date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.applicant.email

class ScreeningTracking(models.Model):
    applicant = models.ForeignKey(User,on_delete=models.CASCADE)
    shortlisted_by = models.ForeignKey(User, related_name='applicant_screened_by',on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True,blank=True)
    rejected = models.BooleanField(default=False)
    reason = models.CharField(max_length=200, null=True,blank=True, verbose_name="Give Reason(Max 200 Char)")
    pending = models.BooleanField(default=False)
    reason_pending = models.CharField(max_length=200, null=True,blank=True, verbose_name="Give Reason(Max 200 Char)")
    shortlisted = models.BooleanField(default=False)
    def __str__(self):
        return self.applicant.email




RECIPIENT = (
    ("All Applicants", "All Applicants"),
    ("Shortlisted Applicants", "Shortlisted Applicants"),
	("Pending Applicants", "Pending Applicants"),
	("Rejected Applicants", "Rejected Applicants"),
	("Interviewed Applicants", "Interviewed Applicants"),
	("Selected Applicants", "Selected Applicants"),
	
)
class Broadcast(models.Model):
    subject = models.CharField(max_length=500)
    sent_by = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    recipient = models.CharField(max_length=200, choices=RECIPIENT)
<<<<<<< HEAD
    cohort = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True, blank=True)
=======
    cohort = models.ForeignKey(Vacancy, on_delete=models.CASCADE, verbose_name="Vacancy", null=True, blank=True)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    class Meta:
        ordering = ('-timestamp',)
    def __str__(self):
        return self.subject


class Document(models.Model):
    message = models.ForeignKey(Broadcast,on_delete=models.CASCADE)
    doc = models.FileField('Document', upload_to='mydocs/', null=True, blank=True)
    @property
    def filename(self):
        name = self.document.name.split("/")[1].replace('_',' ').replace('-',' ')
        return name
    def __str__(self):
        return self.message.subject