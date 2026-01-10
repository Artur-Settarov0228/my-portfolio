from django.shortcuts import render
from django.db import models

from .models import About, SocialLink, Project, ContactMessage
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

# portfolio/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import About, SocialLink, Project, ContactMessage

def home_view(request):
    """Asosiy sahifa"""
    about = About.objects.first()
    social_links = SocialLink.objects.all()
    projects = Project.objects.all().order_by('-id')[:3]  # Oxirgi 3ta loyiha
    
    context = {
        'about': about,
        'social_links': social_links,
        'projects': projects,
    }
    return render(request, 'portfolio/home.html', context)


def about_view(request):
    """About sahifasi"""
    about = About.objects.first()
    social_links = SocialLink.objects.all()
    
    context = {
        'about': about,
        'social_links': social_links,
    }
    return render(request, 'portfolio/about.html', context)


def projects_view(request):
    """Barcha loyihalar sahifasi"""
    projects_list = Project.objects.all().order_by('-id')
    
    # Pagination - har sahifada 6 ta loyiha
    paginator = Paginator(projects_list, 6)
    page_number = request.GET.get('page')
    projects = paginator.get_page(page_number)
    
    context = {
        'projects': projects,
    }
    return render(request, 'portfolio/projects.html', context)


def project_detail_view(request, project_id):
    """Loyiha haqida batafsil sahifa"""
    project = get_object_or_404(Project, id=project_id)
    
    context = {
        'project': project,
    }
    return render(request, 'portfolio/project_detail.html', context)


def contact_view(request):
    """Aloqa sahifasi"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        
        # Ma'lumotlarni tekshirish
        if not name or not email or not message:
            messages.error(request, "Iltimos, barcha maydonlarni to'ldiring!")
            return redirect('contact')
        
        # ContactMessage yaratish
        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )
        
        # Email yuborish (agar EMAIL settings sozlangan bo'lsa)
        try:
            if hasattr(settings, 'EMAIL_HOST_USER'):
                send_mail(
                    subject=f"Yangi xabar: {name}",
                    message=f"Ism: {name}\nEmail: {email}\nXabar: {message}",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[settings.EMAIL_HOST_USER],
                    fail_silently=True,
                )
        except:
            pass
        
        messages.success(request, "Xabaringiz muvaffaqiyatli yuborildi!")
        return redirect('contact')
    
    return render(request, 'portfolio/contact.html')


def skills_view(request):
    """Ko'nikmalar sahifasi"""
    about = About.objects.first()
    if about:
        skills = about.skills.split(',')
    else:
        skills = []
    
    context = {
        'skills': skills,
        'about': about,
    }
    return render(request, 'portfolio/skills.html', context)


def search_view(request):
    """Qidiruv sahifasi"""
    query = request.GET.get('q', '')
    results = []
    
    if query:
        # Loyihalar orasida qidirish
        results = Project.objects.filter(
            models.Q(title__icontains=query) | 
            models.Q(description__icontains=query)
        )
    
    context = {
        'query': query,
        'results': results,
        'results_count': len(results)
    }
    return render(request, 'portfolio/search.html', context)