from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Avg, Count
from .models import Contenu, Genre 
from .forms import ContenuForm
from reviews.models import Review 
from reviews.forms import ReviewForm

def liste_contenus(request):
    """Vue principale avec tri par note et suggestions personnalisées."""
    contenus = Contenu.objects.all().annotate(
        moyenne=Avg('reviews__note')
    ).order_by('-moyenne', '-date_ajout')

    suggestions = None
    if request.user.is_authenticated:
        user_favoris_ids = request.user.favoris.values_list('id', flat=True)
        user_genre_ids = Genre.objects.filter(contenus__id__in=user_favoris_ids).values_list('id', flat=True)
        
        if user_genre_ids:
            suggestions = Contenu.objects.filter(genres__id__in=user_genre_ids)\
                .exclude(id__in=user_favoris_ids)\
                .distinct().order_by('?')[:3]

    return render(request, 'catalog/liste.html', {
        'contenus': contenus,
        'suggestions': suggestions
    })

def detail_film(request, film_id):
    """Vue détails avec recommandations de films similaires et tri des critiques."""
    film = get_object_or_404(Contenu, id=film_id)
    reviews = film.reviews.annotate(nb_likes=Count('likes')).order_by('-nb_likes', '-date')
    recommandations = Contenu.objects.filter(genres__in=film.genres.all()).exclude(id=film.id).distinct()[:3]
    
    form = ReviewForm()
    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.utilisateur = request.user
            review.contenu = film
            review.save()
            return redirect('detail_film', film_id=film.id)
    
    return render(request, 'catalog/detail.html', {
        'film': film, 
        'reviews': reviews, 
        'form': form,
        'recommandations': recommandations
    })

@login_required
def profil(request):
    mes_favoris = request.user.favoris.all()
    mes_critiques = Review.objects.filter(utilisateur=request.user).order_by('-date')
    return render(request, 'users/profil.html', {'favoris': mes_favoris, 'critiques': mes_critiques})

@login_required
def ajouter_favori(request, contenu_id):
    film = get_object_or_404(Contenu, id=contenu_id)
    if film in request.user.favoris.all():
        request.user.favoris.remove(film)
    else:
        request.user.favoris.add(film)
    return redirect(request.META.get('HTTP_REFERER', 'liste_films'))

@user_passes_test(lambda u: u.is_staff)
def ajouter_film(request):
    if request.method == 'POST':
        form = ContenuForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_films')
    else:
        form = ContenuForm()
    return render(request, 'catalog/ajouter_film.html', {'form': form})

# --- NOUVELLE VUE : MODIFIER UN FILM ---
@user_passes_test(lambda u: u.is_staff)
def modifier_film(request, film_id):
    film = get_object_or_404(Contenu, id=film_id)
    if request.method == 'POST':
        form = ContenuForm(request.POST, request.FILES, instance=film)
        if form.is_valid():
            form.save()
            return redirect('detail_film', film_id=film.id)
    else:
        form = ContenuForm(instance=film)
    return render(request, 'catalog/modifier_film.html', {'form': form, 'film': film})






@user_passes_test(lambda u: u.is_staff)
def supprimer_film(request, film_id):
    film = get_object_or_404(Contenu, id=film_id)
    if request.method == 'POST':
        film.delete()
        return redirect('liste_films')
    # Si on arrive en GET, on peut afficher une page de confirmation (optionnel)
    return render(request, 'catalog/supprimer_confirm.html', {'film': film})