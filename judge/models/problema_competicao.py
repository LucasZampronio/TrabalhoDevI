from django.db import models
from .base_model import BaseModel
from django.core.validators import MinLengthValidator, MinValueValidator

class ProblemaCompeticao(BaseModel):
    label = models.CharField(max_length=5, validators=[MinLengthValidator(1)], help_text='Label do problema de competição', verbose_name='Label')
    pontos =  models.IntegerField(validators=[MinValueValidator(1)],max_length=100, default=100, help_text='Pontos do problema de competição', verbose_name='Pontos')
    ordem = models.IntegerField(validators=[MinValueValidator(1)], help_text='Ordem do problema de competição', verbose_name='Ordem')