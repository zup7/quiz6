from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
	ROLE_USER = 'user'
	ROLE_SELLER = 'seller'
	ROLE_ADMIN = 'admin'

	ROLE_CHOICES = (
		(ROLE_USER, 'User'),
		(ROLE_SELLER, 'Seller'),
		(ROLE_ADMIN, 'Admin'),
	)

	email = models.EmailField(unique=True)
	phone_number = models.CharField(max_length=20, blank=True)
	location = models.CharField(max_length=255, blank=True)
	gender = models.CharField(max_length=20, blank=True)
	role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=ROLE_USER)
	merchant_id = models.CharField(max_length=64, blank=True)

	USERNAME_FIELD = 'email'
	REQUIRED_FIELDS = ['username']

	def __str__(self):
		return self.email
