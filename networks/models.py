from django.db import models
from rest_framework.exceptions import ValidationError
from config.settings import AUTH_USER_MODEL


class Supplier(models.Model):
    """Модель - поставщик"""
    SUPPLIER_TYPE = [
        ('FACTORY', 'Завод'),
        ('RETAIL', 'Розничная сеть'),
        ('IE', 'Индивидуальный предприниматель')
    ]

    type = models.CharField(max_length=10, choices=SUPPLIER_TYPE, verbose_name='Тип звена',
                            help_text='Выберите тип звена')
    level = models.PositiveIntegerField(default=0, editable=False, verbose_name='Уровень иерархии')
    # Контактные данные
    name = models.CharField(max_length=250, verbose_name='Название', help_text='Укажите название')
    email = models.EmailField(verbose_name='Почта', help_text='Укажите почту')
    country = models.CharField(max_length=250, verbose_name='Страна', help_text='Укажите страну')
    city = models.CharField(max_length=150, verbose_name='Город', help_text='Укажите город')
    street = models.CharField(max_length=250, verbose_name='Улица', help_text='Укажите улицу')
    house_number = models.PositiveIntegerField(blank=True, null=True, verbose_name='Номер дома',
                                               help_text='Укажите номер дома')
    owner = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Пользователь',
                              help_text='Укажите пользователя')

    # Иерархия и финансы
    supplier = models.ForeignKey('self', on_delete=models.SET_NULL, blank=True, null=True, verbose_name='Поставщик',
                                 related_name='children')
    debt = models.DecimalField(max_digits=20, decimal_places=2, default=0.00, verbose_name='Задолженность')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата и время создания')

    def clean(self):
        """Валидация данных перед сохранением"""
        errors = {}

        if self.type == 'FACTORY' and self.supplier:
            errors['supplier'] = 'У завода не может быть поставщика'

        if self.type == 'FACTORY' and self.level != 0:
            errors['level'] = 'Завод должен иметь уровень 0'

        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        """Переопределяем save для автоматической валидации и вычисления уровня"""

        # Вычисляем уровень
        if self.supplier is None:
            self.level = 0
        else:
            self.level = self.supplier.level + 1

        # Валидируем
        self.clean()

        # Сохраняем
        super().save(*args, **kwargs)

        # Обновляем уровень детей
        self.update_children_levels()

    def update_children_levels(self):
        """Обновляет уровень всех дочерних элементов."""
        for child in self.children.all():
            child.level = self.level + 1
            child.save(update_fields=['level'])
            child.update_children_levels()

    class Meta:
        """Метаданные"""
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'

    def __str__(self):
        """Строковое отображение"""
        return f'{self.type}: {self.name}'


class Product(models.Model):
    """Модель - продукт"""
    name = models.CharField(max_length=250, verbose_name='Название', help_text='Укажите название')
    model = models.CharField(max_length=150, verbose_name='Модель', help_text='Укажите модель')
    supplier = models.ManyToManyField(Supplier, verbose_name='Поставщик', related_name='products')
    release_date = models.DateField(verbose_name='Дата выхода продукта', help_text='Укажите дату выхода продукта')
    owner = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Пользователь',
                              help_text='Укажите пользователя')

    class Meta:
        """Метаданные"""
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        """Строковое представление"""
        return f'Продукт:{self.name}, Модель:{self.model}'


class ProductSupplier(models.Model):
    """Промежуточная модель для связи продукта с поставщиком"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Продукт')
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name='Поставщик')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name='Цена')
    quantity = models.PositiveIntegerField(default=0, verbose_name='Кол-во товара на складе')
    owner = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Пользователь',
                              help_text='Укажите пользователя')

    class Meta:
        """Метаданные"""
        verbose_name = 'Связь продукта с поставщиком'
        verbose_name_plural = 'Связи продуктов с поставщиками'

    def __str__(self):
        """Строковое представление"""
        return f'{self.product} - {self.supplier}'
