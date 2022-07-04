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
	('Kenyan', 'Kenyan'),
	)


QUESTION=(
	('YES', 'YES'),
	('NO', 'NO'),
	)
QUESTION=(
	('YES', 'YES'),
	('NO', 'NO'),
	)

TERMS=(
	('Permanent & Pensionable', 'Permanent & Pensionable'),
	('Contract', 'Contract'),
	('Five year contract renewable once', 'Five year contract renewable once'),
	)

class StateDepartment(models.Model):
	name = models.CharField(max_length=300)

	def __str__(self):
		return self.name

class Vacancy(models.Model):
	position = models.CharField(max_length=500, null=True,blank=True)
	state_department = models.ForeignKey(StateDepartment, on_delete=models.CASCADE,null=True, blank=True)
	job_reference= models.CharField(max_length=500, null=True,blank=True)
	minimum_qualification = models.ForeignKey(AcademicLevel,null=True, blank=True, on_delete=models.CASCADE, verbose_name="Minimum Qualification(e.g Bachelors Degree)")
	expected_level  = models.CharField(max_length=500, verbose_name="Expected Level(e.g Entry Level)")
	experience_required  = models.CharField(max_length=500, verbose_name="Experience Required(e.g 5 Years)")
	job_terms  = models.ForeignKey(JobTerm,on_delete=models.CASCADE,null=True,blank=True, verbose_name="Job Terms(e.g Contract)")
	remuneration  = models.CharField(max_length=500, verbose_name="Remuneration", null=True,blank=True)
	job_description = models.TextField(verbose_name="Qualifications, Skills & Experience", null=True,blank=True)
	job_responsibility = models.TextField(verbose_name="Responsibilities", null=True,blank=True)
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
class StationCounty(models.Model):
	code = models.CharField(max_length=10,null=True,blank=True)
	county=models.CharField(max_length=200)

	def __str__(self):
		return self.county
	class Meta:
		verbose_name_plural='Station County'

class SubCounty(models.Model):
	county = models.ForeignKey(StationCounty,on_delete= models.CASCADE)
	sub_county=models.CharField(max_length=200)

	class Meta:
		verbose_name_plural="Station Subcounty"

	def __str__(self):
		return self.sub_county

class Constituency(models.Model):
	county = models.ForeignKey(County,null=True,blank=True,on_delete= models.CASCADE)
	constituent=models.CharField(max_length=200)

	def __str__(self):
		return self.constituent
	class Meta:
		verbose_name_plural='Constituencies'

class Ward(models.Model):
	county = models.ForeignKey(County,on_delete= models.CASCADE)
	ward=models.CharField(max_length=200)

	def __str__(self):
		return self.ward
	class Meta:
		verbose_name_plural='SubCounties'

class Tribe(models.Model):
	tribe=models.CharField(max_length=200)

	def __str__(self):
		return self.tribe
	class Meta:
		verbose_name_plural='Tribes'

