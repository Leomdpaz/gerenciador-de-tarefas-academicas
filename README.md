# Organizaê — Gerenciador de Tarefas Acadêmicas

## 1. Identificação
- **Projeto:** Organizaê — Gerenciador de Tarefas Acadêmicas
- **Integrante(s):** Leonardo Maciel
- **Disciplina:** Programação Web
- **Turma:** Ciência da computação - 6º Período

## 2. Descrição
O Organizaê ajuda estudantes a organizar atividades acadêmicas, acompanhar prazos e visualizar o andamento das tarefas. O usuário é um estudante que precisa registrar trabalhos, estudos e entregas em um só lugar.

O sistema possui dois modelos: `Categoria`, que agrupa atividades por assunto, e `Tarefa`, que representa cada atividade. Uma categoria pode possuir várias tarefas; cada tarefa pertence a uma categoria por meio de `ForeignKey`.

Regras de negócio implementadas:
1. O título da tarefa deve possuir pelo menos cinco caracteres.
2. A data de entrega não pode estar no passado.
3. Uma tarefa concluída não pode ser editada nem reaberta. Ao marcar uma tarefa como concluída, a data e hora da conclusão são registradas automaticamente.

## 3. Modelos e relacionamentos
- **Categoria:** `nome` (único) e `descricao`.
- **Tarefa:** `titulo`, `descricao`, `data_entrega`, `prioridade`, `status`, `categoria`, `criada_em` e `concluida_em`.
- **Relacionamento:** `Tarefa.categoria` usa `ForeignKey(Categoria, on_delete=PROTECT)`. `PROTECT` impede excluir uma categoria enquanto houver tarefas associadas, evitando registros com referência inválida.
- **Status:** `pendente`, `andamento` e `concluida`; o padrão é `pendente`.

## 4. Funcionalidades
- Painel inicial com total de tarefas e contagem por status.
- Cadastro, listagem, detalhes, edição e exclusão de tarefas.
- Confirmação antes de excluir.
- Alteração do status por formulário POST.
- Cadastro e listagem de categorias.
- Busca parcial por título ou descrição.
- Filtros por status e categoria.
- Ordenação da listagem da tarefa mais recente para a mais antiga.
- Interface responsiva com templates e CSS estático.

## 5. Regras de negócio e localização no código
1. **Título com no mínimo cinco caracteres:** `app/forms.py`, método `TarefaForm.clean_titulo`.
2. **Data de entrega não pode estar no passado:** `app/forms.py`, método `TarefaForm.clean_data_entrega`.
3. **Tarefa concluída não pode ser editada ou reaberta; conclusão recebe data/hora automaticamente:** `app/views.py`, funções `editar_tarefa` e `alterar_status`; `app/models.py`, método `Tarefa.save`.

As validações do formulário são executadas no servidor e apresentam mensagens junto aos campos inválidos.

## 6. Consultas ORM
- `app/views.py`, função `inicio`: `Tarefa.objects.count()` calcula o total; `filter(status=...).count()` calcula cada indicador; a consulta `data_entrega__gte` recupera próximos prazos.
- `app/views.py`, função `lista_tarefas`: `select_related('categoria')` carrega a categoria relacionada; `icontains` realiza busca parcial; `filter(status=...)` e `filter(categoria_id=...)` aplicam filtros; `order_by('-criada_em')` ordena da mais recente para a mais antiga.
- `app/views.py`, função `lista_categorias`: `Categoria.objects.all()` lista os cadastros.

## 7. Como executar
Requisitos: Python 3.10 ou superior.

```bash
# 1. Entre na pasta do projeto
cd gerenciador_tarefas_academicas

# 2. Crie e ative o ambiente virtual (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# No macOS/Linux, use: source .venv/bin/activate

# 3. Instale as dependências
python -m pip install -r requirements.txt

# 4. Gere e aplique as migrations
python manage.py makemigrations app
python manage.py migrate

# 5. Popule o banco de demonstração
python manage.py popular_banco

# 6. Inicie o servidor
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/` no navegador. O banco SQLite fica no arquivo `db.sqlite3` na raiz do projeto.

### Ciclo de migrations
`makemigrations` compara os modelos com o histórico de migrations e cria um arquivo com as alterações necessárias no esquema. `migrate` executa essas alterações no banco SQLite. Quando um modelo muda, uma nova migration registra a mudança para que o banco possa ser atualizado de forma reproduzível, sem apagar os dados existentes.

## 8. Como popular
Execute `python manage.py popular_banco`. O comando cria três categorias e quinze tarefas fictícias, com diferentes status e prioridades. Ele usa `get_or_create`, então pode ser executado novamente sem duplicar os registros de demonstração. Também é possível criar registros pelas páginas do sistema.

## 9. Estrutura do projeto
```text
gerenciador_tarefas_academicas/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── config/                 # configurações e URLs do projeto Django
└── app/                     # aplicação principal
    ├── models.py           # modelos e relacionamento
    ├── forms.py            # ModelForms e validações
    ├── views.py            # consultas ORM e operações
    ├── urls.py             # rotas da aplicação
    ├── admin.py            # registro no admin
    ├── management/         # comando para dados de demonstração
    ├── templates/app/  # páginas HTML
    └── static/css/ # folha de estilos
```

## 10. Histórico e participação
O projeto foi estruturado em etapas: modelos e relacionamento; formulários e validações; views e rotas CRUD; templates e CSS; dados de demonstração e documentação. **Preencher esta seção com os commits, branches e a participação real de cada integrante.** Não declare branches ou commits que não tenham sido efetivamente criados.

## 11. Decisões técnicas
1. **SQLite:** foi mantido o banco padrão do Django, conforme o enunciado, para reduzir configuração e facilitar a execução local.
2. **`on_delete=PROTECT`:** evita excluir uma categoria que ainda esteja sendo utilizada por tarefas.
3. **Validação no `ModelForm`:** mantém as regras de entrada no servidor e permite exibir erros próximos aos campos.
4. **Mudança de status por POST:** a alteração grava dados e, por isso, usa formulário POST com proteção CSRF, em vez de um link GET.
5. **Sem autenticação e sem API:** esses recursos não são exigidos para a entrega base e foram deixados fora para manter o escopo enxuto.

## 12. Limitações
- Não há autenticação nem separação de tarefas por usuário.
- O projeto não foi publicado em hospedagem.
- Não foi implementada a API opcional com `fetch`.
- A edição e a exclusão de categorias não fazem parte do escopo atual.

## 13. Uso de IA
| Data | Descrição do modelo | Prompt utilizado | Onde foi usado |
|---|---|---|---|
| 10/12/2026 | ChatGPT | Solicitação para executar os requisitos do projeto de Programação Web. | Planejamento, estrutura Django, ajuda no CSS e documentação. |

## 14. Endpoints da API
Não foi implementadO.  
