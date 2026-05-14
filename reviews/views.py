from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Review

@login_required
def liker_review(request, review_id):
    
    review = get_object_or_404(Review, id=review_id)
    
    
    
    if review.likes.filter(id=request.user.id).exists():
        review.likes.remove(request.user)
    else:
        review.likes.add(request.user)
    
    
    
    previous_url = request.META.get('HTTP_REFERER', 'liste_films')
    
    return redirect(previous_url)