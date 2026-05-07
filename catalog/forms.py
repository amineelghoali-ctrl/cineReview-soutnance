from django import forms
from .models import Contenu

class ContenuForm(forms.ModelForm):
    class Meta:
        model = Contenu
        fields = ['titre', 'realisateur', 'synopsis', 'date_sortie', 'duree', 'pays', 'type', 'genres', 'image_url']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control bg-dark text-white border-secondary'}),
            'realisateur': forms.TextInput(attrs={'class': 'form-control bg-dark text-white border-secondary'}),
            'synopsis': forms.Textarea(attrs={'class': 'form-control bg-dark text-white border-secondary', 'rows': 3}),
            'date_sortie': forms.DateInput(attrs={'class': 'form-control bg-dark text-white border-secondary', 'type': 'date'}),
            'duree': forms.NumberInput(attrs={'class': 'form-control bg-dark text-white border-secondary'}),
            'pays': forms.TextInput(attrs={'class': 'form-control bg-dark text-white border-secondary'}),
            'type': forms.Select(attrs={'class': 'form-select bg-dark text-white border-secondary'}),
            'genres': forms.SelectMultiple(attrs={'class': 'form-select bg-dark text-white border-secondary'}),
            'image_url': forms.URLInput(attrs={'class': 'form-control bg-dark text-white border-secondary', 'placeholder': 'Lien vers l\'affiche'}),
        }