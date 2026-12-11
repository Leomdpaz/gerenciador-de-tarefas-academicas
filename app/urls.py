from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('app/', views.lista_tarefas, name='lista_tarefas'),
    path('app/nova/', views.criar_tarefa, name='criar_tarefa'),
    path('app/<int:pk>/', views.detalhe_tarefa, name='detalhe_tarefa'),
    path('app/<int:pk>/editar/', views.editar_tarefa, name='editar_tarefa'),
    path('app/<int:pk>/excluir/', views.excluir_tarefa, name='excluir_tarefa'),
    path('app/<int:pk>/status/', views.alterar_status, name='alterar_status'),
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/nova/', views.criar_categoria, name='criar_categoria'),
    path('categorias/<int:pk>/excluir/',views.excluir_categoria,name='excluir_categoria'),
]
