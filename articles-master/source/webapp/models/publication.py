from django.contrib.auth import get_user_model
from django.db import models
from webapp.validators import MinLengthValidator


class Publication(models.Model):
    title = models.CharField(max_length=50, null=False, blank=False, verbose_name="Заголовок")
    content = models.TextField(max_length=5000, validators=[MinLengthValidator(20)], null=False, blank=False,
                               verbose_name="Контент")
    likes = models.ManyToManyField(get_user_model(), related_name='likes', blank=True, verbose_name='Лайки')
    author = models.ForeignKey(get_user_model(), related_name='publications', on_delete=models.CASCADE,verbose_name='Автор')

    def __str__(self):
        return f'{self.pk} - {self.title}'
