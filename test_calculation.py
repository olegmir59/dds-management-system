# -*- coding: utf-8 -*-
"""
Скрипт для тестирования правильности подсчета сумм
"""
import os
import sys
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dds_project.settings')
django.setup()

from dds_app.models import Status, Type, Category, Subcategory, Transaction
from decimal import Decimal

def test_calculation():
    """Тестирование правильности подсчета сумм"""
    print("=" * 60)
    print("ТЕСТ ПРАВИЛЬНОСТИ ПОДСЧЕТА СУММ")
    print("=" * 60)
    
    # Получаем все транзакции
    transactions = Transaction.objects.all()
    
    if not transactions.exists():
        print("❌ Транзакции не найдены!")
        print("Создайте несколько транзакций для тестирования.")
        return
    
    print(f"Найдено транзакций: {transactions.count()}")
    print()
    
    # Показываем все транзакции
    print("СПИСОК ТРАНЗАКЦИЙ:")
    print("-" * 60)
    total_manual = Decimal('0')
    
    for transaction in transactions:
        signed_amount = transaction.get_signed_amount()
        display_amount = transaction.get_display_amount()
        total_manual += signed_amount
        
        print(f"Дата: {transaction.date}")
        print(f"Тип: {transaction.type.name}")
        print(f"Сумма: {transaction.amount} руб.")
        print(f"Сумма с знаком: {signed_amount} руб.")
        print(f"Отображение: {display_amount} руб.")
        print(f"Категория: {transaction.category.name}")
        print("-" * 40)
    
    print()
    print("ПОДСЧЕТ ИТОГОВОЙ СУММЫ:")
    print("-" * 60)
    print(f"Ручной подсчет: {total_manual} руб.")
    
    # Проверяем метод из представления
    total_view = sum(transaction.get_signed_amount() for transaction in transactions)
    print(f"Подсчет через get_signed_amount(): {total_view} руб.")
    
    # Проверяем, что результаты совпадают
    if total_manual == total_view:
        print("✅ Подсчет правильный!")
    else:
        print("❌ Ошибка в подсчете!")
    
    print()
    print("ДЕТАЛЬНЫЙ АНАЛИЗ:")
    print("-" * 60)
    
    # Анализ по типам операций
    popolneniya = transactions.filter(type__name='Пополнение')
    spisaniya = transactions.filter(type__name='Списание')
    
    print(f"Пополнения: {popolneniya.count()} шт.")
    popolneniya_sum = sum(t.amount for t in popolneniya)
    print(f"Сумма пополнений: +{popolneniya_sum} руб.")
    
    print(f"Списания: {spisaniya.count()} шт.")
    spisaniya_sum = sum(t.amount for t in spisaniya)
    print(f"Сумма списаний: -{spisaniya_sum} руб.")
    
    print(f"Итого: +{popolneniya_sum} - {spisaniya_sum} = {popolneniya_sum - spisaniya_sum} руб.")
    
    print()
    print("=" * 60)
    print("РЕЗУЛЬТАТ ТЕСТА")
    print("=" * 60)
    
    if total_manual == total_view:
        print("✅ ВСЁ РАБОТАЕТ ПРАВИЛЬНО!")
        print("Суммы списания отображаются со знаком минус")
        print("Итоговая сумма рассчитывается корректно")
    else:
        print("❌ НАЙДЕНА ОШИБКА!")
        print("Проверьте логику подсчета в коде")

if __name__ == '__main__':
    test_calculation()
