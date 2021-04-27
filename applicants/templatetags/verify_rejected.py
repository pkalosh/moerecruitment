from django import template
from applicants.models import *

register =template.Library()
@register.inclusion_tag('staff/verify_rejected.html')
def rejected_list(event=None):
	return {'recruits':Vacancy.objects.filter(job_process_completed=False)}
