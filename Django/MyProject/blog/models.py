from django.db import models
from django.utils import timezone

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name= 'Пост')
    text = models.TextField(verbose_name= 'текст')
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

