from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


STATUS_CHOICES = [
    ('new', 'New'),
    ('reviewed', 'Reviewed'),
    ('interview', 'Interview'),
    ('offer', 'Offer'),
    ('rejected', 'Rejected'),
]

class Job(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True , default="default-slug")
    description = models.TextField(default="No description")
    location = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return self.title

class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    cover_letter = models.TextField(blank=True)
    resume = models.FileField(upload_to='resumes/')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    applied_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.name} - {self.job.title}"
