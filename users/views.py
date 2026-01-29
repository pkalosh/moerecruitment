from django.shortcuts import render, redirect
from django.contrib import messages
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.utils.safestring import mark_safe
from django.contrib.auth import authenticate, login
from django.views.generic import FormView, CreateView, View
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth import logout
from .forms import LoginForm, RegisterForm, ReactivateEmailForm
from .models import User, EmailActivation
from src.mixins import NextUrlMixin, RequestFormAttachMixin
from .signals import user_logged_in


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        email = form.cleaned_data['email']
        first_name = form.cleaned_data['first_name']
        last_name = form.cleaned_data['last_name']
        password = form.cleaned_data['password1']

        if User.objects.filter(email=email).exists():
            messages.warning(request, "User with that email already exists")
            return HttpResponseRedirect('.')

        user = User.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            is_applicant=True,
            is_active=True
        )

        messages.success(
            request,
            "You have successfully registered. Login to continue with your application."
        )
        return redirect('accounts:login')

    return render(request, 'account/signup.html', {'form': form})


class AccountEmailActivateView(FormView):
    form_class = ReactivateEmailForm
    template_name = 'registration/activate-error.html'
    success_url = '/users/login/'
    key = None

    def get(self, request, key=None, *args, **kwargs):
        self.key = key
        if key:
            qs = EmailActivation.objects.filter(key__iexact=key)
            confirm_qs = qs.confirmable()
            if confirm_qs.count() == 1:
                obj = confirm_qs.first()
                obj.activate()
                messages.success(request, "Your email has been confirmed. Please Login")
                return redirect('accounts:login')
            elif qs.filter(activated=True).exists():
                reset_link = reverse('password_reset')
                msg = mark_safe(
                    f"Your Email has already been confirmed. Do you need to "
                    f"<a href='{reset_link}'>reset your password</a>?"
                )
                messages.success(request, msg)
                return redirect('accounts:login')

        return super().get(request, *args, **kwargs)


    def form_valid(self, form):
        email = form.cleaned_data['email']
        obj = EmailActivation.objects.email_exists(email).first()
        if obj:
            new_activation = EmailActivation.objects.create(user=obj.user, email=email)
            new_activation.send_activation()
            messages.success(self.request, "Activation link sent. Kindly check your email.")
        return super().form_valid(form)


class LoginView(NextUrlMixin, SuccessMessageMixin, RequestFormAttachMixin, FormView):
    form_class = LoginForm
    template_name = 'account/login.html'
    success_url = '/accounts/check/'
    default_next = '/accounts/check/'
    success_message = "You have successfully logged into M.O.E Recruitment Portal"

    def form_valid(self, form):
        # `form.user` is set in the form's `clean` method
        login(self.request, form.user)
        user_logged_in.send(sender=form.user.__class__, instance=form.user, request=self.request)
        return redirect(self.get_next_url())


class RegisterView(SuccessMessageMixin, CreateView):
    form_class = RegisterForm
    template_name = 'account/signup.html'
    success_url = '/users/login/'
    success_message = (
        "You have successfully registered on M.O.E Recruitment Portal. "
        "Kindly check your email for confirmation."
    )


from django.contrib.auth.mixins import LoginRequiredMixin
class CustomLogoutView(LoginRequiredMixin, View):
    def post(self, request):
        logout(request)
        return redirect('accounts:login')