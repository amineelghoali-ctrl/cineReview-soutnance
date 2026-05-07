from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateur

# Formulaire d'inscription lié au modèle personnalisé
class InscriptionForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Utilisateur
        fields = UserCreationForm.Meta.fields + ('email',)

def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('liste_films')
    else:
        form = InscriptionForm()
    return render(request, 'registration/inscription.html', {'form': form})

@login_required
def profil(request):
    return render(request, 'users/profil.html', {
        'utilisateur': request.user,
        'favoris': request.user.favoris.all(),
        'preferences': request.user.preferences_genres.all()
    })