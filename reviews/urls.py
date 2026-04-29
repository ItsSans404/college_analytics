from django.urls import path
from . import views

urlpatterns = [
    path('reviews/', views.api_reviews, name='api_reviews'),
    path('analytics/', views.api_analytics, name='api_analytics'),
    path('firm/', views.api_firm_info, name='api_firm_info'),
]
