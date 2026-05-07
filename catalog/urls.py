from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_contenus, name='liste_films'),
    path('film/<int:film_id>/', views.detail_film, name='detail_film'),
    
    # Gestion du catalogue (Staff uniquement)
    path('ajouter-film/', views.ajouter_film, name='ajouter_film'),
    path('modifier-film/<int:film_id>/', views.modifier_film, name='modifier_film'), # <--- Ligne ajoutée
    
    # Interactions utilisateur
    path('favori/<int:contenu_id>/', views.ajouter_favori, name='ajouter_favori'),
    path('profil/', views.profil, name='profil'),
    path('supprimer-film/<int:film_id>/', views.supprimer_film, name='supprimer_film'),
]