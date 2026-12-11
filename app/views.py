from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import CategoriaForm, TarefaForm
from .models import Categoria, Tarefa


def inicio(request):
    contexto = {
        'total': Tarefa.objects.count(),
        'pendentes': Tarefa.objects.filter(status='pendente').count(),
        'andamento': Tarefa.objects.filter(status='andamento').count(),
        'concluidas': Tarefa.objects.filter(status='concluida').count(),
        'proximas': Tarefa.objects.filter(data_entrega__gte=timezone.localdate()).order_by('data_entrega')[:5],
    }
    return render(request, 'app/inicio.html', contexto)


def lista_tarefas(request):
    tarefas = Tarefa.objects.select_related('categoria').all().order_by('-criada_em')
    busca = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')
    categoria_id = request.GET.get('categoria', '')
    if busca:
        tarefas = tarefas.filter(Q(titulo__icontains=busca) | Q(descricao__icontains=busca))
    if status:
        tarefas = tarefas.filter(status=status)
    if categoria_id:
        tarefas = tarefas.filter(categoria_id=categoria_id)
    return render(request, 'app/lista.html', {
    'tarefas': tarefas,
    'categorias': Categoria.objects.all(),
    'busca': busca,
    'status_selecionado': status,
    'categoria_selecionada': categoria_id,
    })


def detalhe_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa.objects.select_related('categoria'), pk=pk)
    return render(request, 'app/detalhe.html', {'tarefa': tarefa})


def criar_tarefa(request):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            tarefa = form.save()
            messages.success(request, 'Tarefa cadastrada com sucesso.')
            return redirect('detalhe_tarefa', pk=tarefa.pk)
    else:
        form = TarefaForm()
    return render(request, 'app/formulario.html', {'form': form, 'titulo_pagina': 'Nova tarefa'})


def editar_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if tarefa.status == 'concluida':
        messages.error(request, 'Tarefas concluídas não podem ser editadas.')
        return redirect('detalhe_tarefa', pk=pk)
    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarefa atualizada com sucesso.')
            return redirect('detalhe_tarefa', pk=pk)
    else:
        form = TarefaForm(instance=tarefa)
    return render(request, 'app/formulario.html', {'form': form, 'titulo_pagina': 'Editar tarefa'})


def excluir_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == 'POST':
        tarefa.delete()
        messages.success(request, 'Tarefa excluída.')
        return redirect('lista_tarefas')
    return render(request, 'app/confirmar_exclusao.html', {'tarefa': tarefa})


def alterar_status(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == 'POST':
        novo_status = request.POST.get('status')
        status_validos = dict(Tarefa.STATUS_CHOICES)
        if novo_status not in status_validos:
            messages.error(request, 'Status inválido.')
        elif tarefa.status == 'concluida' and novo_status != 'concluida':
            messages.error(request, 'Uma tarefa concluída não pode ser reaberta.')
        else:
            tarefa.status = novo_status
            tarefa.save()
            messages.success(request, 'Status atualizado.')
    return redirect('detalhe_tarefa', pk=pk)


def lista_categorias(request):
    return render(request, 'app/categorias.html', {'categorias': Categoria.objects.all()})


def criar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria cadastrada.')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'app/formulario.html', {'form': form, 'titulo_pagina': 'Nova categoria'})

def excluir_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)

    if request.method == 'POST':
        if Tarefa.objects.filter(categoria=categoria).exists():
            messages.error(
                request,
                'Não é possível excluir esta categoria porque existem tarefas vinculadas a ela.'
            )
        else:
            categoria.delete()
            messages.success(request, 'Categoria excluída com sucesso.')

    return redirect('lista_categorias')
