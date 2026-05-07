from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['note', 'commentaire', 'statut']
        widgets = {
            # On définit explicitement les choix ici pour le menu déroulant
            'note': forms.Select(
                choices=[(i, str(i)) for i in range(1, 6)], 
                attrs={'class': 'form-select'}
            ),
            'statut': forms.Select(attrs={'class': 'form-select'}),
            'commentaire': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 3, 
                'placeholder': 'Votre avis...'
            }),
        }