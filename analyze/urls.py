# urls.py
from django.urls import path
from .views import analyze_pdf, home_view

urlpatterns = [
    path('pdf-risk-analysis/', analyze_pdf, name='analyze_pdf'),
    path('', home_view, name='api_home'),
]
