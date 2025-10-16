# -*- coding: utf-8 -*-
"""
Представления (views) для приложения управления ДДС
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Sum
from .models import Status, Type, Category, Subcategory, Transaction
from .forms import (
    TransactionForm, TransactionFilterForm, StatusForm,
    TypeForm, CategoryForm, SubcategoryForm
)


# ==================== Главная страница и транзакции ====================

def transaction_list(request):
    """
    Главная страница - список всех транзакций с фильтрацией
    """
    transactions = Transaction.objects.all().select_related(
        'status', 'type', 'category', 'subcategory'
    )
    
    # Применяем фильтры
    filter_form = TransactionFilterForm(request.GET)
    
    if filter_form.is_valid():
        date_from = filter_form.cleaned_data.get('date_from')
        date_to = filter_form.cleaned_data.get('date_to')
        status = filter_form.cleaned_data.get('status')
        type_obj = filter_form.cleaned_data.get('type')
        category = filter_form.cleaned_data.get('category')
        subcategory = filter_form.cleaned_data.get('subcategory')
        
        if date_from:
            transactions = transactions.filter(date__gte=date_from)
        if date_to:
            transactions = transactions.filter(date__lte=date_to)
        if status:
            transactions = transactions.filter(status=status)
        if type_obj:
            transactions = transactions.filter(type=type_obj)
        if category:
            transactions = transactions.filter(category=category)
        if subcategory:
            transactions = transactions.filter(subcategory=subcategory)
    
    # Подсчет итоговой суммы с учетом типов операций
    # Используем метод get_signed_amount() для правильного подсчета
    total_amount = sum(transaction.get_signed_amount() for transaction in transactions)
    
    # Получаем текущий остаток на счете
    current_balance = Transaction.get_current_balance()
    
    context = {
        'transactions': transactions,
        'filter_form': filter_form,
        'total_amount': total_amount,
        'current_balance': current_balance,
    }
    return render(request, 'dds_app/transaction_list.html', context)


def transaction_create(request):
    """
    Создание новой транзакции
    """
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Транзакция успешно создана!')
            return redirect('transaction_list')
    else:
        form = TransactionForm()
    
    context = {'form': form, 'title': 'Создание транзакции'}
    return render(request, 'dds_app/transaction_form.html', context)


def transaction_edit(request, pk):
    """
    Редактирование существующей транзакции
    """
    transaction = get_object_or_404(Transaction, pk=pk)
    
    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            messages.success(request, 'Транзакция успешно обновлена!')
            return redirect('transaction_list')
    else:
        form = TransactionForm(instance=transaction)
    
    context = {'form': form, 'title': 'Редактирование транзакции', 'transaction': transaction}
    return render(request, 'dds_app/transaction_form.html', context)


def transaction_delete(request, pk):
    """
    Удаление транзакции
    """
    transaction = get_object_or_404(Transaction, pk=pk)
    
    if request.method == 'POST':
        transaction.delete()
        messages.success(request, 'Транзакция успешно удалена!')
        return redirect('transaction_list')
    
    context = {'transaction': transaction}
    return render(request, 'dds_app/transaction_confirm_delete.html', context)


# ==================== AJAX эндпоинты для фильтрации ====================

def get_categories_by_type(request):
    """
    AJAX: Получение категорий по выбранному типу
    """
    type_id = request.GET.get('type_id')
    categories = Category.objects.filter(type_id=type_id).values('id', 'name')
    return JsonResponse(list(categories), safe=False)


def get_subcategories_by_category(request):
    """
    AJAX: Получение подкатегорий по выбранной категории
    """
    category_id = request.GET.get('category_id')
    subcategories = Subcategory.objects.filter(category_id=category_id).values('id', 'name')
    return JsonResponse(list(subcategories), safe=False)


def get_current_balance(request):
    """
    AJAX: Получение текущего остатка на счете
    """
    current_balance = Transaction.get_current_balance()
    return JsonResponse({'balance': float(current_balance)})


# ==================== Управление справочниками ====================

def directories(request):
    """
    Страница управления справочниками
    """
    statuses = Status.objects.all()
    types = Type.objects.all()
    categories = Category.objects.all().select_related('type')
    subcategories = Subcategory.objects.all().select_related('category')
    
    context = {
        'statuses': statuses,
        'types': types,
        'categories': categories,
        'subcategories': subcategories,
    }
    return render(request, 'dds_app/directories.html', context)


# ==================== CRUD для статусов ====================

def status_create(request):
    """Создание статуса"""
    if request.method == 'POST':
        form = StatusForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статус успешно создан!')
            return redirect('directories')
    else:
        form = StatusForm()
    
    context = {'form': form, 'title': 'Создание статуса', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def status_edit(request, pk):
    """Редактирование статуса"""
    status = get_object_or_404(Status, pk=pk)
    
    if request.method == 'POST':
        form = StatusForm(request.POST, instance=status)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статус успешно обновлен!')
            return redirect('directories')
    else:
        form = StatusForm(instance=status)
    
    context = {'form': form, 'title': 'Редактирование статуса', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def status_delete(request, pk):
    """Удаление статуса"""
    status = get_object_or_404(Status, pk=pk)
    
    if request.method == 'POST':
        try:
            status.delete()
            messages.success(request, 'Статус успешно удален!')
        except Exception as e:
            messages.error(request, f'Невозможно удалить статус: {str(e)}')
        return redirect('directories')
    
    context = {'object': status, 'object_type': 'статус', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_confirm_delete.html', context)


# ==================== CRUD для типов ====================

def type_create(request):
    """Создание типа операции"""
    if request.method == 'POST':
        form = TypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Тип операции успешно создан!')
            return redirect('directories')
    else:
        form = TypeForm()
    
    context = {'form': form, 'title': 'Создание типа операции', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def type_edit(request, pk):
    """Редактирование типа операции"""
    type_obj = get_object_or_404(Type, pk=pk)
    
    if request.method == 'POST':
        form = TypeForm(request.POST, instance=type_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Тип операции успешно обновлен!')
            return redirect('directories')
    else:
        form = TypeForm(instance=type_obj)
    
    context = {'form': form, 'title': 'Редактирование типа операции', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def type_delete(request, pk):
    """Удаление типа операции"""
    type_obj = get_object_or_404(Type, pk=pk)
    
    if request.method == 'POST':
        try:
            type_obj.delete()
            messages.success(request, 'Тип операции успешно удален!')
        except Exception as e:
            messages.error(request, f'Невозможно удалить тип операции: {str(e)}')
        return redirect('directories')
    
    context = {'object': type_obj, 'object_type': 'тип операции', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_confirm_delete.html', context)


# ==================== CRUD для категорий ====================

def category_create(request):
    """Создание категории"""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Категория успешно создана!')
            return redirect('directories')
    else:
        form = CategoryForm()
    
    context = {'form': form, 'title': 'Создание категории', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def category_edit(request, pk):
    """Редактирование категории"""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Категория успешно обновлена!')
            return redirect('directories')
    else:
        form = CategoryForm(instance=category)
    
    context = {'form': form, 'title': 'Редактирование категории', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def category_delete(request, pk):
    """Удаление категории"""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        try:
            category.delete()
            messages.success(request, 'Категория успешно удалена!')
        except Exception as e:
            messages.error(request, f'Невозможно удалить категорию: {str(e)}')
        return redirect('directories')
    
    context = {'object': category, 'object_type': 'категория', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_confirm_delete.html', context)


# ==================== CRUD для подкатегорий ====================

def subcategory_create(request):
    """Создание подкатегории"""
    if request.method == 'POST':
        form = SubcategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Подкатегория успешно создана!')
            return redirect('directories')
    else:
        form = SubcategoryForm()
    
    context = {'form': form, 'title': 'Создание подкатегории', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def subcategory_edit(request, pk):
    """Редактирование подкатегории"""
    subcategory = get_object_or_404(Subcategory, pk=pk)
    
    if request.method == 'POST':
        form = SubcategoryForm(request.POST, instance=subcategory)
        if form.is_valid():
            form.save()
            messages.success(request, 'Подкатегория успешно обновлена!')
            return redirect('directories')
    else:
        form = SubcategoryForm(instance=subcategory)
    
    context = {'form': form, 'title': 'Редактирование подкатегории', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_form.html', context)


def subcategory_delete(request, pk):
    """Удаление подкатегории"""
    subcategory = get_object_or_404(Subcategory, pk=pk)
    
    if request.method == 'POST':
        try:
            subcategory.delete()
            messages.success(request, 'Подкатегория успешно удалена!')
        except Exception as e:
            messages.error(request, f'Невозможно удалить подкатегорию: {str(e)}')
        return redirect('directories')
    
    context = {'object': subcategory, 'object_type': 'подкатегория', 'back_url': 'directories'}
    return render(request, 'dds_app/directory_confirm_delete.html', context)

