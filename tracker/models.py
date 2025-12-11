from django.db import models


# Create your models here.
class JobApplications(models.Model):
    company = models.CharField(max_length=255)
    role_title = models.CharField(max_length=255)
    date_applied = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default="Applied")

    def __str__(self):
        return f"{self.company} - {self.role_title}"
