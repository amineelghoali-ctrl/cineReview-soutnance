from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    
    path('', include('catalog.urls')),
    path('users/', include('users.urls')),
    path('reviews/', include('reviews.urls')), # <--- Méthode plus propre pour les likes
    
    
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]