"""
Практична робота №10
Файл BaseApp.py - базовий клас з основними методами для Playwright
"""

from playwright.sync_api import Page, expect
import time


class BasePage:
    """Базовий клас для всіх сторінок"""
    
    def __init__(self, page: Page, base_url: str):
        """
        Ініціалізація базової сторінки
        
        Args:
            page: Playwright Page object
            base_url: Базовий URL сайту
        """
        self.page = page
        self.base_url = base_url
    
    def go_to_site(self):
        """
        Перехід на сайт
        """
        self.page.goto(self.base_url)
        print(f"✓ Перехід на сайт: {self.base_url}")
        time.sleep(1)
    
    def find_element(self, selector: str, timeout=10000):
        """
        Пошук елемента з очікуванням
        
        Args:
            selector: CSS селектор або XPath
            timeout: час очікування в мілісекундах
            
        Returns:
            Locator: знайдений елемент
        """
        return self.page.locator(selector).first
    
    def find_elements(self, selector: str):
        """
        Пошук декількох елементів
        
        Args:
            selector: CSS селектор або XPath
            
        Returns:
            Locator: всі знайдені елементи
        """
        return self.page.locator(selector)
    
    def click_element(self, selector: str, timeout=10000):
        """
        Клік на елемент з очікуванням
        
        Args:
            selector: CSS селектор або XPath
            timeout: час очікування в мілісекундах
        """
        self.page.locator(selector).first.click(timeout=timeout)
    
    def fill_input(self, selector: str, text: str):
        """
        Заповнення поля введення
        
        Args:
            selector: CSS селектор або XPath
            text: текст для введення
        """
        self.page.locator(selector).first.clear()
        self.page.locator(selector).first.fill(text)
    
    def get_text(self, selector: str):
        """
        Отримання тексту елемента
        
        Args:
            selector: CSS селектор або XPath
            
        Returns:
            str: текст елемента
        """
        return self.page.locator(selector).first.text_content()
    
    def wait_for_selector(self, selector: str, timeout=10000):
        """
        Очікування появи елемента
        
        Args:
            selector: CSS селектор або XPath
            timeout: час очікування в мілісекундах
        """
        self.page.wait_for_selector(selector, timeout=timeout)
    
    def select_option(self, selector: str, value: str):
        """
        Вибір опції з випадаючого списку
        
        Args:
            selector: CSS селектор або XPath
            value: значення опції
        """
        self.page.select_option(selector, value)
    
    def is_visible(self, selector: str):
        """
        Перевірка, чи видимий елемент
        
        Args:
            selector: CSS селектор або XPath
            
        Returns:
            bool: True якщо елемент видимий
        """
        return self.page.locator(selector).first.is_visible()