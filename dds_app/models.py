# -*- coding: utf-8 -*-
"""
Модели данных для приложения управления ДДС
"""
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Status(models.Model):
    """
    Справочник статусов операций (Бизнес, Личное, Налог и т.д.)
    """
    name = models.CharField('Название', max_length=100, unique=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Статус'
        verbose_name_plural = 'Статусы'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Type(models.Model):
    """
    Справочник типов операций (Пополнение, Списание и т.д.)
    """
    name = models.CharField('Название', max_length=100, unique=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Тип операции'
        verbose_name_plural = 'Типы операций'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Category(models.Model):
    """
    Справочник категорий, привязанных к типам операций
    (например, Инфраструктура, Маркетинг)
    """
    name = models.CharField('Название', max_length=100)
    type = models.ForeignKey(
        Type,
        on_delete=models.CASCADE,
        related_name='categories',
        verbose_name='Тип операции'
    )
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']
        unique_together = ['name', 'type']
    
    def __str__(self):
        return f"{self.name} ({self.type.name})"


class Subcategory(models.Model):
    """
    Справочник подкатегорий, привязанных к категориям
    (например, VPS, Proxy для Инфраструктуры)
    """
    name = models.CharField('Название', max_length=100)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='subcategories',
        verbose_name='Категория'
    )
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'
        ordering = ['name']
        unique_together = ['name', 'category']
    
    def __str__(self):
        return f"{self.name} ({self.category.name})"


class Transaction(models.Model):
    """
    Запись о движении денежных средств
    """
    date = models.DateField('Дата операции')
    status = models.ForeignKey(
        Status,
        on_delete=models.PROTECT,
        related_name='transactions',
        verbose_name='Статус'
    )
    type = models.ForeignKey(
        Type,
        on_delete=models.PROTECT,
        related_name='transactions',
        verbose_name='Тип операции'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='transactions',
        verbose_name='Категория'
    )
    subcategory = models.ForeignKey(
        Subcategory,
        on_delete=models.PROTECT,
        related_name='transactions',
        verbose_name='Подкатегория'
    )
    amount = models.DecimalField(
        'Сумма',
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    comment = models.TextField('Комментарий', blank=True, default='')
    created_at = models.DateTimeField('Дата создания записи', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления записи', auto_now=True)
    
    class Meta:
        verbose_name = 'Транзакция'
        verbose_name_plural = 'Транзакции'
        ordering = ['-date', '-created_at']
    
    def get_signed_amount(self):
        """
        Возвращает сумму с правильным знаком в зависимости от типа операции
        """
        if self.type.name == 'Списание':
            return -self.amount
        else:
            return self.amount
    
    def get_display_amount(self):
        """
        Возвращает сумму для отображения с знаком и цветом
        """
        if self.type.name == 'Списание':
            return f"-{self.amount}"
        else:
            return f"+{self.amount}"
    
    @classmethod
    def get_current_balance(cls):
        """
        Возвращает текущий остаток на счете
        """
        transactions = cls.objects.all()
        return sum(transaction.get_signed_amount() for transaction in transactions)
    
    @classmethod
    def get_balance_after_transaction(cls, amount, transaction_type_name):
        """
        Возвращает остаток на счете после добавления транзакции
        """
        current_balance = cls.get_current_balance()
        if transaction_type_name == 'Списание':
            return current_balance - amount
        else:
            return current_balance + amount
    
    def __str__(self):
        if self.type.name == 'Списание':
            return f"{self.date} - {self.type.name} - -{self.amount} руб."
        else:
            return f"{self.date} - {self.type.name} - +{self.amount} руб."

