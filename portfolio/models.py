# portfolio/models.py
from django.db import models

class About(models.Model):
    full_name = models.CharField(max_length=100)
    bio = models.TextField()
    skills = models.TextField()

    def __str__(self):
        return self.full_name


class SocialLink(models.Model):
    PLATFORM_CHOICES = (
        ("telegram", "Telegram"),
        ("github", "GitHub"),
        ("instagram", "Instagram"),
    )

    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    url = models.URLField()

    def __str__(self):
        return self.platform


class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    github_url = models.URLField()
    live_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.email
