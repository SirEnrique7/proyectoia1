from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('animales/', views.AnimalListView.as_view(), name='animal_list'),
    path('animales/<str:species>/', views.AnimalListView.as_view(), name='animal_list_species'),
    path('animal/<int:pk>/', views.AnimalDetailView.as_view(), name='animal_detail'),
    path('animal/nuevo/', views.AnimalCreateView.as_view(), name='animal_create'),
    path('animal/<int:pk>/editar/', views.AnimalUpdateView.as_view(), name='animal_update'),
    path('animal/<int:pk>/eliminar/', views.AnimalDeleteView.as_view(), name='animal_delete'),
    path('register/', views.register, name='register'),
    path('accounts/profile/', views.profile, name='profile'),
    path('mis-publicaciones/', views.my_posts, name='my_posts'),
]
