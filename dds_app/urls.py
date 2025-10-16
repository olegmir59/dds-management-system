# -*- coding: utf-8 -*-
"""
URL-маршруты для приложения управления ДДС
"""
from django.urls import path
from . import views

urlpatterns = [
    # Главная страница и транзакции
    path('', views.transaction_list, name='transaction_list'),
    path('transaction/create/', views.transaction_create, name='transaction_create'),
    path('transaction/<int:pk>/edit/', views.transaction_edit, name='transaction_edit'),
    path('transaction/<int:pk>/delete/', views.transaction_delete, name='transaction_delete'),
    
    # AJAX эндпоинты
    path('ajax/categories/', views.get_categories_by_type, name='get_categories_by_type'),
    path('ajax/subcategories/', views.get_subcategories_by_category, name='get_subcategories_by_category'),
    path('ajax/balance/', views.get_current_balance, name='get_current_balance'),
    
    # Управление справочниками
    path('directories/', views.directories, name='directories'),
    
    # Статусы
    path('status/create/', views.status_create, name='status_create'),
    path('status/<int:pk>/edit/', views.status_edit, name='status_edit'),
    path('status/<int:pk>/delete/', views.status_delete, name='status_delete'),
    
    # Типы операций
    path('type/create/', views.type_create, name='type_create'),
    path('type/<int:pk>/edit/', views.type_edit, name='type_edit'),
    path('type/<int:pk>/delete/', views.type_delete, name='type_delete'),
    
    # Категории
    path('category/create/', views.category_create, name='category_create'),
    path('category/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('category/<int:pk>/delete/', views.category_delete, name='category_delete'),
    
    # Подкатегории
    path('subcategory/create/', views.subcategory_create, name='subcategory_create'),
    path('subcategory/<int:pk>/edit/', views.subcategory_edit, name='subcategory_edit'),
    path('subcategory/<int:pk>/delete/', views.subcategory_delete, name='subcategory_delete'),
]

