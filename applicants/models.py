from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

from src.validators import validate_file_extension,validate_image_extension
from django.core.validators import MaxValueValidator, MinValueValidator
from django.core.validators import RegexValidator
from django.template.defaultfilters import slugify
#from django_countries.fields import CountryField

class AcademicLevel(models.Model):
	level = models.CharField(max_length=300)
	def __str__(self):
		return self.level

class SkillGrouping(models.Model):
	group = models.CharField(max_length=200)

	def __str__(self):
		return self.group

class DegreeQualification(models.Model):
	course_group = models.ForeignKey(SkillGrouping,on_delete=models.CASCADE,null=True,blank=True,default=1)
	course = models.CharField(max_length=300)
	def __str__(self):
		return self.course

class Specialization(models.Model):
    speciality =models.CharField(max_length=400)
    def __str__(self):
    	return  self.speciality

	
class University(models.Model):
	university = models.CharField(max_length=500)
	def __str__(self):
		return self.university
		
class GraduationYear(models.Model):
	year = models.IntegerField(default=2017)
	active = models.BooleanField(default=True)
	def __str__(self):
		return str(self.year)
	

class ClassHonour(models.Model):
	class_honors = models.CharField(max_length=250, verbose_name='class Honours')

	class Meta:
		verbose_name_plural='ClassHonours'
	def __str__(self):
		return self.class_honors



class JobTerm(models.Model):
	term = models.CharField(max_length=500)
	def __str__(self):
		return self.term
GENDER_CHOICES=(
	('MALE', 'Male'),
	('FEMALE', 'Female'),
	)
MARRITAL_CHOICES=(
	('MARRIED', 'Married'),
	('DIVORCED', 'Divorced'),
	('SINGLE', 'Single'),
	)

CITIZENSHIP=(
	('Kenyan', 'KEnyan'),
	)


QUESTION=(
	('YES', 'YES'),
	('NO', 'NO'),
	)
QUESTION=(
	('YES', 'YES'),
	('NO', 'NO'),
	)

class Vacancy(models.Model):
	position = models.CharField(max_length=500)
	job_reference= models.CharField(max_length=500)
	minimum_qualification = models.ForeignKey(AcademicLevel, on_delete=models.CASCADE, verbose_name="Minimum Qualification(e.g Bachelors Degree)")
	expected_level  = models.CharField(max_length=500, verbose_name="Expected Level(e.g Entry Level)")
	experience_required  = models.CharField(max_length=500, verbose_name="Experience Required(e.g 5 Years)")
	job_terms  = models.ForeignKey(JobTerm,on_delete=models.CASCADE, verbose_name="Job Terms(e.g Contract)")
	remuneration  = models.CharField(max_length=500, verbose_name="Remuneration")
	job_description = models.TextField(verbose_name="Qualifications, Skills & Experience")
	job_responsibility = models.TextField(verbose_name="Responsibilities")
	# job_skills = models.TextField(verbose_name="Required Skills")
	deadline =models.DateField(verbose_name="Deadline")
	number_of_positions = models.IntegerField(default=1)
	slug=models.SlugField(blank=True,null=True, max_length=500)
	job_process_completed =models.BooleanField(default=False)
	short_listing_panelists = models.IntegerField(default=5,null=True,blank=True)
	screening_panelists = models.IntegerField(default=2,null=True,blank=True)
	to_shortlist = models.IntegerField(default=2,null=True,blank=True)
	to_reject = models.IntegerField(default=0,null=True,blank=True)
	to_pend=models.IntegerField(default=1,null=True,blank=True)


	def save(self,*args,**kwargs):
		self.slug=slugify(self.position)
		super(Vacancy, self).save(*args,**kwargs)
	def __str__(self):
		return self.position
	class Meta:
		verbose_name_plural='Vacancies'



class County(models.Model):
	code = models.CharField(max_length=10,null=True,blank=True)
	county=models.CharField(max_length=200)

	def __str__(self):
		return self.county
	class Meta:
		verbose_name_plural='Counties'



