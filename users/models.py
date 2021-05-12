<<<<<<< HEAD
from django.db import models
from django.db import models
from src.validators import validate_file_extension
import uuid

=======
from django.conf import settings
from django.db import models
from django.db.models import Q
from src.validators import validate_file_extension
import uuid
from django.core.validators import RegexValidator
from django.utils import timezone
from datetime import datetime, timedelta
from django.urls import reverse
from src.utils import  random_string_generator,unique_key_generator
DEFAUL_ACTIVATION_DAYS = getattr(settings, 'DEFAUL_ACTIVATION_DAYS', 7)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
# Create your models here.

from django.contrib.auth.models import ( AbstractBaseUser, BaseUserManager,
PermissionsMixin )
<<<<<<< HEAD
from django.contrib.auth.models import Group

=======
from django.db.models.signals import pre_save, post_save

from django.core.mail import send_mail
from django.template.loader import get_template
from .signals import user_logged_in
from src.validators import validate_image_extension

from django.contrib.auth.models import Group



>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
INDETIFICATION=[
    ('ID',"ID"),
    ('PASSPORT',"PASSPORT")]

class CustomUserManager(BaseUserManager):

    def create_user(self, email, phone_number=None, password=None):
        if not email:
            raise ValueError('Users must have an email address')
        
        user = self.model( 
            email=self.normalize_email(email),
            # profile_type=profile_type,
           
        )

        user.set_password(password)
        user.save(using=self._db)

        return user
    
    def create_superuser(self, email, password):
        user = self.create_user( email, self.model.SUPER_USER, password=password)
        user.is_superuser = True
        user.is_staff =True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    SUPER_USER = 1
    STAFF = 2

    USER_PROFILES = (
        (SUPER_USER, 'Super User'),
        (STAFF, 'Staff'),
        
    )
  
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=100, null=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100, null=True)
    last_name =  models.CharField(max_length=100, null=True)
    date_added=models.DateTimeField(auto_now_add=True)
    
    is_active = models.BooleanField(default=True)
    is_applicant = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_verifying_officer = models.BooleanField(default=False)
    is_screening_officer = models.BooleanField(default=False)
    is_shortlisting_officer = models.BooleanField(default=False)
    is_interviewer = models.BooleanField(default=False)
<<<<<<< HEAD
    objects = CustomUserManager()
=======
    objects = CustomUserManager()


class EmailActivationQuerySet(models.query.QuerySet):
    def confirmable(self):
        DEFAUL_ACTIVATION_DAYS
        now = timezone.now()
        start_range = now - timedelta(days=DEFAUL_ACTIVATION_DAYS)
        end_range = now
        return self.filter(
                activated= False,
                forced_expired= False
            ).filter(
                timestamp__gt = start_range,
                timestamp__lte = end_range
            )

class EmailActivationAdmin(models.Manager):
    def get_queryset(self):

        return EmailActivationQuerySet(self.model, using=self._db)

    def confirmable(self):

        return self.get_queryset().confirmable()

    def email_exists(self, email):
        return self.get_queryset().filter(
            Q(email=email) | 
            Q(user__email=email)).filter(activated=False)





class EmailActivation(models.Model):
    user    = models.ForeignKey(User, on_delete= models.CASCADE)
    email   =models.EmailField()
    key     = models.CharField(max_length=120, blank=True, null=True)
    activated = models.BooleanField(default=False)
    forced_expired = models.BooleanField(default=False)
    expires   = models.IntegerField(default=7) #7days
    timestamp = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)

    objects = EmailActivationAdmin()

    def __str__(self):
        return self.user.email

    def can_activate(self):
        qs = EmailActivation.objects.filter(pk=self.pk).confirmable()
        if qs.exists():
            return True
        return False

    def activate(self):
        if self.can_activate():
            user = self.user
            user.is_active = True
            user.save()
            self.activated = True
            self.save()
            return True
        return False

    def regenerate(self):
        self.key = None
        self.save()
        if self.key is not None:
            return True
        return False

    def send_activation(self):
        if not self.activated and not self.forced_expired:

            if self.key:
                base_url = getattr(settings, 'BASE_URL', 'http://127.0.0.1:8000')
                key_path = reverse("account:email-activate", kwargs={'key':self.key})
                path = "{base}{path}".format(base=base_url,path=key_path)
                print(path)
                context = {
                    'path': path,
                    'email':self.email
                }
                # key = random_string_generator(size=40)
                txt_ = get_template('registration/emails/verify.txt').render(context)
                html_ = get_template('registration/emails/verify.html').render(context)
                subject = 'Email Verification'
                from_email = settings.DEFAULT_FROM_EMAIL
                recipient_list = [self.email]

                sent_mail = send_mail(
                            subject,
                            txt_,
                            from_email,
                            recipient_list,
                            html_message=html_,
                            fail_silently = False
                        )
                return sent_mail
        return False

def pre_save_email_activation(sender, instance, *args, **kwargs):
    if not instance.activated and not instance.forced_expired:
        if not  instance.key:
            instance.key = unique_key_generator(instance)

pre_save.connect(pre_save_email_activation, sender=EmailActivation)

def post_save_user_create_receiver(sender, instance, created, *args, **kwargs):
    if created:

        obj = EmailActivation.objects.create(user=instance, email=instance.email)
        obj.send_activation()
post_save.connect(post_save_user_create_receiver, sender=User)
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
