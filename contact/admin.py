from django.contrib import admin
from contact import models

# Register your models here.

@admin.register(models.Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('id','first_name','last_name','phone','show')
    ordering = ('id',) #PARA ORDENAR DE FORMA DECRESCENTE É SÓ COLOCAR UM SINAL DE MENOS NA FRENDE DO id ('-id')
    list_filter = ('created_date',) #COLOCA UMA ABA DE FILTROS 
    search_fields = ('id','first_name','last_name',) #COLOCA UM CAMPO DE PESQUISA PARA PESQUISARMOS O CONTATO
    list_per_page = 10 #COLOCA UM CONTATO POR PÁGINA
    list_max_show_all = 100 #AO APERTAR MOSTRAR TUDO, ELE SÓ MOSTRA 100 CONTATOS, PARA NÃO PESAR O BANCO DE DADOOS
    list_editable = ('first_name','last_name','show') #DEIXA OS CAMPOS EDITÁVEIS 
    list_display_links = ('id', 'phone',) #COLOCA UM LINK PARA ACESSAR RAPIDAMENTE O CONTATO

@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = 'name',
    ordering = 'id',
    