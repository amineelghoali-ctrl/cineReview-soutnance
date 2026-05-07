from django.urls import path
from . import views

urlpatterns = [
    # Cette ligne lie l'URL au bouton du pouce bleu
    path('like/<int:review_id>/', views.liker_review, name='liker_review'),
]