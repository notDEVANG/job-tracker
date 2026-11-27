from django.db import models

# Create your models here.
class Job(models.Model):

    STATUS_CHOICES = [
        ('APPLIED', 'Applied'),
        ('INTERVIEWED', 'Interview'),
        ('REJECTED', 'Rejected'),
        ('OFFER', 'Offer'),
    ]

    title = models.CharField(max_length=100)

    company = models.CharField(max_length=100)

    status = models.CharField(
        max_length = 20,
        choices = STATUS_CHOICES,
        default = 'APPLIED'
    )

    applied_date = models.DateField(
        null = True,
        blank = True
    )

    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"{self.title} at {self.company}"