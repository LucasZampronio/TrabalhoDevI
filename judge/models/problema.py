from .base_model import BaseModel
from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from ..enumerations.nota import Nota
from ..enumerations.dificuldade import Dificuldade
from ..enumerations.idioma import Idioma
from ..enumerations.limite_tempo import LimiteTempo
from ..enumerations.limite_memoria import LimiteMemoria
from datetime import date
from .categoria import Categoria
from .linguagem import Linguagem
from .competicao import Competicao
from .perfil import Perfil


class Problema(BaseModel):
    cod = models.CharField(max_length=20,validators=[MinLengthValidator(4)], unique=True, help_text='Código do problema', verbose_name='Código')

    titulo = models.CharField(max_length=200,validators=[MinLengthValidator(5)], help_text='Título do problema', verbose_name='Título')

    enunciado = models.TextField(max_length=5000,validators=[MinLengthValidator(10)], help_text='Enunciado do problema', verbose_name='Enunciado')

    enunciado_entrada = models.TextField(max_length=2000,validators=[MinLengthValidator(10)], help_text='Enunciado da entrada do problema', verbose_name='Enunciado da Entrada')

    enunciado_saida = models.TextField(max_length=2000,validators=[MinLengthValidator(10)], help_text='Enunciado da saída do problema', verbose_name='Enunciado da Saída')

    dificuldade = models.CharField(choices=Dificuldade, help_text='Dificuldade do problema', verbose_name='Dificuldade')

    idioma = models.CharField(choices=Idioma, help_text='Idioma do problema', verbose_name='Idioma')    

    fonte = models.CharField(max_length=150,validators=[MinLengthValidator(3)], blank=True, null=True, help_text='Fonte do problema', verbose_name='Fonte')

    limite_tempo_ms= models.CharField(choices=LimiteTempo,default=LimiteTempo.S1, help_text='Limite de tempo para a execução do problema em milissegundos', verbose_name='Limite de Tempo (ms)')

    Limite_memoria_kb = models.CharField(choices=LimiteMemoria,default=LimiteMemoria.MB32, help_text='Limite de memória para a execução do problema em kilobytes', verbose_name='Limite de Memória (KB)')

    publico = models.BooleanField(default=True, help_text='Indica se o problema é público ou privado', verbose_name='Público')

    nota = models.FloatField(choices=Nota, help_text='Nota do problema, deve ser um valor numérico maior ou igual a 0.0', verbose_name='Nota')

    criado = models.DateTimeField(default=models.DateField, verbose_name='Criado', help_text='Data e hora de criação do teste')
    atualizado = models.DateTimeField(validators=[MinValueValidator(date.today)],default=date.today, verbose_name='Atualizado', help_text='Data e hora da última atualização do teste'    )

    categoria = models.ManyToManyField(Categoria, help_text='Categorias associadas ao problema', verbose_name='Categorias')
    linguagem = models.ManyToManyField(Linguagem, help_text='Linguagens de programação permitidas para o problema', verbose_name='Linguagens')
    competicao = models.ManyToManyField(Competicao, help_text='Competições associadas ao problema, campo opcional', verbose_name='Competições')
    perfil = models.ManyToManyField(Perfil, help_text='Perfis de usuários que criaram ou resolveram o problema', verbose_name='Perfis')

    def __str__(self):
        return f' Problema {self.cod} - {self.titulo} - Dificuldade: {self.dificuldade} - Idioma: {self.idioma} - Fonte: {self.fonte} - Limite Tempo: {self.limite_tempo_ms} ms - Limite Memória: {self.Limite_memoria_kb} KB - Público: {self.publico} - Nota: {self.nota} - Criado em: {self.criado} - Atualizado em: {self.atualizado}'  