class PersonalDetail(models.Model):
	applicant = models.OneToOneField(User, on_delete=models.CASCADE,blank=True,null=True)

	title = models.CharField(max_length=200, verbose_name="Title(Mr/Mrs/Ms )", null=True, blank=True)
	birth_date = models.DateField(verbose_name="Date of Birth")
	id_number  = models.CharField(max_length = 200 ,verbose_name='National ID/Passport Number')
	kra_pin = models.CharField(max_length=200, verbose_name="KRA PIN", null=True, blank=True)
	gender= models.CharField(max_length=200, choices=GENDER_CHOICES)
	Nationality = models.CharField(max_length=300,null=True,blank=True)
	tribe = models.ForeignKey(Tribe,null=True,blank=True,on_delete=models.CASCADE, verbose_name="Ethnicity")
	county = models.ForeignKey(County,null=True,blank=True, verbose_name='Home County', on_delete=models.CASCADE)
	constituency = models.ForeignKey(Constituency,null=True,blank=True, verbose_name='Constituency', on_delete=models.CASCADE)
	ward = models.ForeignKey(Ward,null=True,blank=True, verbose_name="SubCounty",max_length=200, on_delete=models.CASCADE)
	mobile  = models.CharField(max_length=10, verbose_name="Mobile Number",validators=[RegexValidator(r'^\d{1,10}$'),RegexValidator(regex='^.{10}$' ,message='Format: 0718099959', code='nomatch')])
	postal_address = models.CharField(max_length = 50, verbose_name='Current Postal Address') 
	postal_code  = models.CharField(max_length = 7, verbose_name='Postal Code')
	town = models.CharField(max_length = 50, verbose_name='City/Town')
	marital_status = models.CharField(max_length=200, verbose_name='Marital Status', choices=MARRITAL_CHOICES)
	alternative_contact_person = models.CharField(max_length=200, null=True, blank=True,  verbose_name="Alternative contact person Full Name")
	alternative_contact_mobile = models.CharField(max_length=20,null=True,blank=True,  verbose_name="Alternative contact person Mobile Number")
	disability = models.CharField(max_length=300)
	disability_reason =models.CharField(max_length=20, verbose_name="if Yes,state",null=True,blank=True)
	nc_registration_no = models.CharField(max_length=200,null=True,blank=True, verbose_name="Details of Registration with the National Council for People with Disabilities (Registration No. and date)")		
	arrested = models.CharField(max_length=20,null=True,blank=True)
	arrested_reason =models.CharField(max_length=200, verbose_name="If Yes, state nature of offence, the year and duration of conviction ",null=True,blank=True)
	dismissed_from_position  =models.CharField(max_length=20, verbose_name="if Yes,state",null=True,blank=True)
	dismissmisal_reason  =models.CharField(max_length=20, verbose_name="If Yes, State reason (s) for dismissal/removal",null=True,blank=True)
	effective_date = models.DateField(null=True, blank=True)
	placement_county = models.ForeignKey(StationCounty,null=True,blank=True, related_name="placement_county", verbose_name='First Preferred placement/Station County', on_delete=models.CASCADE)
	station_sub_county = models.ForeignKey(SubCounty,null=True,blank=True, related_name="sub_counties", verbose_name='First Preferred placement/Station Sub counties', on_delete=models.CASCADE)
	placement_county1 = models.ForeignKey(StationCounty,null=True,blank=True, related_name="placement_county1", verbose_name='Second Preferred placement/Station County', on_delete=models.CASCADE)
	station_sub_county1 = models.ForeignKey(SubCounty,null=True,blank=True, related_name="sub_counties1", verbose_name='Second Preferred placement/Station Sub counties', on_delete=models.CASCADE)
	placement_county2 = models.ForeignKey(StationCounty,null=True,blank=True, related_name="placement_county2", verbose_name='Third Preferred placement/Station County', on_delete=models.CASCADE)
	station_sub_county2 = models.ForeignKey(SubCounty,null=True,blank=True, related_name="sub_counties2", verbose_name='Third Preferred placement/Station Sub counties', on_delete=models.CASCADE)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	def __str__(self):
		return self.applicant.username

