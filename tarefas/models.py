from django.db import models
from django.utils import timezone

class Categoria(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    descricao = models.CharField(max_length=180, blank=True)

    class Meta:
        ordering = ['nome']
        verbose_name = 'categoria'
        verbose_name_plural = 'categorias'

    def __str__(self):
        return self.nome


class Tarefa(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('andamento', 'Em andamento'),
        ('concluida', 'Concluída'),
    ]
    PRIORIDADE_CHOICES = [
        ('baixa', 'Baixa'),
        ('media', 'Média'),
        ('alta', 'Alta'),
    ]
    titulo = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    data_entrega = models.DateField()
    prioridade = models.CharField(max_length=10, choices=PRIORIDADE_CHOICES, default='media')
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='pendente')
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='tarefas')
    criada_em = models.DateTimeField(auto_now_add=True)
    concluida_em = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['data_entrega', '-criada_em']
        verbose_name = 'tarefa'
        verbose_name_plural = 'tarefas'

    def __str__(self):
        return self.titulo

    def save(self, *args, **kwargs):
        if self.status == 'concluida' and self.concluida_em is None:
            self.concluida_em = timezone.now()
        elif self.status != 'concluida':
            self.concluida_em = None
        super().save(*args, **kwargs)
