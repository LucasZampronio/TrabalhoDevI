from django.db import models
from ..enumerations.status_submission import StatusSubmission
from django.core.validators import MinLengthValidator, MinValueValidator
from datetime import date
from ..enumerations.nota import Nota
from .linguagem import Linguagem
class Submissao(models.Model):
    linguagem = models.CharField(max_length=100, validators=[MinLengthValidator(3)],
                                  help_text='Linguagem de programação utilizada na submissão',
                                  verbose_name='Linguagem')
    
    codigo_fonte = models.TextField(max_length=10000, validators=[MinLengthValidator(1)],
                                     help_text='Código fonte submetido pelo usuário',
                                     verbose_name='Código Fonte')
    
    status = models.CharField(choices=StatusSubmission.choices, help_text='Status da submissão', verbose_name='Status')

    avaliacao_em = models.DateTimeField( validators=[MinValueValidator(date.today)], verbose_name='Avaliação', help_text='Data e hora da avaliação da submissão')

    tempo_execucao_ms = models.IntegerField(validators=[MinValueValidator(1)], help_text='Tempo de execução da submissão em milissegundos', verbose_name='Tempo Execução (ms)')

    memoria_utilizada_kb = models.IntegerField(validators=[MinValueValidator(32)], help_text='Memória utilizada pela submissão em kilobytes', verbose_name='Memória Utilizada (KB)')

    nota = models.FloatField(choices=Nota.choices, help_text='Nota atribuída à submissão, deve ser um valor numérico maior ou igual a 0.0', verbose_name='Nota')

    log_execucao = models.TextField(validators=[MinLengthValidator(1)], max_length=1000,help_text='Log detalhado da execução da submissão, incluindo mensagens de erro e saída do programa', verbose_name='Log Execução')

    linguagem = models.ForeignKey(Linguagem, on_delete=models.CASCADE, related_name='submissoes', help_text='Linguagem de programação utilizada na submissão', verbose_name='Linguagem')    
    def __str__(self):
        return f' Submissão - Linguagem: {self.linguagem} - Status: {self.status} - Avaliação em: {self.avaliacao_em} - Tempo Execução: {self.tempo_execucao_ms} ms - Memória Utilizada: {self.memoria_utilizada_kb} KB - Nota: {self.nota}'