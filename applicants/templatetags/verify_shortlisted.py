from django import template
from applicants.models import *

register =template.Library()
@register.inclusion_tag('staff/verify_sholist.html')
def shortlisted_list(event=None):
	return {'recruits':Vacancy.objects.filter(job_process_completed=False)}
