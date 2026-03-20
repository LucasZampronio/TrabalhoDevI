from .teste import Teste

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class TesteCaso(Teste):
    peso = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(20)],default=20, help_text='Peso do teste caso, deve ser um valor inteiro entre 1 e 20', verbose_name='Peso')

    def __str__(self):
        return f' Teste Exemplo {self.nome} - Peso: {self.peso} - Criado em: {self.criado} - Atualizado em: {self.atualizado}'