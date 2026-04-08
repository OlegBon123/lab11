"""
Практична робота №10
Файл DynamicButtonsTests.py - тести для сторінки Dynamic Buttons (Playwright)
"""

import pytest
from DynamicButtonsPages import DynamicButtonsHelper


class TestDynamicButtons:
    """
    Клас з тестами для сторінки Dynamic Buttons
    """
    
    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Налаштування перед кожним тестом"""
        self.page = page
        self.dynamic_buttons = DynamicButtonsHelper(self.page)
        self.dynamic_buttons.go_to_site()
        print("✓ Сторінку відкрито")
        yield
        print("✓ Тест завершено")
    
    def test_all_buttons_sequence(self):
        """
        Тест: Перевірка послідовного кліку на кнопки
        """
        print("\n--- Запуск тесту: Послідовність кнопок ---")
        
        message = self.dynamic_buttons.perform_full_button_sequence()
        
        assert "All Buttons Clicked" in message
        print("✅ Тест успішно виконано!")
    
    def test_button_start_only(self):
        """
        Тест: Перевірка тільки кнопки Start
        """
        print("\n--- Запуск тесту: Тільки кнопка Start ---")
        
        self.dynamic_buttons.click_button_start()

        self.dynamic_buttons.wait_for_selector(DynamicButtonsLocator.BUTTON_ONE)
        assert self.dynamic_buttons.is_visible(DynamicButtonsLocator.BUTTON_ONE)
        print("  ✓ Кнопка One доступна")
        
        print("✅ Тест успішно виконано!")
    
    def test_all_buttons_visible_after_click(self):
        """
        Тест: Перевірка, що всі кнопки стають видимими після кліку
        """
        print("\n--- Запуск тесту: Видимість кнопок ---")
        
        self.dynamic_buttons.click_button_start()
        self.dynamic_buttons.click_button_one()
        self.dynamic_buttons.click_button_two()
        self.dynamic_buttons.click_button_three()
        
        message = self.dynamic_buttons.get_message_text()
        assert len(message) > 0, "Повідомлення порожнє"
        print(f"  ✓ Отримано повідомлення: {message}")
        
        print("✅ Тест успішно виконано!")

def run_tests():
    """Функція для запуску всіх тестів"""
    from conftest import PlaywrightManager
    
    print("\n" + "="*60)
    print("ЗАПУСК ТЕСТІВ DYNAMIC BUTTONS (Playwright)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    tests = [
        ("Послідовність кнопок", lambda: TestDynamicButtons().test_all_buttons_sequence()),
        ("Тільки кнопка Start", lambda: TestDynamicButtons().test_button_start_only()),
        ("Видимість кнопок", lambda: TestDynamicButtons().test_all_buttons_visible_after_click()),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n--- Тест: {test_name} ---")
        try:
            test_obj = TestDynamicButtons()
            test_obj.page = page
            test_obj.dynamic_buttons = DynamicButtonsHelper(page)
            test_obj.dynamic_buttons.go_to_site()

            if test_name == "Послідовність кнопок":
                test_obj.test_all_buttons_sequence()
            elif test_name == "Тільки кнопка Start":
                test_obj.test_button_start_only()
            else:
                test_obj.test_all_buttons_visible_after_click()
            
            results.append(True)
            print(f"✅ Тест '{test_name}' ПРОЙДЕНО")
        except Exception as e:
            results.append(False)
            print(f"❌ Тест '{test_name}' ПРОВАЛИВСЯ: {e}")
    
    manager.stop()

    print("\n" + "="*60)
    print("ПІДСУМОК")
    print("="*60)
    
    passed = sum(results)
    failed = len(results) - passed
    
    print(f"✅ Пройдено: {passed}/{len(tests)} тестів")
    print(f"❌ Провалено: {failed}/{len(tests)} тестів")
    
    return passed == len(tests)


if __name__ == "__main__":
    run_tests()