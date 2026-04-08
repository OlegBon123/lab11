"""
Практична робота №10
Файл CalculatorPages.py - локатори та helper для Server Side Calculator (Playwright)
"""

from BaseApp import BasePage
import time


class CalculatorLocator:
    """
    Клас з локаторами для сторінки Server Side Calculator
    """
    
    # Поле для першого числа
    NUMBER1 = "#number1"
    
    # Поле для другого числа
    NUMBER2 = "#number2"
    
    # Вибір операції
    FUNCTION = "#function"
    
    # Кнопка обчислення
    CALCULATE = "#calculate"
    
    # Результат
    ANSWER = "#answer"


class CalculatorHelper(BasePage):
    """
    Клас з функціями для взаємодії зі сторінкою Calculator
    """
    
    def __init__(self, page):
        """Ініціалізація helper для сторінки Calculator"""
        url = "https://testpages.eviltester.com/styled/calculator"
        super().__init__(page, url)
    
    def enter_number1(self, value):
        """Введення першого числа"""
        self.fill_input(CalculatorLocator.NUMBER1, str(value))
        print(f"  ✓ Введено перше число: {value}")
    
    def enter_number2(self, value):
        """Введення другого числа"""
        self.fill_input(CalculatorLocator.NUMBER2, str(value))
        print(f"  ✓ Введено друге число: {value}")
    
    def select_operation(self, operation):
        """
        Вибір операції за допомогою select_option
        Операції: plus, minus, times, divide
        """
        # Використовуємо стандартний метод select_option
        self.page.select_option(CalculatorLocator.FUNCTION, operation.lower())
        print(f"  ✓ Вибрано операцію: {operation}")
        time.sleep(0.5)
    
    def click_calculate(self):
        """Натискання кнопки обчислення"""
        self.click_element(CalculatorLocator.CALCULATE)
        print("  ✓ Натиснуто кнопку обчислення")
        time.sleep(1.5)
    
    def get_answer(self):
        """Отримання результату обчислення"""
        self.wait_for_selector(CalculatorLocator.ANSWER)
        answer_text = self.get_text(CalculatorLocator.ANSWER)
        print(f"  ✓ Результат: {answer_text}")
        return answer_text
    
    def perform_calculation(self, num1, num2, operation):
        """Виконує повний цикл обчислення"""
        self.enter_number1(num1)
        self.enter_number2(num2)
        self.select_operation(operation)
        self.click_calculate()
        return self.get_answer()