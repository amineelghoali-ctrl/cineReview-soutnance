from django.contrib.auth.models import AbstractUser
from django.db import models
from catalog.models import Contenu, Genre 

class Utilisateur(AbstractUser):
    bio = models.TextField(max_length=500, blank=True)
    photo_profil = models.ImageField(upload_to='profils/', blank=True, null=True)
    date_naissance = models.DateField(null=True, blank=True)
    est_critique_expert = models.BooleanField(default=False)
    
    
    favoris = models.ManyToManyField(Contenu, related_name='favoris_utilisateurs', blank=True)
    historique = models.ManyToManyField(Contenu, related_name='historique_utilisateurs', blank=True)
    
    
    preferences_genres = models.ManyToManyField(Genre, related_name='preferes_par', blank=True)

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "utilisateur"
        verbose_name_plural = "utilisateurs"