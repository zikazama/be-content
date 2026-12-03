from django.urls import path
from .views import health, landing_content

urlpatterns = [
    path('health/', health, name='content-health'),
    path('home/', landing_content, name='landing-content'),
]
