# cash_flow/models.py
from django.db import models
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        related_name='parents'
    )
    
    def __str__(self):
        return self.name

class Entry(models.Model):
    
    STATUS_CHOICES = [
        ('buisness', "Бизнес"),
        ('personal', "Личное"),
        ('tax', "Налог")
    ]
    
    OPERATION_TYPES = [
        ('deposit', 'Пополнение'),
        ('withdrawal', 'Списание'),
    ]
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name='Статус')
    operation_type = models.CharField(max_length=20, choices=OPERATION_TYPES, verbose_name='Тип операции')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма')
    comment = models.TextField(blank=True, null=True, verbose_name='Комментарий')
    record_date = models.DateField(default=timezone.now, verbose_name='Дата')
    
    category = models.ForeignKey(
        Category,
        on_delete=models.DO_NOTHING,
        null=True,
        blank=True,
        verbose_name="Категория",
        related_name='category'

    )
    
    subcategory = models.ForeignKey(
        Category,
        on_delete=models.DO_NOTHING,
        null=False,
        blank=False,
        verbose_name="Подкатегория",
        related_name='subcategory'
    )
    
    
    def __str__(self):
        return f"{self.operation_type} - {self.amount}"