from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from tarefas.models import Categoria, Tarefa

class Command(BaseCommand):
    help = 'Cria 3 categorias e 15 tarefas fictícias para demonstração.'

    def handle(self, *args, **options):
        dados_categorias = [
            ('Programação', 'Atividades de desenvolvimento e código.'),
            ('Banco de Dados', 'Estudos de SQL e modelagem.'),
            ('Outras disciplinas', 'Leituras, trabalhos e avaliações.'),
        ]
        categorias = {}
        for nome, descricao in dados_categorias:
            categoria, _ = Categoria.objects.get_or_create(nome=nome, defaults={'descricao': descricao})
            categorias[nome] = categoria
        exemplos = [
            ('Revisar unidades básicas de Cibersegurança', 'Revisar funções, listas e dicionários.', 'Programação', 'alta', 'pendente'),
            ('Praticar XSS injection', 'Resolver exercícios de classes e objetos.', 'Programação', 'media', 'andamento'),
            ('Finalizar exercício de Django', 'Concluir as views e os templates.', 'Programação', 'alta', 'pendente'),
            ('Estudar consultas SQL', 'Praticar SELECT, JOIN e GROUP BY.', 'Banco de Dados', 'media', 'concluida'),
            ('Revisar normalização', 'Estudar as formas normais.', 'Banco de Dados', 'baixa', 'pendente'),
            ('Modelar banco de dados', 'Criar o modelo lógico do trabalho.', 'Banco de Dados', 'alta', 'andamento'),
            ('Ler capítulo da disciplina', 'Fazer anotações dos conceitos principais.', 'Outras disciplinas', 'baixa', 'pendente'),
            ('Preparar apresentação', 'Organizar os tópicos para apresentar.', 'Outras disciplinas', 'alta', 'pendente'),
            ('Entregar relatório', 'Revisar e enviar a versão final.', 'Outras disciplinas', 'media', 'concluida'),
            ('Estudar formulários Django', 'Praticar ModelForm e validação.', 'Programação', 'media', 'pendente'),
            ('Revisar relacionamentos ORM', 'Estudar ForeignKey e consultas relacionadas.', 'Banco de Dados', 'alta', 'andamento'),
            ('Resolver lista de exercícios', 'Concluir os exercícios da semana.', 'Outras disciplinas', 'baixa', 'pendente'),
            ('Organizar repositório Git', 'Revisar commits e documentação.', 'Programação', 'media', 'concluida'),
            ('Praticar migrations', 'Criar e aplicar migrations de teste.', 'Banco de Dados', 'media', 'pendente'),
            ('Revisar conteúdo da unidade', 'Fazer uma revisão geral para avaliação.', 'Outras disciplinas', 'alta', 'andamento'),
        ]
        hoje = timezone.localdate()
        for indice, (titulo, descricao, categoria, prioridade, status) in enumerate(exemplos):
            Tarefa.objects.get_or_create(
                titulo=titulo,
                defaults={
                    'descricao': descricao,
                    'categoria': categorias[categoria],
                    'prioridade': prioridade,
                    'status': status,
                    'data_entrega': hoje + timedelta(days=indice + 1),
                },
            )
        self.stdout.write(self.style.SUCCESS('Banco populado: 3 categorias e até 15 tarefas fictícias.'))
