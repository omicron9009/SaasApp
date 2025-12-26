from django.db import models

# Create your models here.

class PageVisit(models.Model):
    # db  - table 
    # id - primary - auto filed 
    path = models.TextField(blank=True , null=True)
    timstamp = models.DateTimeField(auto_now_add=True)
    