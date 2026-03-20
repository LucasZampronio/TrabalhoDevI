from .teste import Teste
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class TesteExemplo(Teste):
    ordem = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)],default=1, unique=True, help_text='Ordem do teste exemplo, deve ser um valor inteiro entre 1 e 10, e deve ser único', verbose_name='Ordem')

    def __str__(self):
        return f' Teste Exemplo {self.nome} - Ordem: {self.ordem} - Criado em: {self.criado} - Atualizado em: {self.atualizado}'