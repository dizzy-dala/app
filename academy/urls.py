from django.urls import path
from academy import views

urlpatterns = [
    path('', views.home, name='home'),
]