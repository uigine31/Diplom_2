"""Генератор пользователей для тестов"""

import random
import string
import time
import allure
from data.test_data import DEFAULT_PASSWORD

class UserGenerator:
    """Класс для генерации уникальных пользователей"""
    
    @staticmethod
    @allure.step("Генерация уникального email")
    def generate_unique_email():
        """Генерирует уникальный email"""
        timestamp = int(time.time() * 1000)
        random_string = ''.join(random.choices(string.ascii_lowercase, k=8))
        return f"test_{random_string}_{timestamp}@example.com"
    
    @staticmethod
    @allure.step("Генерация уникального имени пользователя")
    def generate_unique_name():
        """Генерирует уникальное имя пользователя"""
        timestamp = int(time.time() * 1000)
        random_string = ''.join(random.choices(string.ascii_letters, k=6))
        return f"TestUser_{random_string}_{timestamp}"
    
    @staticmethod
    @allure.step("Генерация пароля")
    def generate_password():
        """Генерирует пароль"""
        return DEFAULT_PASSWORD
    
    @staticmethod
    @allure.step("Генерация данных уникального пользователя")
    def generate_unique_user_data():
        """Генерирует полные данные уникального пользователя"""
        return {
            "email": UserGenerator.generate_unique_email(),
            "password": UserGenerator.generate_password(),
            "name": UserGenerator.generate_unique_name()
        }
    
    @staticmethod
    @allure.step("Генерация данных пользователя с указанным email")
    def generate_user_data_with_custom_email(email):
        """Генерирует данные пользователя с указанным email"""
        return {
            "email": email,
            "password": UserGenerator.generate_password(),
            "name": UserGenerator.generate_unique_name()
        }