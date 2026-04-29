"""
URL configuration for the complaints app.
"""
from django.urls import path
from . import views

urlpatterns = [
    # Home and Info
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    
    # Complaint Management
    path('create/', views.create_complaint, name='create_complaint'),
    path('complaints/<int:complaint_id>/generate/', views.generate_complaint, name='generate_complaint'),
    path('complaints/<int:complaint_id>/view/', views.view_complaint, name='view_complaint'),
    path('complaints/<int:complaint_id>/submit/', views.submit_complaint, name='submit_complaint'),
    
    # File Downloads
    path('complaints/<int:complaint_id>/download/txt/', views.download_complaint, {'file_format': 'txt'}, name='download_txt'),
    path('complaints/<int:complaint_id>/download/pdf/', views.download_complaint, {'file_format': 'pdf'}, name='download_pdf'),
    
    # AJAX
    path('api/department-suggestion/', views.get_department_suggestion, name='get_department_suggestion'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
]
