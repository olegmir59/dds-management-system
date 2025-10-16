# -*- coding: utf-8 -*-
"""
Скрипт для проверки правильности работы с кириллицей
"""
import sys
import locale

def main():
    print("=" * 60)
    print("ТЕСТ КОДИРОВКИ КИРИЛЛИЦЫ")
    print("=" * 60)
    print()
    
    # Тестовые строки с кириллицей
    test_strings = [
        "Привет, мир!",
        "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ",
        "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
        "Специальные символы: №, ₽, €",
        "Тестовая строка: ёжик съел пирожок",
    ]
    
    print("1. Тестовые строки с кириллицей:")
    print("-" * 60)
    for i, s in enumerate(test_strings, 1):
        print(f"   {i}. {s}")
    print()
    
    # Информация о кодировке
    print("2. Информация о кодировке системы:")
    print("-" * 60)
    print(f"   Кодировка по умолчанию: {sys.getdefaultencoding()}")
    print(f"   Кодировка вывода (stdout): {sys.stdout.encoding}")
    print(f"   Кодировка файловой системы: {sys.getfilesystemencoding()}")
    print(f"   Локаль системы: {locale.getpreferredencoding()}")
    print()
    
    # Проверка переменных окружения
    print("3. Переменные окружения:")
    print("-" * 60)
    import os
    env_vars = ['PYTHONIOENCODING', 'PYTHONUTF8', 'LANG']
    for var in env_vars:
        value = os.environ.get(var, 'не установлена')
        print(f"   {var}: {value}")
    print()
    
    # Проверка Django
    try:
        import django
        print("4. Django настройки:")
        print("-" * 60)
        print(f"   Версия Django: {django.get_version()}")
        
        # Попытка загрузить настройки Django
        try:
            import os
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dds_project.settings')
            django.setup()
            
            from django.conf import settings
            print(f"   LANGUAGE_CODE: {settings.LANGUAGE_CODE}")
            print(f"   TIME_ZONE: {settings.TIME_ZONE}")
            print(f"   USE_I18N: {settings.USE_I18N}")
            
            # Проверка моделей
            from dds_app.models import Status, Type
            print()
            print("5. Проверка данных из базы:")
            print("-" * 60)
            
            statuses = Status.objects.all()[:3]
            if statuses:
                print("   Статусы из базы данных:")
                for status in statuses:
                    print(f"     - {status.name}")
            else:
                print("   ⚠ База данных пуста. Запустите: python manage.py loaddata initial_data.json")
            
        except Exception as e:
            print(f"   ⚠ Не удалось загрузить настройки Django: {e}")
    except ImportError:
        print("4. Django не установлен")
    
    print()
    print("=" * 60)
    print("РЕЗУЛЬТАТ ТЕСТА:")
    print("=" * 60)
    
    # Проверка результатов
    issues = []
    
    if sys.getdefaultencoding() != 'utf-8':
        issues.append("⚠ Кодировка по умолчанию не UTF-8")
    
    if sys.stdout.encoding and 'utf' not in sys.stdout.encoding.lower():
        issues.append("⚠ Кодировка вывода не UTF-8")
    
    if issues:
        print("НАЙДЕНЫ ПРОБЛЕМЫ:")
        for issue in issues:
            print(f"  {issue}")
        print()
        print("РЕКОМЕНДАЦИИ:")
        print("  1. Используйте run.bat для запуска сервера (Windows)")
        print("  2. Убедитесь, что файлы сохранены в кодировке UTF-8")
        print("  3. Смените кодировку консоли: chcp 65001")
        print("  4. Установите переменные окружения:")
        print("     set PYTHONIOENCODING=utf-8")
        print("     set PYTHONUTF8=1")
    else:
        print("✓ ВСЁ В ПОРЯДКЕ!")
        print("  Кодировка настроена правильно.")
        print("  Если вы всё ещё видите проблемы, см. файл ENCODING_FIX.md")
    
    print("=" * 60)

if __name__ == '__main__':
    main()

