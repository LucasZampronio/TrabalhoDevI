from .base_model import BaseModel
from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from datetime import date
from .problema import Problema

class Teste(BaseModel):
    nome = models.CharField(max_length=80,validators=[MinLengthValidator(3)],
                            verbose_name='Nome',
                            help_text='Nome do teste, deve conter entre 3 e 80 caracteres'
                            )
    
    dados_entrada = models.TextField(max_length=5000,validators=[MinLengthValidator(1)],
                                    help_text='Dados de entrada para o teste, deve conter entre 1 e 500 caracteres',
                                    verbose_name='Dados de Entrada')
    
    dados_saida = models.TextField(max_length=5000,validators=[MinLengthValidator(1)],
                                    help_text='Dados de saída esperados para o teste, deve conter entre 1 e 500 caracteres',
                                    verbose_name='Dados de Saida')
    
    criado = models.DateTimeField(default=models.DateField, verbose_name='Criado', help_text='Data e hora de criação do teste')
    atualizado = models.DateTimeField(validators=[MinValueValidator(date.today)],default=date.today, verbose_name='Atualizado', help_text='Data e hora da última atualização do teste'    )

    problema  = models.ForeignKey(Problema, on_delete=models.CASCADE, related_name='testes', help_text='Problema associado ao teste', verbose_name='Problema')

    def __str__(self):
        return f' Teste {self.nome} - Criado em: {self.criado} - Atualizado em: {self.atualizado}'