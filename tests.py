# -*- coding: utf-8 -*-
# Файл для будущих тестов

"""
Примеры тестов для проекта управления ДДС

Для запуска тестов используйте:
    python manage.py test

Для создания тестов раскомментируйте и дополните код ниже.
"""

# from django.test import TestCase, Client
# from django.urls import reverse
# from dds_app.models import Status, Type, Category, Subcategory, Transaction
# from decimal import Decimal
# from datetime import date


# class StatusModelTest(TestCase):
#     """Тесты для модели Status"""
    
#     def setUp(self):
#         self.status = Status.objects.create(name="Тест")
    
#     def test_status_creation(self):
#         """Тест создания статуса"""
#         self.assertEqual(self.status.name, "Тест")
#         self.assertEqual(str(self.status), "Тест")


# class TransactionModelTest(TestCase):
#     """Тесты для модели Transaction"""
    
#     def setUp(self):
#         # Создание тестовых данных
#         self.status = Status.objects.create(name="Бизнес")
#         self.type_obj = Type.objects.create(name="Списание")
#         self.category = Category.objects.create(name="Инфраструктура", type=self.type_obj)
#         self.subcategory = Subcategory.objects.create(name="VPS", category=self.category)
        
#     def test_transaction_creation(self):
#         """Тест создания транзакции"""
#         transaction = Transaction.objects.create(
#             date=date.today(),
#             status=self.status,
#             type=self.type_obj,
#             category=self.category,
#             subcategory=self.subcategory,
#             amount=Decimal('1000.00'),
#             comment="Тестовая транзакция"
#         )
#         self.assertEqual(transaction.amount, Decimal('1000.00'))
#         self.assertIn("Списание", str(transaction))


# class TransactionViewsTest(TestCase):
#     """Тесты для представлений транзакций"""
    
#     def setUp(self):
#         self.client = Client()
#         # Создание тестовых данных
#         self.status = Status.objects.create(name="Бизнес")
#         self.type_obj = Type.objects.create(name="Списание")
#         self.category = Category.objects.create(name="Инфраструктура", type=self.type_obj)
#         self.subcategory = Subcategory.objects.create(name="VPS", category=self.category)
    
#     def test_transaction_list_view(self):
#         """Тест главной страницы со списком транзакций"""
#         response = self.client.get(reverse('transaction_list'))
#         self.assertEqual(response.status_code, 200)
#         self.assertTemplateUsed(response, 'dds_app/transaction_list.html')
    
#     def test_transaction_create_view_get(self):
#         """Тест отображения формы создания транзакции"""
#         response = self.client.get(reverse('transaction_create'))
#         self.assertEqual(response.status_code, 200)
#         self.assertTemplateUsed(response, 'dds_app/transaction_form.html')
    
#     def test_transaction_create_view_post(self):
#         """Тест создания транзакции через POST запрос"""
#         data = {
#             'date': date.today(),
#             'status': self.status.id,
#             'type': self.type_obj.id,
#             'category': self.category.id,
#             'subcategory': self.subcategory.id,
#             'amount': '1500.00',
#             'comment': 'Тестовая транзакция'
#         }
#         response = self.client.post(reverse('transaction_create'), data)
#         self.assertEqual(response.status_code, 302)  # Redirect после успешного создания
#         self.assertEqual(Transaction.objects.count(), 1)


# class DirectoriesViewsTest(TestCase):
#     """Тесты для представлений справочников"""
    
#     def setUp(self):
#         self.client = Client()
    
#     def test_directories_view(self):
#         """Тест страницы управления справочниками"""
#         response = self.client.get(reverse('directories'))
#         self.assertEqual(response.status_code, 200)
#         self.assertTemplateUsed(response, 'dds_app/directories.html')


# class AjaxViewsTest(TestCase):
#     """Тесты для AJAX эндпоинтов"""
    
#     def setUp(self):
#         self.client = Client()
#         self.type_obj = Type.objects.create(name="Списание")
#         self.category = Category.objects.create(name="Инфраструктура", type=self.type_obj)
#         self.subcategory = Subcategory.objects.create(name="VPS", category=self.category)
    
#     def test_get_categories_by_type(self):
#         """Тест получения категорий по типу"""
#         response = self.client.get(
#             reverse('get_categories_by_type'),
#             {'type_id': self.type_obj.id}
#         )
#         self.assertEqual(response.status_code, 200)
#         data = response.json()
#         self.assertEqual(len(data), 1)
#         self.assertEqual(data[0]['name'], 'Инфраструктура')
    
#     def test_get_subcategories_by_category(self):
#         """Тест получения подкатегорий по категории"""
#         response = self.client.get(
#             reverse('get_subcategories_by_category'),
#             {'category_id': self.category.id}
#         )
#         self.assertEqual(response.status_code, 200)
#         data = response.json()
#         self.assertEqual(len(data), 1)
#         self.assertEqual(data[0]['name'], 'VPS')


# Для запуска тестов:
# python manage.py test

# Для запуска с подробным выводом:
# python manage.py test --verbosity=2

# Для запуска конкретного теста:
# python manage.py test dds_app.tests.TransactionModelTest

# Для проверки покрытия тестами (установите coverage):
# pip install coverage
# coverage run --source='.' manage.py test
# coverage report
# coverage html  # Создаст HTML отчет в папке htmlcov/

