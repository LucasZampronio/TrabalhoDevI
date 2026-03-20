from .base_model import BaseModel
from django.db import models

from django.core.validators import MinLengthValidator

class Categoria(BaseModel):
    name = models.CharField(max_length=50,validators=[MinLengthValidator(5)], unique=True, help_text='Nome da categoria, deve ser único e conter entre 3 e 50 caracteres',verbose_name='Name')
    slug = models.SlugField(max_length=50,validators=[MinLengthValidator(5)], unique=True, help_text='Slug da categoria, deve ser único e conter entre 3 e 50 caracteres',verbose_name='Slug')
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return f' Categoria {self.name} - {self.slug} - {self.descricao}'