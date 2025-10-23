from django.urls import path
from . import views

app_name = 'app_reservaciones'

urlpatterns = [
    path('', views.listar_clientes, name='listar_clientes'),
    path('clientes/<int:artista_id>/', views.detalle_clientes, name='detalle_clientes'),
    path('crear/', views.crear_clientes, name='crear_clientes'),
    path('editar/<int:clientes_id>/', views.editar_clientes, name='editar_clientes'),
    path('borrar/<int:artista_id>/', views.borrar_clientes, name='borrar_clientes'),

]