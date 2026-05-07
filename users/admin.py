from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur

@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
   
    fieldsets = UserAdmin.fieldsets + (
        ('Informations Supplémentaires', {
            'fields': ('bio', 'photo_profil', 'date_naissance', 'est_critique_expert')
        }),
        ('Préférences & Activité', {
            'fields': ('favoris', 'historique', 'preferences_genres')
        }),
    )

    
   
    filter_horizontal = ('favoris', 'historique', 'preferences_genres')