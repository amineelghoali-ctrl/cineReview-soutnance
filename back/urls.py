from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # On inclut les URLs des différentes applications
    path('', include('catalog.urls')),
    path('users/', include('users.urls')),
    path('reviews/', include('reviews.urls')), # <--- Méthode plus propre pour les likes
    
    # Authentification (Login / Logout)
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]