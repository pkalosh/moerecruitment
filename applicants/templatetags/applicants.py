from django import template
from applicants.models import *
import datetime
today = datetime.datetime.today()
register =template.Library()
@register.inclusion_tag('staff/applicants.html')
def applicants_list(event=None):
	return {'applicants':Vacancy.objects.filter(job_process_completed=False).order_by('-pk')}
