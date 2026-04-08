"""
Практична робота №10
Файл conftest.py - фікстури для pytest з Playwright
"""

import pytest
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext
import os
from datetime import datetime


class PlaywrightManager:
    """Клас для управління Playwright"""
    
    def __init__(self, headless=False):
        """
        Ініціалізація Playwright
        
        Args:
            headless: Запуск в headless режимі (без відображення вікна)
        """
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

        self.screenshot_dir = "screenshots"
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)
    
    def start(self):
        """Запуск браузера"""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            args=[
                '--ignore-certificate-errors',
                '--disable-blink-features=AutomationControlled'
            ]
        )
        self.context = self.browser.new_context(
            viewport={'width': 1280, 'height': 720},
            ignore_https_errors=True
        )
        self.page = self.context.new_page()
        return self.page
    
    def stop(self):
        """Закриття браузера"""
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
    
    def take_screenshot(self, name):
        """Робить скріншот"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.screenshot_dir}/{name}_{timestamp}.png"
        self.page.screenshot(path=filename)
        print(f"  📸 Скріншот збережено: {filename}")
        return filename


@pytest.fixture
def page():
    """
    Фікстура для ініціалізації Playwright сторінки
    """
    manager = PlaywrightManager(headless=False)
    page = manager.start()
    yield page
    manager.stop()


@pytest.fixture
def playwright_manager():
    """
    Фікстура для отримання менеджера Playwright
    """
    manager = PlaywrightManager(headless=False)
    manager.start()
    yield manager
    manager.stop()