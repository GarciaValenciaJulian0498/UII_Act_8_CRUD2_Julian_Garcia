from django.urls import path
from . import views

urlpatterns=[
    path('', views.index, name='index'),
    path('<int:id>', views.ver_idiomas, name='ver_idiomas'),
    path('agregar/', views.agregar_idioma, name='agregar_idioma'),
    path('editar/<int:id>/', views.editar_idioma, name='editar_idioma'),
    path('borrar/<int:id>/', views.borrar_idioma, name='borrar_idioma')
]