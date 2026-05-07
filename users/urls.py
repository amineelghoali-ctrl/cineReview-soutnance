from django.urls import path
from . import views

urlpatterns = [
  path('profil/', views.profil, name='profil'),
  path('inscription/', views.inscription, name='inscription'),
  path('profil/', views.profil, name='profil'),]