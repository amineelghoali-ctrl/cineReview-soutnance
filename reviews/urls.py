from django.urls import path
from . import views

urlpatterns = [
    
    path('like/<int:review_id>/', views.liker_review, name='liker_review'),
]