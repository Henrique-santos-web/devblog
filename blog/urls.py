from django.urls import path #* O path() é uma função do Django que cria uma "regra de rota"
                             #*— ela diz: "se o usuário acessar TAL endereço, chame TAL função".
from . import views #* O ponto (.) significa 'diretório atual'

#* Criamos a lista de rotas DESTE aplicativo
urlpatterns = [
    #* path('caminho', função_da_view, nome_apelido)

    #* Caminho vazio '' significa a página raiz
    path('', views.home, name='home')
]