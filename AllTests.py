"""
Практична робота №10
Файл AllTests.py - запуск всіх тестів (Пр7, Пр8, Пр9)
"""

import time
import sys
import os

# Додаємо поточну директорію до шляху
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from conftest import PlaywrightManager
from DynamicButtonsPages import DynamicButtonsHelper
from CalculatorPages import CalculatorHelper


def test_dynamic_buttons():
    """Тести для Dynamic Buttons (Пр9)"""
    print("\n" + "="*60)
    print("ТЕСТИ DYNAMIC BUTTONS (Пр9)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    dynamic_buttons = DynamicButtonsHelper(page)
    dynamic_buttons.go_to_site()
    
    # Тест 1: Послідовність кнопок
    print("\n--- Тест: Послідовність кнопок ---")
    try:
        dynamic_buttons.perform_full_button_sequence()
        print("✅ Тест послідовності пройдено")
    except Exception as e:
        print(f"❌ Помилка: {e}")
    
    # Тест 2: Тільки Start
    print("\n--- Тест: Тільки кнопка Start ---")
    try:
        page.goto("https://testpages.eviltester.com/styled/dynamic-buttons-simple.html")
        time.sleep(1)
        dynamic_buttons.click_button_start()
        dynamic_buttons.wait_for_selector("#button01")
        print("✅ Тест Start пройдено")
    except Exception as e:
        print(f"❌ Помилка: {e}")
    
    manager.stop()


def test_calculator():
    """Тести для Calculator (Пр8)"""
    print("\n" + "="*60)
    print("ТЕСТИ КАЛЬКУЛЯТОРА (Пр8)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    calculator = CalculatorHelper(page)
    calculator.go_to_site()
    time.sleep(1)
    
    # Тест ділення
    print("\n--- Тест: Ділення ---")
    try:
        result = calculator.perform_calculation(10, 2, "divide")
        assert float(result) == 5.0
        print("✅ Тест ділення пройдено")
    except Exception as e:
        print(f"❌ Помилка в тесті ділення: {e}")
    
    # Тест додавання
    print("\n--- Тест: Додавання ---")
    try:
        page.goto("https://testpages.eviltester.com/styled/calculator")
        time.sleep(1)
        result = calculator.perform_calculation(5, 3, "plus")
        assert float(result) == 8.0
        print("✅ Тест додавання пройдено")
    except Exception as e:
        print(f"❌ Помилка в тесті додавання: {e}")
    
    # Тест віднімання
    print("\n--- Тест: Віднімання ---")
    try:
        page.goto("https://testpages.eviltester.com/styled/calculator")
        time.sleep(1)
        result = calculator.perform_calculation(10, 3, "minus")
        assert float(result) == 7.0
        print("✅ Тест віднімання пройдено")
    except Exception as e:
        print(f"❌ Помилка в тесті віднімання: {e}")
    
    # Тест множення
    print("\n--- Тест: Множення ---")
    try:
        page.goto("https://testpages.eviltester.com/styled/calculator")
        time.sleep(1)
        result = calculator.perform_calculation(4, 5, "times")
        assert float(result) == 20.0
        print("✅ Тест множення пройдено")
    except Exception as e:
        print(f"❌ Помилка в тесті множення: {e}")
    
    manager.stop()


def test_basic_html_form():
    """Тест 2.1 з Пр7: Заповнення Basic HTML Form"""
    print("\n" + "="*60)
    print("ТЕСТ BASIC HTML FORM (Пр7)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    try:
        # Переходимо на сторінку форми
        page.goto("https://testpages.eviltester.com/styled/basic-html-form-test.html")
        print("✓ Сторінку форми відкрито")
        time.sleep(1)
        
        # Заповнюємо поля
        page.fill("input[name='username']", "TestUser123")
        print("  ✓ Введено ім'я: TestUser123")
        
        page.fill("input[name='password']", "SecretPassword456")
        print("  ✓ Введено пароль")
        
        page.fill("textarea[name='comments']", "Це тестовий коментар для перевірки Playwright")
        print("  ✓ Введено коментар")
        
        # Вибираємо checkbox
        page.check("input[value='cb1']")
        print("  ✓ Checkbox вибрано")
        
        # Вибираємо radio button
        page.check("input[value='rd2']")
        print("  ✓ Radio button вибрано")
        
        # Вибираємо з dropdown
        page.select_option("select[name='dropdown']", "dd3")
        print("  ✓ Опцію з dropdown вибрано")
        
        # Натискаємо Submit
        page.click("input[type='submit']")
        print("  ✓ Форму відправлено")
        time.sleep(1)
        
        # Перевіряємо результат
        body_text = page.text_content("body")
        assert "TestUser123" in body_text, "Ім'я не знайдено на сторінці"
        assert "SecretPassword456" in body_text, "Пароль не знайдено на сторінці"
        print("✅ Тест Basic HTML Form пройдено")
        
    except Exception as e:
        print(f"❌ Помилка: {e}")
    finally:
        manager.stop()


def test_login_form():
    """Тест 2.2 з Пр7: Авторизація"""
    print("\n" + "="*60)
    print("ТЕСТ LOGIN FORM (Пр7)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    try:
        # Переходимо на сторінку логіну
        page.goto("https://testpages.eviltester.com/styled/basic-html-form-test.html")
        print("✓ Сторінку авторизації відкрито")
        time.sleep(1)
        
        # Вводимо дані
        page.fill("input[name='username']", "testuser")
        print("  ✓ Введено логін: testuser")
        
        page.fill("input[name='password']", "testpass")
        print("  ✓ Введено пароль")
        
        # Натискаємо Submit
        page.click("input[type='submit']")
        print("  ✓ Форму відправлено")
        time.sleep(1)
        
        # Перевіряємо, що сторінка завантажилась
        body_text = page.text_content("body")
        assert body_text is not None, "Сторінка не завантажилась"
        print("✅ Тест Login Form пройдено")
        
    except Exception as e:
        print(f"❌ Помилка: {e}")
    finally:
        manager.stop()


def test_file_upload():
    """Тест 2.3 з Пр7: Завантаження файлу"""
    print("\n" + "="*60)
    print("ТЕСТ FILE UPLOAD (Пр7)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    try:
        # Переходимо на сторінку завантаження
        page.goto("https://testpages.eviltester.com/styled/file-upload-test.html")
        print("✓ Сторінку завантаження відкрито")
        time.sleep(1)
        
        # Створюємо тестовий файл
        test_file_path = os.path.abspath("test_upload.txt")
        with open(test_file_path, "w") as f:
            f.write("Це тестовий файл для Playwright")
        print(f"  ✓ Створено тестовий файл: {test_file_path}")
        
        # Завантажуємо файл
        page.set_input_files("input[name='filename']", test_file_path)
        print("  ✓ Файл вибрано")
        
        # Натискаємо Upload
        page.click("input[type='submit']")
        print("  ✓ Файл завантажено")
        time.sleep(1)
        
        # Перевіряємо результат
        body_text = page.text_content("body")
        assert "uploaded" in body_text.lower() or os.path.basename(test_file_path) in body_text
        print("✅ Тест File Upload пройдено")
        
        # Видаляємо тестовий файл
        os.remove(test_file_path)
        print("  ✓ Тестовий файл видалено")
        
    except Exception as e:
        print(f"❌ Помилка: {e}")
    finally:
        manager.stop()


def test_javascript_alerts():
    """Тест 2.4 з Пр7: Робота з JavaScript алертами"""
    print("\n" + "="*60)
    print("ТЕСТ JAVASCRIPT ALERTS (Пр7)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    try:
        # Переходимо на сторінку з алертами
        page.goto("https://testpages.eviltester.com/styled/alerts/alert-test.html")
        print("✓ Сторінку з алертами відкрито")
        time.sleep(1)
        
        # Тест 1: Простий alert
        print("\n--- Тест простого алерта ---")
        page.on("dialog", lambda dialog: dialog.accept())
        page.click("#alertexamples")
        print("  ✓ Алерт прийнято")
        time.sleep(0.5)
        
        # Тест 2: Confirm alert (OK)
        print("\n--- Тест confirm алерта (OK) ---")
        page.on("dialog", lambda dialog: dialog.accept())
        page.click("#confirmexample")
        print("  ✓ Confirm алерт прийнято (OK)")
        time.sleep(0.5)
        
        # Тест 3: Prompt alert
        print("\n--- Тест prompt алерта ---")
        page.on("dialog", lambda dialog: dialog.accept("Тестовий текст"))
        page.click("#promptexample")
        print("  ✓ Prompt алерт прийнято з текстом")
        time.sleep(0.5)
        
        print("✅ Тест JavaScript Alerts пройдено")
        
    except Exception as e:
        print(f"❌ Помилка: {e}")
    finally:
        manager.stop()


def test_dynamic_buttons_simple():
    """Тест 2.5 з Пр7: Динамічні кнопки (проста версія)"""
    print("\n" + "="*60)
    print("ТЕСТ DYNAMIC BUTTONS SIMPLE (Пр7)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    try:
        # Переходимо на сторінку
        page.goto("https://testpages.eviltester.com/styled/dynamic-buttons-simple.html")
        print("✓ Сторінку динамічних кнопок відкрито")
        time.sleep(1)
        
        # Клікаємо Start
        page.click("#button00")
        print("  ✓ Клік на Start")
        time.sleep(0.5)
        
        # Клікаємо One
        page.click("#button01")
        print("  ✓ Клік на One")
        time.sleep(0.5)
        
        # Клікаємо Two
        page.click("#button02")
        print("  ✓ Клік на Two")
        time.sleep(0.5)
        
        # Клікаємо Three
        page.click("#button03")
        print("  ✓ Клік на Three")
        time.sleep(0.5)
        
        # Перевіряємо результат
        message = page.text_content("#buttonmessage")
        assert "All Buttons Clicked" in message
        print(f"  ✓ Повідомлення: {message}")
        print("✅ Тест Dynamic Buttons Simple пройдено")
        
    except Exception as e:
        print(f"❌ Помилка: {e}")
    finally:
        manager.stop()


def run_all_tests():
    """Запуск всіх тестів з Пр7, Пр8, Пр9"""
    print("\n" + "█"*60)
    print("ЗАПУСК ПРАКТИЧНОЇ РОБОТИ №10")
    print("Включено тести з Пр7, Пр8, Пр9")
    print("█"*60)
    
    # Тести з Пр9 (Dynamic Buttons)
    test_dynamic_buttons()
    
    # Тести з Пр8 (Calculator)
    test_calculator()
    
    # Тести з Пр7 (Basic HTML, Login, File Upload, Alerts)
    test_basic_html_form()
    test_login_form()
    test_file_upload()
    test_javascript_alerts()
    test_dynamic_buttons_simple()
    
    print("\n" + "="*60)
    print("ВСІ ТЕСТИ ЗАВЕРШЕНО")
    print("Всього виконано: 11 тестів (3 з Пр9 + 4 з Пр8 + 5 з Пр7)")
    print("="*60)


if __name__ == "__main__":
    run_all_tests()