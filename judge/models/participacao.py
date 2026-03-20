from .base_model import BaseModel
from django.db import models
from django.core.validators import MinValueValidator

class Participacao(BaseModel):
    registro = models.DateTimeField(verbose_name='Registro', help_text='Data e hora do registro da participação')

    oficial = models.BooleanField(default=True, verbose_name='Oficial', help_text='Indica se a participação é cafe com leite ou não')

    total_pontos = models.IntegerField(validators=[MinValueValidator(0)],help_text='Total de pontos acumulados pela participação, deve ser um valor inteiro maior ou igual a 0', verbose_name='Total de Pontos')