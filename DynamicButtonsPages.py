"""
Практична робота №10
Файл DynamicButtonsPages.py - локатори та helper для сторінки Dynamic Buttons (Playwright)
"""

from BaseApp import BasePage
import time


class DynamicButtonsLocator:
    """
    Клас з локаторами для сторінки Dynamic Buttons
    """
    
    # Кнопка Start
    BUTTON_START = "#button00"
    
    # Кнопка One
    BUTTON_ONE = "#button01"
    
    # Кнопка Two
    BUTTON_TWO = "#button02"
    
    # Кнопка Three
    BUTTON_THREE = "#button03"
    
    # Текст "All Buttons Clicked"
    MESSAGE = "#buttonmessage"


class DynamicButtonsHelper(BasePage):
    """
    Клас з функціями для взаємодії зі сторінкою Dynamic Buttons
    """
    
    def __init__(self, page):
        """Ініціалізація helper для сторінки Dynamic Buttons"""
        url = "https://testpages.eviltester.com/styled/dynamic-buttons-simple.html"
        super().__init__(page, url)
    
    def click_button_start(self):
        """
        Клік на кнопку Start
        """
        self.click_element(DynamicButtonsLocator.BUTTON_START)
        print("  ✓ Клік на кнопку Start")
        time.sleep(0.5)
    
    def click_button_one(self):
        """
        Клік на кнопку One
        """
        self.click_element(DynamicButtonsLocator.BUTTON_ONE)
        print("  ✓ Клік на кнопку One")
        time.sleep(0.5)
    
    def click_button_two(self):
        """
        Клік на кнопку Two
        """
        self.click_element(DynamicButtonsLocator.BUTTON_TWO)
        print("  ✓ Клік на кнопку Two")
        time.sleep(0.5)
    
    def click_button_three(self):
        """
        Клік на кнопку Three
        """
        self.click_element(DynamicButtonsLocator.BUTTON_THREE)
        print("  ✓ Клік на кнопку Three")
        time.sleep(0.5)
    
    def get_message_text(self):
        """
        Отримує текст повідомлення після кліку на всі кнопки
        """
        try:
            self.wait_for_selector(DynamicButtonsLocator.MESSAGE)
            return self.get_text(DynamicButtonsLocator.MESSAGE)
        except:
            return ""
    
    def wait_for_button(self, selector):
        """
        Очікує появи кнопки
        """
        self.wait_for_selector(selector)
    
    def is_button_visible(self, selector):
        """
        Перевіряє, чи видима кнопка
        """
        return self.is_visible(selector)
    
    def check_all_buttons_clicked(self):
        """
        Перевіряє, чи з'явився текст "All Buttons Clicked"
        """
        self.wait_for_selector(DynamicButtonsLocator.MESSAGE)
        message = self.get_text(DynamicButtonsLocator.MESSAGE)
        print(f"  ✓ Повідомлення: {message}")
        assert "All Buttons Clicked" in message, f"Очікувалося 'All Buttons Clicked', отримано '{message}'"
        return message
    
    def perform_full_button_sequence(self):
        """
        Виконує повну послідовність кліків на кнопки
        """
        self.click_button_start()
        self.click_button_one()
        self.click_button_two()
        self.click_button_three()
        return self.check_all_buttons_clicked()