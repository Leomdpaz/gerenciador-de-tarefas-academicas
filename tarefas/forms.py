from django import forms
from django.utils import timezone
from .models import Categoria, Tarefa

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'descricao']
        widgets = {'descricao': forms.TextInput(attrs={'placeholder': 'Descrição (opcional)'})}

class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = ['titulo', 'descricao', 'data_entrega', 'prioridade', 'status', 'categoria']
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
            'data_entrega': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo'].strip()
        if len(titulo) < 5:
            raise forms.ValidationError('O título precisa ter pelo menos 5 caracteres.')
        return titulo

    def clean_data_entrega(self):
        data = self.cleaned_data['data_entrega']
        if data < timezone.localdate():
            raise forms.ValidationError('A data de entrega não pode estar no passado.')
        return data
