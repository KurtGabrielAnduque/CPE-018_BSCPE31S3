# playground/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.say_hello, name='say_hello'),
    
    # Add this path for your new API
    path('api/process_frame/', views.process_frame, name='process_frame'),
    path('about/', views.about_us, name='about'),
    path('detection/', views.detection_page, name='detection'),
]