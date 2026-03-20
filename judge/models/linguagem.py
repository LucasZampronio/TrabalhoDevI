from .base_model import BaseModel
from django.db import models
from django.core.validators import MinValueValidator, MinLengthValidator

class Linguagem(BaseModel):

    name = models.CharField(max_length=50,
                            validators=[MinLengthValidator(3)]
                            , unique=True
                            ,help_text='Nome da linguagem de programação, deve ser único e conter entre 3 e 50 caracteres',
                            verbose_name='Name')
    
    slug = models.SlugField(max_length=50
                            ,validators=[MinLengthValidator(3)]
                            , unique=True
                            , help_text='Slug da linguagem de programação, deve ser único e conter entre 3 e 50 caracteres'
                            ,verbose_name='Slug')
    
    compilador = models.CharField(validators=[MinLengthValidator(3)],
                                max_length=80,
                                help_text='Comando para compilar a linguagem, deve conter entre 3 e 80 caracteres',
                                verbose_name='Compilador')
    
    versao = models.CharField(validators=[MinLengthValidator(3)],
                               max_length=50,
                               help_text='Versão da linguagem de programação, deve conter entre 3 e 50 caracteres',
                               verbose_name='Versão')
    
    multiplicador_tempo = models.FloatField(validators=[MinValueValidator(1.0)]
                                , help_text='Multiplicador de tempo para a linguagem, deve ser um valor numérico maior ou igual a 1.0',
                                verbose_name='Multiplicador Tempo'  )
    
    multiplicador_memoria = models.FloatField(validators=[MinValueValidator(1.0)],
                                help_text='Multiplicador de memória para a linguagem, deve ser um valor numérico maior ou igual a 1.0',
                                verbose_name='Multiplicador Memória'  )
    
    ativo = models.BooleanField(default=True,
                                help_text='Indica se a linguagem de programação está ativa para submissões',
                                verbose_name='Ativo')

    def __str__(self):
        return f' {self.name} - {self.versao} - {self.compilador} - Multiplicador Tempo: {self.multiplicador_tempo} - Multiplicador Memória: {self.multiplicador_memoria}'