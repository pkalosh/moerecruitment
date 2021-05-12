"""src URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from allauth.account import views as allauthviews
from django.conf import settings
from django.conf.urls.static import static
from applicants.views import index
<<<<<<< HEAD

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('', index),
    path('', include('applicants.urls')),
    path('', include('interviews.urls')),
    path('', include('adminspanel.urls')),
    path('summernote/', include('django_summernote.urls')),
    
] +static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
=======
from users.views import *
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),
    path('applicants/', include(('applicants.urls','applicants'), namespace='applicants')),
    path('', include('interviews.urls')),
    path('', include('adminspanel.urls')),
    path('summernote/', include('django_summernote.urls')),
    path('accounts/', include(('users.urls','account'),namespace='accounts')),
    path('account/', include('users.passwords.urls')),
    path('logout/', LogoutView.as_view(), name='logout'),
    
]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
