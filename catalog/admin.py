from django.contrib import admin
from .models import Genre, Contenu

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('nom',)

@admin.register(Contenu)
class ContenuAdmin(admin.ModelAdmin):
    # On affiche 'display_note' qui va appeler la logique du modèle
    list_display = ('titre', 'realisateur', 'type', 'date_sortie', 'display_note')
    
    search_fields = ('titre', 'realisateur')
    
    list_filter = ('type', 'date_sortie', 'genres')
    
    list_editable = ('date_sortie',)

    def display_note(self, obj):
        """Fait le pont avec la méthode du modèle Contenu"""
        return obj.display_moyenne_etoiles()
    
    # Définit le nom de la colonne dans l'interface admin
    display_note.short_description = 'Note Moyenne'