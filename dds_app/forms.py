# -*- coding: utf-8 -*-
"""
Формы для работы с моделями ДДС
"""
from django import forms
from .models import Status, Type, Category, Subcategory, Transaction
from datetime import date


class TransactionForm(forms.ModelForm):
    """
    Форма для создания и редактирования транзакций
    """
    date = forms.DateField(
        label='Дата операции',
        initial=date.today,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )
    
    class Meta:
        model = Transaction
        fields = ['date', 'status', 'type', 'category', 'subcategory', 'amount', 'comment']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'type': forms.Select(attrs={'class': 'form-select', 'id': 'id_type'}),
            'category': forms.Select(attrs={'class': 'form-select', 'id': 'id_category'}),
            'subcategory': forms.Select(attrs={'class': 'form-select', 'id': 'id_subcategory'}),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0.01',
                'placeholder': 'Введите сумму в рублях'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Необязательный комментарий к операции'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Если форма создается для существующей транзакции
        if self.instance.pk:
            # Фильтруем категории по типу
            self.fields['category'].queryset = Category.objects.filter(
                type=self.instance.type
            )
            # Фильтруем подкатегории по категории
            self.fields['subcategory'].queryset = Subcategory.objects.filter(
                category=self.instance.category
            )
        else:
            # Для новой транзакции или при ошибке валидации
            # Загружаем все категории и подкатегории, чтобы AJAX мог их отфильтровать
            self.fields['category'].queryset = Category.objects.all()
            self.fields['subcategory'].queryset = Subcategory.objects.all()
    
    def clean(self):
        cleaned_data = super().clean()
        type_obj = cleaned_data.get('type')
        category = cleaned_data.get('category')
        subcategory = cleaned_data.get('subcategory')
        amount = cleaned_data.get('amount')
        
        # Проверяем, что категория соответствует типу
        if type_obj and category:
            if category.type != type_obj:
                raise forms.ValidationError(
                    f'Категория "{category.name}" не относится к типу "{type_obj.name}". '
                    f'Выберите категорию, соответствующую выбранному типу операции.'
                )
        
        # Проверяем, что подкатегория соответствует категории
        if category and subcategory:
            if subcategory.category != category:
                raise forms.ValidationError(
                    f'Подкатегория "{subcategory.name}" не относится к категории "{category.name}". '
                    f'Выберите подкатегорию, соответствующую выбранной категории.'
                )
        
        # Проверяем остаток на счете для списаний
        if type_obj and type_obj.name == 'Списание' and amount:
            from .models import Transaction
            current_balance = Transaction.get_current_balance()
            
            # Если это редактирование существующей транзакции списания
            if self.instance.pk and self.instance.type.name == 'Списание':
                # Возвращаем старую сумму к балансу
                current_balance += self.instance.amount
            
            if amount > current_balance:
                raise forms.ValidationError(
                    f'Недостаточно средств на счете! '
                    f'Текущий остаток: {current_balance:.2f} руб. '
                    f'Попытка списать: {amount:.2f} руб. '
                    f'Недостает: {amount - current_balance:.2f} руб.'
                )
        
        return cleaned_data


class TransactionFilterForm(forms.Form):
    """
    Форма для фильтрации транзакций
    """
    date_from = forms.DateField(
        label='Дата от',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )
    date_to = forms.DateField(
        label='Дата до',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )
    status = forms.ModelChoiceField(
        label='Статус',
        queryset=Status.objects.all(),
        required=False,
        empty_label='Все',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    type = forms.ModelChoiceField(
        label='Тип операции',
        queryset=Type.objects.all(),
        required=False,
        empty_label='Все',
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'filter_type'})
    )
    category = forms.ModelChoiceField(
        label='Категория',
        queryset=Category.objects.all(),
        required=False,
        empty_label='Все',
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'filter_category'})
    )
    subcategory = forms.ModelChoiceField(
        label='Подкатегория',
        queryset=Subcategory.objects.all(),
        required=False,
        empty_label='Все',
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'filter_subcategory'})
    )


class StatusForm(forms.ModelForm):
    """
    Форма для создания и редактирования статусов
    """
    class Meta:
        model = Status
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название статуса'
            })
        }


class TypeForm(forms.ModelForm):
    """
    Форма для создания и редактирования типов операций
    """
    class Meta:
        model = Type
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название типа операции'
            })
        }


class CategoryForm(forms.ModelForm):
    """
    Форма для создания и редактирования категорий
    """
    class Meta:
        model = Category
        fields = ['name', 'type']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название категории'
            }),
            'type': forms.Select(attrs={'class': 'form-select'})
        }


class SubcategoryForm(forms.ModelForm):
    """
    Форма для создания и редактирования подкатегорий
    """
    class Meta:
        model = Subcategory
        fields = ['name', 'category']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название подкатегории'
            }),
            'category': forms.Select(attrs={'class': 'form-select'})
        }

