from django import template
from applicants.models import *
import datetime
today = datetime.datetime.today()
register =template.Library()
@register.inclusion_tag('staff/recruits.html')
def recruits_list(event=None):
	return {'recruits':Vacncy.objects.filter(deadline__gte=today).order_by('-pk')}
