from django.db import models
from django.db import models
from src.validators import validate_file_extension
import uuid

# Create your models here.

from django.contrib.auth.models import ( AbstractBaseUser, BaseUserManager,
PermissionsMixin )
from django.contrib.auth.models import Group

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
    objects = CustomUserManager()