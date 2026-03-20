from .base_model import BaseModel
from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from datetime import date
from .perfil import Perfil

class Competicao(BaseModel):
    nome = models.CharField(validators=[MinLengthValidator(5)], max_length=200,help_text='Nome da competição, deve conter entre 5 e 200 caracteres', verbose_name='Nome')
    slug = models.SlugField(validators=[MinLengthValidator(5)], max_length=50, unique=True, help_text='Slug da competição, deve ser único e conter entre 5 e 200 caracteres', verbose_name='Slug')
    descricao = models.TextField(blank=True, null=True, help_text='Descrição da competição, campo opcional', verbose_name='Descrição')
    url = models.URLField(blank=True, null=True, help_text='URL da competição, campo opcional', verbose_name='URL')
    inicio = models.DateField(help_text='Data de início da competição', verbose_name='Início')
    termino = models.DateField(help_text='Data de término da competição', verbose_name='Término')
    freeze = models.DateField(blank=True, null=True, help_text='Data de congelamento da competição, campo opcional', verbose_name='Freeze')
    penalidade = models.IntegerField(validators=[MinLengthValidator(0)], default=0, help_text='Penalidade por submissão incorreta', verbose_name='Penalidade')
    criado = models.DateTimeField(default=models.DateField, verbose_name='Criado', help_text='Data e hora de criação do teste')
    atualizado = models.DateTimeField(validators=[MinValueValidator(date.today)],default=date.today, verbose_name='Atualizado', help_text='Data e hora da última atualização do teste'    )


    perfil = models.ManyToManyField(Perfil, help_text='Perfis de usuários associados à competição, campo opcional', verbose_name='Perfis')

    def __str__(self):
        return f' Competição {self.nome} - Início: {self.inicio} - Término: {self.termino} - Penalidade: {self.penalidade} - Criado em: {self.criado} - Atualizado em: {self.atualizado}'