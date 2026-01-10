# portfolio/api_views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import About, SocialLink, Project, ContactMessage
import json

def api_about(request):
    """API uchun about ma'lumotlari"""
    about = About.objects.first()
    if about:
        data = {
            'full_name': about.full_name,
            'bio': about.bio,
            'skills': about.skills.split(',')
        }
    else:
        data = {}
    return JsonResponse(data)

def api_projects(request):
    """API uchun loyihalar ro'yxati"""
    projects = Project.objects.all()
    data = [
        {
            'id': project.id,
            'title': project.title,
            'description': project.description,
            'github_url': project.github_url,
            'live_url': project.live_url
        }
        for project in projects
    ]
    return JsonResponse({'projects': data})

@csrf_exempt
def api_contact(request):
    """API orqali kontakt formasi"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            ContactMessage.objects.create(
                name=data.get('name'),
                email=data.get('email'),
                message=data.get('message')
            )
            return JsonResponse({'status': 'success'})
        except:
            return JsonResponse({'status': 'error'}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)