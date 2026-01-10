from django.contrib import admin
from .models import About, SocialLink, Project, ContactMessage

admin.site.register(About)
admin.site.register(SocialLink)
admin.site.register(Project)
admin.site.register(ContactMessage)