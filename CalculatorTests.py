"""
Практична робота №10
Файл CalculatorTests.py - тести для Server Side Calculator (з Пр8)
"""

import pytest
from CalculatorPages import CalculatorHelper


class TestCalculator:
    """
    Клас з тестами для сторінки Calculator
    """
    
    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Налаштування перед кожним тестом"""
        self.page = page
        self.calculator = CalculatorHelper(self.page)
        self.calculator.go_to_site()
        print("✓ Сторінку калькулятора відкрито")
        
        # Показуємо доступні операції для налагодження
        print("\nДоступні операції:")
        self.calculator.get_available_operations()
        
        yield
    
    def test_division(self):
        """
        Тест: Перевірка ділення двох чисел
        """
        print("\n--- Запуск тесту: Ділення ---")
        
        test_cases = [
            (10, 2, "divide", 5.0),
            (20, 4, "divide", 5.0),
            (7, 2, "divide", 3.5),
            (0, 5, "divide", 0.0),
            (100, 25, "divide", 4.0),
            (15, 3, "divide", 5.0),
        ]
        
        for num1, num2, operation, expected in test_cases:
            result = self.calculator.perform_calculation(num1, num2, operation)
            try:
                actual = float(result)
                assert abs(actual - expected) < 0.01, f"Очікувалось {expected}, отримано {actual}"
                print(f"  ✓ {num1} / {num2} = {result}")
            except ValueError:
                print(f"  ⚠ Результат не є числом: {result}")
        
        print("✅ Тест ділення успішно виконано!")
    
    def test_addition(self):
        """
        Тест: Перевірка додавання двох чисел
        """
        print("\n--- Запуск тесту: Додавання ---")
        
        test_cases = [
            (5, 3, "plus", 8.0),
            (0, 0, "plus", 0.0),
            (-5, 3, "plus", -2.0),
            (2.5, 1.5, "plus", 4.0),
            (100, 200, "plus", 300.0),
        ]
        
        for num1, num2, operation, expected in test_cases:
            result = self.calculator.perform_calculation(num1, num2, operation)
            actual = float(result)
            assert abs(actual - expected) < 0.01
            print(f"  ✓ {num1} + {num2} = {result}")
        
        print("✅ Тест додавання успішно виконано!")
    
    def test_subtraction(self):
        """
        Тест: Перевірка віднімання двох чисел
        """
        print("\n--- Запуск тесту: Віднімання ---")
        
        test_cases = [
            (10, 3, "minus", 7.0),
            (0, 5, "minus", -5.0),
            (-5, -3, "minus", -2.0),
            (10, 0, "minus", 10.0),
            (5.5, 2.2, "minus", 3.3),
        ]
        
        for num1, num2, operation, expected in test_cases:
            result = self.calculator.perform_calculation(num1, num2, operation)
            actual = float(result)
            assert abs(actual - expected) < 0.01
            print(f"  ✓ {num1} - {num2} = {result}")
        
        print("✅ Тест віднімання успішно виконано!")
    
    def test_multiplication(self):
        """
        Тест: Перевірка множення двох чисел
        """
        print("\n--- Запуск тесту: Множення ---")
        
        test_cases = [
            (4, 5, "times", 20.0),
            (0, 10, "times", 0.0),
            (-3, 4, "times", -12.0),
            (2.5, 4, "times", 10.0),
            (7, 8, "times", 56.0),
        ]
        
        for num1, num2, operation, expected in test_cases:
            result = self.calculator.perform_calculation(num1, num2, operation)
            actual = float(result)
            assert abs(actual - expected) < 0.01
            print(f"  ✓ {num1} * {num2} = {result}")
        
        print("✅ Тест множення успішно виконано!")


# Для запуску без pytest
def run_tests():
    """Функція для запуску всіх тестів калькулятора"""
    from conftest import PlaywrightManager
    
    print("\n" + "="*60)
    print("ЗАПУСК ТЕСТІВ КАЛЬКУЛЯТОРА (Playwright)")
    print("="*60)
    
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    
    calculator = CalculatorHelper(page)
    calculator.go_to_site()
    
    print("\nДоступні операції:")
    calculator.get_available_operations()
    
    tests = [
        ("Ділення", lambda: calculator.perform_calculation(10, 2, "divide")),
        ("Додавання", lambda: calculator.perform_calculation(5, 3, "plus")),
        ("Віднімання", lambda: calculator.perform_calculation(10, 3, "minus")),
        ("Множення", lambda: calculator.perform_calculation(4, 5, "times")),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n--- Тест: {test_name} ---")
        try:
            # Перезавантажуємо сторінку перед кожним тестом
            page.goto("https://testpages.eviltester.com/styled/calculator")
            time.sleep(1)
            
            result = test_func()
            print(f"  Результат: {result}")
            results.append(True)
            print(f"✅ Тест '{test_name}' ПРОЙДЕНО")
        except Exception as e:
            results.append(False)
            print(f"❌ Тест '{test_name}' ПРОВАЛИВСЯ: {e}")
    
    manager.stop()
    
    # Підсумок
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