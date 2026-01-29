from django.db import models
from django.contrib.auth import get_user_model
from applicants.models import Vacancy

User = get_user_model()

RECOMMENDCHOICE = (
    ('RECOMMEND', 'RECOMMEND'),
    ('NOT RECOMMENDED', 'NOT RECOMMENDED'),
)

RECIPIENT = (
    ("All Applicants", "All Applicants"),
    ("Shortlisted Applicants", "Shortlisted Applicants"),
    ("Pending Applicants", "Pending Applicants"),
    ("Rejected Applicants", "Rejected Applicants"),
    ("Interviewed Applicants", "Interviewed Applicants"),
    ("Selected Applicants", "Selected Applicants"),
)


class ShortlistingEvaluation(models.Model):
    qualification = models.IntegerField(
        default=0, verbose_name="Relevant Qualifications", null=True, blank=True
    )
    experience = models.IntegerField(
        default=0, verbose_name="Relevant Experience", null=True, blank=True
    )
    professional = models.IntegerField(
        default=0,
        verbose_name="Professional Qualifications, Licenses and Memberships",
        null=True,
        blank=True,
    )
    ict = models.IntegerField(default=0, verbose_name="ICT Skills", null=True, blank=True)
    communication = models.IntegerField(default=0, verbose_name="Communication Skills", null=True, blank=True)
    statutory = models.IntegerField(default=0, verbose_name="Statutory Requirements", null=True, blank=True)
    total = models.IntegerField(default=0, null=True, blank=True)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    shortlisted_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="scored_by", null=True, blank=True
    )
    general_comment = models.TextField(
        null=True,
        blank=True,
        verbose_name="General Comment (Also comment on the candidate's mastery of the skill area)"
    )
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.applicant.email if self.applicant else "No applicant"


class ShortlistingRemaining(models.Model):
    total = models.IntegerField(default=2, null=True, blank=True)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    remaining = models.IntegerField(default=0, null=True, blank=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.applicant.email if self.applicant else "No applicant"


class ShortlistingTracking(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    shortlisted_by = models.ForeignKey(
        User,
        related_name="intern_interviewed_by",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    date = models.DateTimeField(auto_now_add=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.applicant.email if self.applicant else "No applicant"


class ScreeningRemaining(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    remaining = models.IntegerField(default=0, null=True, blank=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.applicant.email if self.applicant else "No applicant"


class ScreeningTracking(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    shortlisted_by = models.ForeignKey(
        User,
        null=True,
        blank=True,
        related_name="applicant_screened_by",
        on_delete=models.CASCADE,
    )
    date = models.DateTimeField(auto_now_add=True)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, null=True, blank=True)
    rejected = models.BooleanField(default=False)
    reason = models.CharField(max_length=200, null=True, blank=True, verbose_name="Give Reason (Max 200 Char)")
    pending = models.BooleanField(default=False)
    reason_pending = models.CharField(max_length=200, null=True, blank=True, verbose_name="Give Reason (Max 200 Char)")
    shortlisted = models.BooleanField(default=False)

    def __str__(self):
        return self.applicant.email if self.applicant else "No applicant"


class Broadcast(models.Model):
    subject = models.CharField(max_length=500, null=True, blank=True)
    sent_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    recipient = models.CharField(max_length=200, choices=RECIPIENT, null=True, blank=True)
    cohort = models.ForeignKey(Vacancy, on_delete=models.CASCADE, verbose_name="Vacancy", null=True, blank=True)

    class Meta:
        ordering = ("-timestamp",)

    def __str__(self):
        return self.subject if self.subject else "No Subject"


class Document(models.Model):
    message = models.ForeignKey(Broadcast, on_delete=models.CASCADE, null=True, blank=True)
    doc = models.FileField("Document", upload_to="mydocs/", null=True, blank=True)

    @property
    def filename(self):
        if self.doc:
            return self.doc.name.split("/")[-1].replace("_", " ").replace("-", " ")
        return ""

    def __str__(self):
        return self.message.subject if self.message else "No Broadcast"
