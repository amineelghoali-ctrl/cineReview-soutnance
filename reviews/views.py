from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Review

@login_required
def liker_review(request, review_id):
    # On récupère la critique ou on renvoie une erreur 404
    review = get_object_or_404(Review, id=review_id)
    
    # Logique de "Toggle" (bascule) :
    # Si l'utilisateur a déjà liké, on retire le like. Sinon, on l'ajoute.
    if review.likes.filter(id=request.user.id).exists():
        review.likes.remove(request.user)
    else:
        review.likes.add(request.user)
    
    # SECURITÉ : On récupère l'URL de provenance (HTTP_REFERER)
    # Si elle est vide (cas rare), on redirige vers l'accueil pour éviter une erreur.
    previous_url = request.META.get('HTTP_REFERER', 'liste_films')
    
    return redirect(previous_url)