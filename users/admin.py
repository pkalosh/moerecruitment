from django.contrib import admin
from .models import User,EmailActivation

class UserAdmin(admin.ModelAdmin):
    search_fields=['email','username','first_name','last_name']
admin.site.register(User,UserAdmin)
admin.site.register(EmailActivation)