class AcademicQualification(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	year = models.CharField(max_length=200,verbose_name="Graduation Year:From /To",null=True,blank=True)
	university = models.ForeignKey(University, null=True,blank=True,on_delete=models.CASCADE,verbose_name="From which university did you graduate?")
	university_name = models.CharField(max_length=300, verbose_name="Other Universities",  null=True,blank=True)
	academic_level = models.ForeignKey(AcademicLevel, on_delete=models.CASCADE,null=True,blank=True)
	vacancy = models.ForeignKey(Vacancy,null=True,blank=True, on_delete=models.CASCADE)
	degree = models.ForeignKey(DegreeQualification, on_delete=models.CASCADE, null=True, blank=True, verbose_name='Award/Attainment')
	specialization = models.CharField(max_length=400, verbose_name="Specialization (e.g. Economics, Finance)",  null=True,blank=True)
	subject_1 = models.ForeignKey(Specialization, on_delete=models.CASCADE,null=True,blank=True, verbose_name="Specialization Subject 1")
	subject_2 = models.ForeignKey(Specialization, on_delete=models.CASCADE,null=True,blank=True,related_name="subj", verbose_name="Specialization Subject 2")
	honors = models.ForeignKey(ClassHonour, on_delete=models.CASCADE,null=True,blank=True, verbose_name="Honors(Optional)")
	certificate_number = models.CharField(max_length=500, verbose_name="Certificate Serial Number")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

	def __str__(self):
		return self.applicant.username

class SecondaryQualification(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	year = models.CharField(max_length=200,verbose_name="Completion Year, eg. 2019,2020",null=True,blank=True)
	secondary_school = models.CharField(max_length=300, null=True,blank=True,verbose_name="Secondary/High school?")
	vacancy = models.ForeignKey(Vacancy,null=True,blank=True, on_delete=models.CASCADE)
	grade = models.CharField(max_length=200, null=True,blank=True, verbose_name="KCSE Grade: eg, A, A+, or GPA")
	certificate_number = models.CharField(max_length=500, verbose_name="KCSE Certificate Serial Number")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

	def __str__(self):
		return self.applicant.username

class ProfessionalQualification(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	course = models.CharField(max_length=500, verbose_name='Course', null=True,blank=True)
	institution = models.CharField(max_length=300,null=True,blank=True)
	specialization = models.CharField(max_length=300, null=True,blank=True, verbose_name="Specialization/Subject (e. g Counselling, Human Resource e.t.c)")
	grade = models.CharField(max_length=300)
	start_date = models.DateField(verbose_name="Start Date")
	end_date = models.DateField(verbose_name="End Date")
	certificate = models.FileField(upload_to="Professional Certificates",verbose_name="Certificate", null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username

class RelevantQualification(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	course = models.CharField(max_length=500, verbose_name='Course/Training', null=True,blank=True)
	institution = models.CharField(max_length=300,null=True,blank=True)
	grade = models.CharField(max_length=300)
	start_date = models.DateField(verbose_name="Start Date")
	end_date = models.DateField(verbose_name="End Date")
	certificate = models.FileField(upload_to="Professional Certificates",verbose_name="Certificate", null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username

class ProfessionalMembership(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
    body = models.CharField(max_length=500, verbose_name='Professional Body', null=True,blank=True)
    member_number = models.CharField(max_length=300, null=True,blank=True)
    membership_type = models.CharField(max_length=300, null=True,blank=True, verbose_name="Membership Type (e.g Associate, Full etc)")
    date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    date_of_renewal = models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return self.applicant.username

class Employemnt(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
    start_date = models.DateField(verbose_name="Start Date", null=True,blank=True)
    end_date = models.DateField(verbose_name="End Date", null=True,blank=True)
    job_title = models.CharField(max_length=200, verbose_name="Job Title", null=True,blank=True)
    job_group = models.CharField(max_length=200, verbose_name="Job Group/Grade/Scale", null=True,blank=True)
    gross_monthly_salary = models.CharField(max_length=200, null=True, blank=True,verbose_name="Gross Monthly Salary (Ksh)")
    company = models.CharField(max_length=200, verbose_name="Institution/ Organization", null=True,blank=True)
    duties = models.CharField(max_length=500,verbose_name="Duties/Activities", null=True,blank=True)
    exit_reason = models.CharField(max_length=500, verbose_name='Exit Reason', null=True,blank=True)
    date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

    def __str__(self):
        return self.applicant.username

class ApplicantQuestion(models.Model):
	applicant = models.OneToOneField(User, on_delete=models.CASCADE,blank=True,null=True)
	objection = models.CharField(max_length=200)
	objection_reason =models.CharField(max_length=200, verbose_name="if Yes, give reason",null=True,blank=True)
	arrested = models.CharField(max_length=200)
	arrested_reason =models.CharField(max_length=200, verbose_name="If Yes, state nature of offence, the year and duration of conviction",null=True,blank=True)
	disability = models.CharField(max_length=300)
	disability_reason =models.CharField(max_length=200, verbose_name="if Yes, State Nature of disability, Details of Registration with the National Council for People with Disabilities (Registration No. and date)",null=True,blank=True)
	dismissed_from_position  =models.CharField(max_length=200, verbose_name="Have you ever been dismissed or otherwise removed from employment?, if Yes state and give effective dates",null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	
	def __str__(self):
		return self.applicant.username


class PublicServant(models.Model):
	applicant= models.OneToOneField(User, on_delete=models.CASCADE, null=True,blank=True)
	institution = models.CharField(max_length=300, verbose_name="Ministry/State Department/ County/Other Public Institutions:", null=True, blank=True)
	current_work_station = models.CharField(max_length=250, verbose_name="Current Work Station (County& Sub County)",null=True, blank=True)
	employment_number = models.CharField(max_length=200, verbose_name="Personal/Employment No:", null=True, blank=True)
	current_position = models.CharField(max_length=200, verbose_name="Present Substantive Post:", null=True, blank=True)
	job_group = models.CharField(max_length=300, verbose_name="Job group/Scale/Grade:", null=True, blank=True)
	date_of_current_appointment = models.DateField(verbose_name="Date of Current Appointment (MM/DD/YYYY)", null=True, blank=True)
	upgraded_post = models.CharField(max_length=300, verbose_name="Upgraded post (where applicable):", null=True, blank=True)
	effective_date_of_previous_appointment = models.DateField(verbose_name="effective date of previous appointment (MM/DD/YYYY):", null=True, blank=True)
	#On Secondment (where applicable): 
	organization = models.CharField(max_length=300,null=True, blank=True)
	designation = models.CharField(max_length=300,null=True, blank=True)
	job_group1 = models.CharField(max_length=300,verbose_name="Job Group/Grade:",null=True, blank=True)
	terms_of_service = models.CharField(max_length=300, verbose_name="Terms of Service:", choices=TERMS,null=True, blank=True)
	other = models.CharField(max_length=400, verbose_name="Other, Please specify:", null=True, blank=True)
	current_employer = models.CharField(max_length=200,null=True, blank=True, verbose_name="Current Employer( Where applicable)")
	position_held = models.CharField(max_length=200, null=True, blank=True)
	effective_date_for = models.DateField(null=True,verbose_name="Effective Date (MM/DD/YYYY)", blank=True)
	gross_salary = models.CharField(max_length=200, null=True, blank=True, verbose_name="Gross Salary (Monthly) KSH :")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)

	def __str__(self):
		return self.applicant.username

class ProfessionalCertificate(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	certification = models.CharField(max_length=600, verbose_name="Certifications Done e.g Software Development",null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username

class SkillsAndResponsbilities(models.Model):
	applicant = models.OneToOneField(User, on_delete=models.CASCADE, null=True,blank=True)
	duties = models.TextField(verbose_name="Briefly State your current duties, responsibilities and assignments (if any),(Avoid using special characters, use comma separated list instead)")
	abilities = models.TextField(verbose_name="Please give details of your abilities, skills and experience which you consider relevant to the position applied for.  This information may include an outline of your most recent achievements and your reasons for applying for this post")
	date_submitted=models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username

class Referee(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	title = models.CharField(max_length=250, verbose_name='Title(Mr /Mrs etc)')
	name = models.CharField(max_length=250, verbose_name="Name(First Name and Last Name)")
	mobile = models.CharField(max_length=250, verbose_name='Phone Number')
	email = models.EmailField(null=True,blank=True)
	postal_address = models.CharField(max_length=250,null=True,blank=True, verbose_name="Postal Address")
	occupation = models.CharField(max_length=250,null=True,blank=True)
	period = models.CharField(max_length=25, verbose_name="Period for which the referee has known you",null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	def __str__(self):
		return self.applicant.username


class StatutoryAttachment(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	document_name = models.CharField(max_length=500)
	document = models.FileField(upload_to ='GoodConduct',validators=[validate_file_extension],help_text="only pdf files allowed")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	def __str__(self):
		return self.applicant.username


class PositionDuties(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	current_duties = models.TextField(null=True,blank=True,verbose_name="Briefly State your current duties, responsibilities and assignments (if any)")
	skills = models.TextField(null=True,blank=True,verbose_name="Please give details of your abilities, skills and experience which you consider relevant to the position applied for.  This information may include an outline of your most recent achievements and your reasons for applying for this post")

class Declaration(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	declare = models.BooleanField(default=False,verbose_name="I certify that the particulars given on this form are correct and understand that any incorrect or misleading information may lead to disqualification and/or legal action..")
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	def __str__(self):
		return self.applicant.username





class ApplicationTrack(models.Model):
	applicant = models.ForeignKey(User, on_delete=models.CASCADE, null=True,blank=True)
	applied = models.BooleanField(default=True, verbose_name='Complete')
	date_applied = models.DateTimeField(auto_now_add=True)
	reference = models.CharField(max_length=200, null=True,blank=True)
	
	vacancy = models.ForeignKey(Vacancy,on_delete=models.CASCADE,null=True,blank=True)
	date_submitted = models.DateTimeField(auto_now_add=True,null=True,blank=True)


	#Shortlisting Fileds
	screened_recommended = models.BooleanField(default=False)
	shortlisted = models.BooleanField(default=False)
	shortlisted_by = models.ForeignKey(User,null=True,blank=True, related_name ="pdtp_shortlisted_by", on_delete=models.CASCADE)
	date_shortlisted = models.DateTimeField(null=True,blank=True)
	rejected = models.BooleanField(default=False)
	reason = models.CharField(max_length=200, null=True,blank=True, verbose_name="Give Reason(Max 200 Char)")

	pending = models.BooleanField(default=False)

	reason_pending = models.CharField(max_length=200, null=True,blank=True, verbose_name="Give Reason(Max 200 Char)")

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
