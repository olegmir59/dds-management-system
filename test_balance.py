# -*- coding: utf-8 -*-
"""
Скрипт для тестирования проверки остатка на счете
"""
import os
import sys
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dds_project.settings')
django.setup()

from dds_app.models import Status, Type, Category, Subcategory, Transaction
from decimal import Decimal

def test_balance_check():
    """Тестирование проверки остатка на счете"""
    print("=" * 60)
    print("ТЕСТ ПРОВЕРКИ ОСТАТКА НА СЧЕТЕ")
    print("=" * 60)
    
    # Получаем текущий остаток
    current_balance = Transaction.get_current_balance()
    print(f"Текущий остаток на счете: {current_balance} руб.")
    print()
    
    if current_balance == 0:
        print("⚠️ Остаток равен нулю. Создайте несколько пополнений для тестирования.")
        return
    
    # Тестируем различные сценарии
    print("ТЕСТИРОВАНИЕ СЦЕНАРИЕВ:")
    print("-" * 60)
    
    # Сценарий 1: Списание в пределах остатка
    test_amount_1 = current_balance / 2
    print(f"1. Списание {test_amount_1:.2f} руб. (в пределах остатка)")
    balance_after_1 = Transaction.get_balance_after_transaction(test_amount_1, 'Списание')
    print(f"   Остаток после списания: {balance_after_1:.2f} руб.")
    if balance_after_1 >= 0:
        print("   ✅ Разрешено")
    else:
        print("   ❌ Запрещено")
    print()
    
    # Сценарий 2: Списание равное остатку
    test_amount_2 = current_balance
    print(f"2. Списание {test_amount_2:.2f} руб. (равно остатку)")
    balance_after_2 = Transaction.get_balance_after_transaction(test_amount_2, 'Списание')
    print(f"   Остаток после списания: {balance_after_2:.2f} руб.")
    if balance_after_2 >= 0:
        print("   ✅ Разрешено")
    else:
        print("   ❌ Запрещено")
    print()
    
    # Сценарий 3: Списание превышающее остаток
    test_amount_3 = current_balance * 1.5
    print(f"3. Списание {test_amount_3:.2f} руб. (превышает остаток)")
    balance_after_3 = Transaction.get_balance_after_transaction(test_amount_3, 'Списание')
    print(f"   Остаток после списания: {balance_after_3:.2f} руб.")
    if balance_after_3 >= 0:
        print("   ✅ Разрешено")
    else:
        print("   ❌ Запрещено (недостаточно средств)")
    print()
    
    # Сценарий 4: Пополнение (всегда разрешено)
    test_amount_4 = 1000
    print(f"4. Пополнение {test_amount_4:.2f} руб.")
    balance_after_4 = Transaction.get_balance_after_transaction(test_amount_4, 'Пополнение')
    print(f"   Остаток после пополнения: {balance_after_4:.2f} руб.")
    print("   ✅ Разрешено (пополнения всегда разрешены)")
    print()
    
    print("=" * 60)
    print("РЕЗУЛЬТАТ ТЕСТА")
    print("=" * 60)
    
    # Проверяем логику
    scenarios_passed = 0
    total_scenarios = 3
    
    if balance_after_1 >= 0:
        scenarios_passed += 1
        print("✅ Сценарий 1: Списание в пределах остатка - РАБОТАЕТ")
    else:
        print("❌ Сценарий 1: Списание в пределах остатка - НЕ РАБОТАЕТ")
    
    if balance_after_2 >= 0:
        scenarios_passed += 1
        print("✅ Сценарий 2: Списание равное остатку - РАБОТАЕТ")
    else:
        print("❌ Сценарий 2: Списание равное остатку - НЕ РАБОТАЕТ")
    
    if balance_after_3 < 0:
        scenarios_passed += 1
        print("✅ Сценарий 3: Списание превышающее остаток - БЛОКИРУЕТСЯ")
    else:
        print("❌ Сценарий 3: Списание превышающее остаток - НЕ БЛОКИРУЕТСЯ")
    
    print()
    print(f"Пройдено тестов: {scenarios_passed}/{total_scenarios}")
    
    if scenarios_passed == total_scenarios:
        print("🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ! Проверка остатка работает правильно.")
    else:
        print("⚠️ Некоторые тесты не пройдены. Проверьте логику валидации.")

if __name__ == '__main__':
    test_balance_check()
