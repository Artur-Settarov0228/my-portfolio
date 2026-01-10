# portfolio/urls.py
from django.urls import path
from . import views
from . import admin_views
from . import api_views

urlpatterns = [
    # Asosiy sahifalar
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('projects/', views.projects_view, name='projects'),
    path('projects/<int:project_id>/', views.project_detail_view, name='project_detail'),
    path('contact/', views.contact_view, name='contact'),
    path('skills/', views.skills_view, name='skills'),
    path('search/', views.search_view, name='search'),
    
    # Admin sahifalar
    path('admin/dashboard/', admin_views.dashboard_view, name='dashboard'),
    path('admin/messages/', admin_views.message_list_view, name='message_list'),
    path('admin/messages/<int:message_id>/', admin_views.message_detail_view, name='message_detail'),
    
    # API endpoints
    path('api/about/', api_views.api_about, name='api_about'),
    path('api/projects/', api_views.api_projects, name='api_projects'),
    path('api/contact/', api_views.api_contact, name='api_contact'),
]