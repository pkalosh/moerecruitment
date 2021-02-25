from django.contrib import admin
from .models import *
class ShortlistingEvaluationAdmin(admin.ModelAdmin):
	search_fields=['applicant__email',]
admin.site.register(ShortlistingEvaluation,ShortlistingEvaluationAdmin)


class ShortlistingRemainingAdmin(admin.ModelAdmin):
	search_fields=['applicant__email',]
admin.site.register(ShortlistingRemaining,ShortlistingRemainingAdmin)

class ShortlistingTrackingAdmin(admin.ModelAdmin):
	search_fields=['applicant__email',]
admin.site.register(ShortlistingTracking,ShortlistingTrackingAdmin)



class ScreeningRemainingAdmin(admin.ModelAdmin):
	search_fields=['applicant__email',]
admin.site.register(ScreeningRemaining,ScreeningRemainingAdmin)


class ScreeningTrackingAdmin(admin.ModelAdmin):
	search_fields=['applicant__email',]
admin.site.register(ScreeningTracking,ScreeningTrackingAdmin)