class Constituency(models.Model):
	county = models.ForeignKey(County,on_delete= models.CASCADE)
	constituent=models.CharField(max_length=200)

	def __str__(self):
		return self.constituent
	class Meta:
		verbose_name_plural='Constituencies'

class Tribe(models.Model):
	tribe=models.CharField(max_length=200)

	def __str__(self):
		return self.tribe
	class Meta:
		verbose_name_plural='Tribes'

class PersonalDetail(models.Model):
	applicant = models.OneToOneField(User, on_delete=models.CASCADE,blank=True,null=True)
	mobile  = models.CharField(max_length=10, verbose_name="Phone Number",validators=[RegexValidator(r'^\d{1,10}$'),RegexValidator(regex='^.{10}$' ,message='Format: 0718099959', code='nomatch')])
	postal_address = models.CharField(max_length = 50, verbose_name='Current Postal Address') 
	postal_code  = models.CharField(max_length = 7, verbose_name='Postal Code')
	town = models.CharField(max_length = 50, verbose_name='City/Town')
	#country = CountryField()
	county = models.ForeignKey(County, verbose_name='County of Birth ', on_delete=models.CASCADE)
	constituency = models.ForeignKey(Constituency, verbose_name='Subcounty', on_delete=models.CASCADE)
	ward = models.CharField(max_length=200, verbose_name='Ward')
	id_number  = models.CharField(max_length = 200 ,verbose_name='National ID/Passport Number')
	gender= models.CharField(max_length=200, choices=GENDER_CHOICES)
	birth_date = models.DateField(verbose_name="Date of Birth")
	marital_status = models.CharField(max_length=200, verbose_name='Marital Status', choices=MARRITAL_CHOICES)
	tribe = models.ForeignKey(Tribe,on_delete=models.CASCADE, verbose_name="Tribe")
	kra_pin = models.CharField(max_length=200, verbose_name="KRA PIN")
	current_salary = models.CharField(max_length=200,verbose_name="Current Salary")
	expected_salary = models.CharField(max_length=200,  verbose_name="Expected Salary")
	arrested = models.CharField(max_length=20)
	arrested_reason =models.CharField(max_length=200, verbose_name="if Yes, give reason",null=True,blank=True)
	disability = models.CharField(max_length=300)
	disability_reason =models.CharField(max_length=20, verbose_name="if Yes,state",null=True,blank=True)
	serving = models.CharField(max_length=300)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	def __str__(self):
		return self.applicant.username

class AcademicQualification(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE)
	academic_level = models.ForeignKey(AcademicLevel, on_delete=models.CASCADE)
	degree = models.ForeignKey(DegreeQualification, on_delete=models.CASCADE, null=True, blank=True, verbose_name='Select BSC you graduated with')
	university_name = models.CharField(max_length=300,  null=True,blank=True)
	university = models.ForeignKey(University, null=True,blank=True,on_delete=models.CASCADE,verbose_name="From which university did you graduate?")
	honors = models.ForeignKey(ClassHonour, on_delete=models.CASCADE,null=True,blank=True, verbose_name="Honors(Optional)")
	year = models.ForeignKey(GraduationYear, on_delete=models.CASCADE, verbose_name="Year of Graduation")
	speciality = models.ForeignKey(Specialization, on_delete=models.CASCADE,null=True,blank=True, verbose_name="Area of Specialization(Refer  to the guide above(Optional))")
	course = models.CharField(max_length=500, verbose_name='Course')
	institution = models.CharField(max_length=300)
	grade = models.CharField(max_length=300)

	start_date = models.DateField(verbose_name="Start Date")
	end_date = models.DateField(verbose_name="End Date")
	certificate_number = models.CharField(max_length=500)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

	def __str__(self):
		return self.applicant.username

class ProfessionalQualification(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE)
	course = models.CharField(max_length=500, verbose_name='Course')
	institution = models.CharField(max_length=300)
	grade = models.CharField(max_length=300)
	certificate = models.FileField(upload_to="Professional Certificates",verbose_name="Certificate",null=True,blank=True)
	start_date = models.DateField(verbose_name="Start Date")
	end_date = models.DateField(verbose_name="End Date")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username
