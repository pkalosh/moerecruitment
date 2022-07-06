
from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from django.conf import settings
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_text
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from mailer import send_mail
from django.utils.crypto import get_random_string
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login ,get_user_model
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, FormView, DetailView, View, UpdateView
from django.utils.decorators import method_decorator
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.contrib import messages
from django.http import HttpResponse,Http404,HttpResponseRedirect
from django.shortcuts import render, redirect
from django.views.generic.edit import FormMixin 
from src.mixins import NextUrlMixin,requestFormAttachMixin
from django.utils.http import is_safe_url
from .forms import LoginForm, RegisterForm,ReactivateEmailForm
from .models import User, EmailActivation
from django.utils.safestring import mark_safe
from .signals import user_logged_in
from django.contrib.messages.views import SuccessMessageMixin
import datetime
from src import settings
from django.db.models import Q
from users.forms import RegisterForm
today = datetime.datetime.today()
from users.models import User
from django.contrib.auth.hashers import make_password
from django.template.loader import render_to_string
from django.core.mail import send_mail,send_mass_mail,get_connection, EmailMultiAlternatives

from src.token_generator import account_activation_token
def register(request):
    form=RegisterForm(request.POST)
    if request.method == 'POST':
        form=RegisterForm(request.POST)
        # farmerform=FarmForm(request.POST,request.FILES)
        if form.is_valid():
            #print(form)
            email=form.cleaned_data.get('email')
            #print(email)
            first_name=form.cleaned_data.get('first_name')
            surname=form.cleaned_data.get('last_name')
            password1=form.cleaned_data.get('password1')
            password=make_password(password= password1,              
                  salt=None,
                  hasher='default')
            try:
                email=form.cleaned_data.get('email')
                user=User.objects.get(email=email)
                messages.add_message(request, messages.WARNING, 'User with that email already exists')
                return HttpResponseRedirect('.')
            except User.DoesNotExist:
                user=User.objects.create(email=email,is_active=True,is_applicant=True,first_name=first_name, username=email,last_name=surname,
                    password=password)
                # current_site = get_current_site(request)
                # email_subject = 'Account Creation'
                # message = render_to_string('account/verify.html', {
                #     'user': user,                 
				# 	'domain': current_site.domain,
                #     'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                #     'token': account_activation_token.make_token(user),
                # })
                # to_email = form.cleaned_data.get('email')
                # from django.core.mail import send_mail
                # email = send_mail(email_subject, message,[settings.EMAIL_HOST_USER],[to_email], fail_silently=False)
                # messages.add_message(request, messages.SUCCESS, 'You have successfully registered an account with M.O.E recruitment portal. In order to login kindly confirm your account via a link shared through the email provided in the form')
                messages.add_message(request, messages.SUCCESS, 'You have successfully registered an account with M.O.E recruitment portal. Login to continue with application')
                return HttpResponseRedirect('/accounts/login/')

            
    else:
        form = RegisterForm()
    context_dict={'form':form
                  }
    return render(request,'account/signup.html',context_dict)

class AccountEmailActivateView(FormMixin, View):
	success_url = '/users/login/'
	form_class = ReactivateEmailForm
	key = None
	def get(self, request, key=None, *args, **kwargs):
		self.key = key
		if key is not None:

			qs = EmailActivation.objects.filter(key__iexact=key)
			confirm_qs = qs.confirmable()
			if confirm_qs.count() == 1:
				obj = confirm_qs.first()
				obj.activate()
				messages.success(request, "Your email has been confirmed . Please Login")
				return redirect('accounts:login')
			else:
				activated_qs = qs.filter(activated=True)
				if activated_qs.exists():
					reset_link = reverse('password_reset')
					msg = """Your Email has already been confirmed
								Do you need to click <a href="{link}"> reset your password</a>?
							""".format(link=reset_link)
					messages.success(request, mark_safe(msg))

					return redirect('accounts:login')

		context = {
			'form': self.get_form(), 'key':key
		}
		return render(request, 'registration/activate-error.html',context)

	def post(self, request, *args, **kwargs):
		form = self.get_form()
		if form.is_valid():
			return self.form_valid(form)
		else:
			return self.form_invalid(form)

	def form_valid(self, form):

		msg = """Activation link send, kindly check your email"""
		request = self.request
		messages.success(request, msg)
		email = form.cleaned_data.get("email")
		obj = EmailActivation.objects.email_exists(email).first()
		user = obj.user
		new_activation = EmailActivation.objects.create(user=user, email=email)
		new_activation.send_activation()
		return super(AccountEmailActivateView, self).form_valid(form)

	def form_invalid(self, form):
		
		context = {
			'form': form,'key':self.key
		}
		return render(self.request, 'registration/activate-error.html',context)
	


class LoginView(NextUrlMixin,SuccessMessageMixin,requestFormAttachMixin,FormView):
	form_class = LoginForm
	template_name = 'account/login.html'
	success_url = '/accounts/check/'
	default_next ='/accounts/check/'
	success_message = "You have successfully logged to M.O.E Recruitment  Portal"

	

	def form_valid(self, form):
	
		next_path = self.get_next_url()
		return redirect(next_path)

class RegisterView(SuccessMessageMixin,CreateView):
	form_class = RegisterForm
	template_name = 'account/signup.html'
	success_url = '/users/login/'
	success_message = "You have successfully Registered on M.O.E Recruitment Portal. Kindly check your email for email confirmation"
