# Agenda de Contatos (Django)

Aplicação web de agenda em que cada usuário cria uma conta e cadastra os seus contatos, com foto, categoria e busca. Projeto de estudo para praticar Django: autenticação, formulários, banco de dados relacional e templates.

## Funcionalidades

- Cadastro, login e logout de usuários; edição dos dados do perfil e troca de senha.
- CRUD de contatos: nome, sobrenome, telefone, e-mail, descrição, categoria e foto.
- Listagem paginada (10 por página) dos contatos do usuário logado.
- Busca por nome, sobrenome, telefone e e-mail.
- Categorias de contato.
- Validações nos formulários (e-mail único, tamanho mínimo dos nomes, confirmação de senha).
- Proteção CSRF nos formulários.
- Painel Django Admin personalizado (filtros, busca e edição direto na lista).

## Tecnologias

- Python 3.12 ou superior
- Django 6.0
- SQLite
- Pillow (upload de imagens)
- HTML e CSS (templates Django com herança e parciais)

## Estrutura

```
project/           configurações do Django (settings, urls)
contact/           app principal
  models.py        Contact e Category
  forms.py         formulários e validações
  views/           contact_views.py, contact_forms.py, user_forms.py
  templates/       telas do app
base_templates/    base.html e parciais (cabeçalho, mensagens, paginação)
base_static/       CSS global
```

## Como rodar

1. Clone o repositório e entre na pasta do projeto.
2. Crie e ative o ambiente virtual.

   Windows (PowerShell):
```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
```

   Linux ou macOS:
```bash
   python3 -m venv venv
   source venv/bin/activate
```

3. Instale as dependências e prepare o banco:
```bash
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
```

4. Inicie o servidor:
```bash
   python manage.py runserver
```

Acesse `http://127.0.0.1:8000/`. O cadastro de usuário fica em `/user/create/` e o admin em `/admin/`.
