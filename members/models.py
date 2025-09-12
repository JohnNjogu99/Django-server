from django.db import models

class Member(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    phone = models.IntegerField(null=True, blank=True)
    joined_date = models.DateField(default=None, null=True, blank=True)
