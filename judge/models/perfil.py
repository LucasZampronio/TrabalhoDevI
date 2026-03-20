from .base_model import BaseModel
from django.db import models
from django.core.validators import MinLengthValidator
from ..enumerations.genero import Genero
from ..enumerations.idioma import Idioma
from datetime import date

class Perfil(BaseModel):
    data_nascimento = models.DateField(help_text='Data de nascimento do usuário', verbose_name='Data de Nascimento')
    pais = models.CharField(max_length=100, validators=[MinLengthValidator(3)], help_text='País de residência do usuário, deve conter entre 3 e 50 caracteres', verbose_name='País')
    genero = models.CharField(choices=Genero.choices, help_text='Gênero do usuário', verbose_name='Gênero')
    pagina_pessoal = models.URLField(validators=[MinLengthValidator(15)],max_length=150,
    blank=True, null=True, help_text='URL da página pessoal do usuário', verbose_name='Página Pessoal')

    biografia = models.TextField(blank=True, null=True, help_text='Biografia do usuário', verbose_name='Biografia')

    idioma = models.CharField(choices=Idioma.choices, help_text='Idioma preferido do usuário', verbose_name='Idioma')

    premium = models.BooleanField(default=False, help_text='Indica se o usuário é premium ou não', verbose_name='Premium')

    membro_desde = models.DateField(default=date.today, help_text='Data e hora de criação do perfil do usuário', verbose_name='Membro Desde')

    instituicao = models.CharField(max_length=150, validators=[MinLengthValidator(3)], blank=True, null=True, help_text='Instituição de ensino do usuário, deve conter entre 3 e 150 caracteres', verbose_name='Instituição')

    posicao_ranking = models.IntegerField(validators=[MinLengthValidator(1)], blank=True, null=True, help_text='Posição do usuário no ranking geral', verbose_name='Posição no Ranking')

    resolvidos = models.IntegerField(validators=[MinLengthValidator(0)], default=0, help_text='Número de problemas resolvidos pelo usuário', verbose_name='Problemas Resolvidos')

    submetidos = models.IntegerField(validators=[MinLengthValidator(0)], default=0, help_text='Número de submissões feitas pelo usuário', verbose_name='Submissões')    

    treinador = models.BooleanField(default=False, help_text='Indica se o usuário é um treinador ou não', verbose_name='Treinador')

    def __str__(self):
        return f' Perfil - Data de Nascimento: {self.data_nascimento} - País: {self.pais} - Gênero: {self.genero} - Página Pessoal: {self.pagina_pessoal} - Biografia: {self.biografia} - Idioma: {self.idioma} - Premium: {self.premium} - Membro Desde: {self.membro_desde} - Instituição: {self.instituicao} - Posição no Ranking: {self.posicao_ranking} - Problemas Resolvidos: {self.resolvidos} - Submissões: {self.submetidos} - Treinador: {self.treinador}' 