from django.contrib import admin
from .models import Categoria, Tarefa

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'descricao')
    search_fields = ('nome',)

@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'status', 'prioridade', 'data_entrega')
    list_filter = ('status', 'prioridade', 'categoria')
    search_fields = ('titulo', 'descricao')
