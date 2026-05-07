from django.db import models
from django.db.models import Avg
from django.utils.safestring import mark_safe

class Genre(models.Model):
    nom = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nom

class Contenu(models.Model):
    titre = models.CharField(max_length=200)
    realisateur = models.CharField(max_length=100)
    synopsis = models.TextField(blank=True, null=True)
    date_sortie = models.DateField(null=True, blank=True)
    duree = models.PositiveIntegerField(help_text="Durée en minutes", null=True)
    pays = models.CharField(max_length=100, blank=True)
    
    TYPE_CHOICES = [('FILM', 'Film'), ('SERIE', 'Série')]
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='FILM')
    genres = models.ManyToManyField(Genre, related_name='contenus', blank=True)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    date_ajout = models.DateTimeField(auto_now_add=True)

    # --- MÉTHODE SIMPLIFIÉE ET ROBUSTE ---
    def total_likes(self):
        """
        Compte le nombre total de favoris pour ce film.
        Utilise 'utilisateurs_favoris' qui doit être le related_name 
        défini dans ton modèle Utilisateur.
        """
        if hasattr(self, 'utilisateurs_favoris'):
            return self.utilisateurs_favoris.count()
        return 0

    def get_note_moyenne(self):
        stats = self.reviews.aggregate(moyenne=Avg('note'))
        return round(stats['moyenne'], 1) if stats['moyenne'] is not None else None

    def display_moyenne_etoiles(self):
        moyenne = self.get_note_moyenne()
        if moyenne:
            stars = '★' * int(moyenne)
            empty_stars = '☆' * (5 - int(moyenne))
            return mark_safe(f'<span style="color: #ffc107;">{stars}{empty_stars} ({moyenne}/5)</span>')
        return "Pas encore de note"
    
    display_moyenne_etoiles.short_description = 'Note Moyenne'

    def __str__(self):
        return f"{self.titre} ({self.type})"

    class Meta:
        verbose_name = "Contenu"
        verbose_name_plural = "Contenus"