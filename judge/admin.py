from django.contrib import admin

from .models.categoria import Categoria
from .models.competicao import Competicao
from .models.linguagem import Linguagem
from .models.participacao import Participacao
from .models.perfil import Perfil
from .models.problema_competicao import ProblemaCompeticao
from .models.problema import Problema
from .models.submissao import Submissao
from .models.teste_caso import TesteCaso
from .models.teste_exemplo import TesteExemplo
from .models.teste import Teste

# Registrando as classes (maiúsculas)
admin.site.register(Categoria)
admin.site.register(Competicao)
admin.site.register(Linguagem)
admin.site.register(Participacao)
admin.site.register(Perfil)
admin.site.register(Problema)
admin.site.register(ProblemaCompeticao)
admin.site.register(Submissao)
admin.site.register(Teste)
admin.site.register(TesteCaso)
admin.site.register(TesteExemplo)