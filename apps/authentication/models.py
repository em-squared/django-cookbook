# https://docs.djangoproject.com/en/6.1/topics/auth/customizing/#substituting-a-custom-user-model

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    pass