from django.db import models
from django.contrib.auth.models import AbstractUser
from core.models import Timestampmodels
# Create your models here.
class User(AbstractUser,Timestampmodels):
    pass