class ProfessionalMembership(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.CharField(max_length=500, verbose_name='Professional Body')
    member_number = models.CharField(max_length=300)
    date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

    def __str__(self):
        return self.applicant.username

class Employemnt(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    company = models.CharField(max_length=200)
    start_date = models.DateField(verbose_name="Start Date")
    end_date = models.DateField(verbose_name="End Date")
    job_title = models.CharField(max_length=200, verbose_name="Job Title")
    duties = models.TextField(verbose_name="Duties,(Avoid using special characters, use comma separated list instead)")
    exit_reason = models.CharField(max_length=300, verbose_name='Exit Reason')
    date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

    def __str__(self):
        return self.applicant.username

class ApplicantQuestion(models.Model):
	applicant = models.OneToOneField(User, on_delete=models.CASCADE,blank=True,null=True)
	objection = models.CharField(max_length=20)
	objection_reason =models.CharField(max_length=200, verbose_name="if Yes, give reason",null=True,blank=True)
	arrested = models.CharField(max_length=20)
	arrested_reason =models.CharField(max_length=200, verbose_name="if Yes, give reason",null=True,blank=True)
	disability = models.CharField(max_length=300)
	disability_reason =models.CharField(max_length=20, verbose_name="if Yes,state",null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

	
	def __str__(self):
		return self.applicant.username

class ProfessionalCertificate(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE)
	certification = models.CharField(max_length=600, verbose_name="Certifications Done e.g Software Development",)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username



class Referee(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE)
	title = models.CharField(max_length=250, verbose_name='Title(Mr /Mrs etc)')
	name = models.CharField(max_length=250, verbose_name="Name(First Name and Last Name)")
	mobile = models.CharField(max_length=250, verbose_name='Phone Number')
	email = models.EmailField(null=True,blank=True)
	profession = models.CharField(max_length=250)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username


class StatutoryAttachment(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE)
	document_name = models.CharField(max_length=500)
	document = models.FileField(upload_to ='GoodConduct',validators=[validate_file_extension],help_text="only pdf files allowed")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	def __str__(self):
		return self.applicant.username






class ApplicationTrack(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE)
	applied = models.BooleanField(default=True, verbose_name='Complete')
	date_applied = models.DateTimeField(auto_now_add=True)
	reference = models.CharField(max_length=200, null=True,blank=True)
	
	vacancy = models.ForeignKey(Vacancy,on_delete=models.CASCADE)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	#Shortlisting Fileds
	screened_recommended = models.BooleanField(default=False)
	shortlisted = models.BooleanField(default=False)
	shortlisted_by = models.ForeignKey(User,null=True,blank=True, related_name ="pdtp_shortlisted_by", on_delete=models.CASCADE)
	date_shortlisted = models.DateTimeField(null=True,blank=True)
	rejected = models.BooleanField(default=False)
	pending = models.BooleanField(default=False)
	solved = models.BooleanField(default=False)
	#Interview Fields
	interviewed = models.BooleanField(default=False)
	applicant_interviewed_by_me = models.ForeignKey(User, related_name="applicant_interviewed_by_me", on_delete=models.CASCADE, null=True, blank=True)
	date_interviewed = models.DateTimeField(null=True,blank=True)
	interviewcompleted = models.BooleanField(default=False)
	notrecommended = models.BooleanField(default=False)

	#Confirmation Fields
	confirmed = models.BooleanField(default=False)
	confirmed_by = models.ForeignKey(User, null=True,blank=True,related_name ="pdtp_confirmed_by", on_delete=models.CASCADE)
	date_confirmed = models.DateTimeField(null=True,blank=True)
	shortlistingcompleted = models.BooleanField(default=False)
	#Verification Fields
	verified = models.BooleanField(default=False)
	verified_by = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True,related_name="verified_by")
	verification_comment = models.CharField(max_length=200,null=True,blank=True)
	
	#Selection Fields
	selected = models.BooleanField(default=False)
	buffered = models.BooleanField(default=False)
	available = models.BooleanField(default=False)
	not_available = models.BooleanField(default=False)
	reasonforunavailability = models.CharField(max_length=300, null=True,blank=True)
	
	#Scoring Fields
	qualification_shortlist = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	qualification_shortlist_divider = models.IntegerField(default=0)
	experience_shortlist = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	experience_shortlist_divider = models.IntegerField(default=0)
	professional_shortlist_divider = models.IntegerField(default=0)
	ict_shortlist_divider = models.IntegerField(default=0)
	communication_shortlist_divider = models.IntegerField(default=0)
	statutory_shortlist_divider = models.IntegerField(default=0)

	professional_shortlist = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	ict_shortlist = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	communication_shortlist = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	statutory_shortlist = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)

	qualification_shortlist_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	experience_shortlist_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	professional_shortlist_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	ict_shortlist_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	communication_shortlist_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	statutory_shortlist_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	verification = models.IntegerField(default=0)
	general = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	general_divider = models.IntegerField(default=0)
	technical = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	technical_divider = models.IntegerField(default=0)
	problem_divider = models.IntegerField(default=0)
	behavioral_divider = models.IntegerField(default=0)
	leadership_divider = models.IntegerField(default=0)
	skill_divider = models.IntegerField(default=0)

	problem = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	behavioral = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	leadership = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	skill = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)

	general_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	technical_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	problem_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	behavioral_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	leadership_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	skill_avg = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	shortlisting_total = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)
	total = models.DecimalField(decimal_places=2,max_digits=65,default=0.00)

	
	def save(self,*args,**kwargs):


		gequal_short=0.00
		exper_short =0.00
		prof_short=0.00
		ict_short=0.00
		comm_short=0.00
		stat_short =0.00
		if self.qualification_shortlist_divider > 0:
			gequal_short = self.qualification_shortlist / self.qualification_shortlist_divider
		if self.experience_shortlist_divider > 0:
			exper_short = self.experience_shortlist /self.experience_shortlist_divider
		if self.professional_shortlist_divider > 0:
			prof_short = self.professional_shortlist/self.professional_shortlist_divider
		if self.ict_shortlist_divider > 0:
			ict_short =self.ict_shortlist /self.ict_shortlist_divider
		if self.communication_shortlist_divider > 0:
			comm_short = self.communication_shortlist/self.communication_shortlist_divider
		if self.statutory_shortlist_divider > 0:
			stat_short = self.statutory_shortlist/self.statutory_shortlist_divider
		self.qualification_shortlist_avg=gequal_short
		self.experience_shortlist_avg =exper_short
		self.professional_shortlist_avg =prof_short
		self.ict_shortlist_avg =ict_short
		self.communication_shortlist_avg=comm_short
		self.statutory_shortlist_avg=stat_short
		self.shortlisting_total = self.qualification_shortlist_avg +self.experience_shortlist_avg +self.professional_shortlist_avg +self.ict_shortlist_avg +self.communication_shortlist_avg +self.statutory_shortlist_avg


		gen=0.00
		tec =0.00
		pro=0.00
		beh=0.00
		ski=0.00
		lead =0.00
		if self.general_divider > 0:
			gen = self.general / self.general_divider
		if self.technical_divider > 0:
			tec = self.technical /self.technical_divider
		if self.problem_divider > 0:
			pro = self.problem/self.problem_divider
		if self.behavioral_divider > 0:
			beh =self.behavioral/self.behavioral_divider
		if self.skill_divider > 0:
			ski = self.skill/self.skill_divider
		if self.leadership_divider > 0:
			lead = self.leadership/self.leadership_divider
		self.general_avg=gen
		self.technical_avg =tec
		self.problem_avg =pro
		self.behavioral_avg =beh
		self.leadership_avg=lead
		self.skill_avg=ski
		self.total = self.general_avg +self.technical_avg +self.problem_avg +self.leadership_avg +self.behavioral_avg +self.skill_avg +self.verification
		super(ApplicationTrack, self).save(*args,**kwargs)
	def __str__(self):
		return self.applicant.email
