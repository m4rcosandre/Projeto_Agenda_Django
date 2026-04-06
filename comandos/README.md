Iniciar o projeto Django

python -m venv venv
.\venv\Scripts\Activate (powershell)
pip install django
django-admin startproject project .
Configurar o git

git config --global user.name 'Seu nome'
git config --global user.email 'seu_email@gmail.com'
git config --global init.defaultBranch main
# Configure o .gitignore
git init
git add .
git commit -m 'Mensagem'
git remote add origin URL_DO_GIT

Criar um app : python manage.py startapp contact
criar as pastas templates globais "base_templates/global/base.html"
criar a pasta de arquivos static globais "base_static/global/css/style.css"
configurar no settings:
Os templates vai em Templates e coloca BASE_DIR / 'base_templates'
Os statics, abaixo de STATIC_URL, colocamos STATICFILES_DIRS = (BASE_DIRS / 'base_static',)

Agora vamos fazer todo o endereçcamento. 
Criaremos a pasta urls.py do nosso app.
                                              COLOCAREMOS A URL DE VIEWS
from django.urls import path
from contact import views

app_name = 'contact'

urlpatterns = [
    path('', views.index, name='index'),
]
                                                    CRIAMOS A VIEW:
from django.shortcuts import render

# Create your views here.

def index(request):
    return render(
        request, 'contact/index.html',
    )
                                             AJUSTAMOS NA URL DO PROJETO
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('', include('contact.urls')),
    path('admin/', admin.site.urls),
]


                                                CRIAR CONEXÃO COM O SQLITE

Vamos até o app sqlite e fazemos a conexão indo até a pasta do arquivo.
Agora em models.py colocamos nossa classe para os campos em SQL.
                                          MIGRANDO A BASE DE DADOS DO PYTHON
python manage.py makemigrations 
python manage.py migrate

                                             COLOCANDO O BANCO DE DADOS NO ADMIN 
from django.contrib import admin
from contact import models

# Register your models here.

@admin.register(models.Contact)
class ContactAdmin(admin.ModelAdmin):
    ...

                                            CUSTOMIZANDO O ADMIN
Podemos customizar a área do admin, colocando os campos que quisermos, basta irmos em admin e no lugar dos 3 pontos colocar-mos os campos desejados. Exemplo:

from django.contrib import admin
from contact import models

# Register your models here.

@admin.register(models.Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('id','first_name','last_name','phone',)
    ordering = ('id',) #PARA ORDENAR DE FORMA DECRESCENTE É SÓ COLOCAR UM SINAL DE MENOS NA FRENDE DO id ('-id')
    list_filter = ('created_date',) #COLOCA UMA ABA DE FILTROS 
    search_fields = ('id','first_name','last_name',) #COLOCA UM CAMPO DE PESQUISA PARA PESQUISARMOS O CONTATO
    list_per_page = 10 #COLOCA UM CONTATO POR PÁGINA
    list_max_show_all = 100 #AO APERTAR MOSTRAR TUDO, ELE SÓ MOSTRA 100 CONTATOS, PARA NÃO PESAR O BANCO DE DADOOS
    list_editable = ('first_name','last_name') #DEIXA OS CAMPOS EDITÁVEIS 
    list_display_links = ('id', 'phone',) #COLOCA UM LINK PARA ACESSAR RAPIDAMENTE O CONTATO
