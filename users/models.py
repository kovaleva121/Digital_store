from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Модель - пользователи"""
    email = models.EmailField(unique=True, verbose_name='Почта', help_text='Укажите почту')
    phone = models.CharField(max_length=11, unique=True, blank=True, null=True, verbose_name='Номер телефона',
                             help_text='Укажите номер телефона')
    country = models.CharField(max_length=250, blank=True, null=True, verbose_name='Страна', help_text='Укажите страну')
    city = models.CharField(max_length=200, blank=True, null=True, verbose_name='Город', help_text='Укажите город')
    avatar = models.ImageField(upload_to='users/avatar', blank=True, null=True, verbose_name='Аватар',
                               help_text='Загрузите аватар')
    first_name = models.CharField(max_length=30, verbose_name='Имя', help_text='Укажите имя')
    last_name = models.CharField(max_length=30, verbose_name='Фамилия', help_text='Укажите фамилию')
    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        """Метаданные"""
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'Имя: {self.first_name}, Фамилия:{self.last_name}, почта - {self.email}'
