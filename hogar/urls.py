from django.urls import path
from . import views

urlpatterns = [
   
    path('', views.gestion_inventario, name='gestion_inventario'),
    
  
    path('inicializar/', views.inicializar_tintes, name='inicializar_tintes'),
]
