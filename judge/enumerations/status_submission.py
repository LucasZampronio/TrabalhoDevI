from django.db import models

class StatusSubmission(models.TextChoices):
    NOT_ANSWERED = 'Não respondida',
    IN_QUEUE = 'Em fila de execução',
    RUNNING = 'Execução',
    ACCEPTED = 'AceitO',
    WRONG_ANSWER = 'Resposta errada',
    TIME_LIMIT_EXCEEDED = 'Tempo limite excedido',
    MEMORY_LIMIT_EXCEEDED = 'Limite de memória excedido',
    RUNTIME_ERROR = 'Erro de execução',
    COMPILE_ERROR = 'Erro de compilação',
    PRESENTATION_ERROR = 'Erro de apresentação',
    INTERNAL_ERROR = 'Erro interno',

