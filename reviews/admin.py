from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    # Correction des noms de champs pour correspondre à ton models.py
    # Note : 'statut' existe bien dans ton modèle, mais vérifie l'orthographe exacte
    list_display = ('utilisateur', 'contenu', 'note', 'date', 'statut')
    
    # On retire 'display_stars' de list_display s'il cause une erreur, 
    # ou on l'utilise correctement s'il est défini dans le modèle.
    
    list_filter = ('note', 'statut', 'date')
    search_fields = ('commentaire', 'utilisateur__username', 'contenu__titre')
    
    # Si tu veux voir l'aperçu des étoiles dans l'admin, utilise cette méthode :
    readonly_fields = ('display_stars_admin',)

    def display_stars_admin(self, obj):
        return obj.display_stars()
    
    display_stars_admin.short_description = "Aperçu des étoiles"