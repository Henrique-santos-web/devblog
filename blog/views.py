# Importamos a ferramenta para desenvolver texto somples
from django.http import HttpResponse

#* Criamos a nossa ferramenta para a página inicial
def home(request): #* A request é i pedido (comanda) do usuário
    mensagem = "<h1>Bem-vindo ao DevBlog!<h1> <p>Em breve, artigos aqui.<p>"

    #* Devolvemos a resposta (o prato pronto)
    return HttpResponse(mensagem)

# Create your views here.
