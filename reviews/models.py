from django.db import models
from django.conf import settings
from catalog.models import Contenu 
from django.utils.safestring import mark_safe
from django.core.validators import MinValueValidator, MaxValueValidator

class Review(models.Model):
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    contenu = models.ForeignKey(Contenu, on_delete=models.CASCADE, related_name='reviews')
    note = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)], 
        default=1
    ) 
    commentaire = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(
        max_length=10, 
        choices=[('VU', 'Vu'), ('AVOIR', 'À voir')], 
        default='VU'
    )

    # Système de Likes
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='reviews_aimes', blank=True)

    def total_likes(self):
        return self.likes.count()

    def display_stars(self):
        stars = '★' * self.note
        empty_stars = '☆' * (5 - self.note)
        return mark_safe(f'<span style="color: #ffc107;">{stars}{empty_stars}</span>')

    def __str__(self):
        return f"{self.utilisateur} sur {self.contenu.titre} ({self.note}/5)"