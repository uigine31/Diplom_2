"""Фикстуры для тестов API Stellar Burgers"""

import pytest
import allure
from helpers.api_client import StellarBurgersAPI
from helpers.user_generator import UserGenerator
from data.test_data import INVALID_ORDER_DATA_WRONG_HASH, VALID_ORDER_DATA, LOGIN_DATA_STRUCTURE, VALID_INGREDIENT_IDS_STRUCTURE

@pytest.fixture
def api_client():
    """Фикстура для создания API клиента"""
    with allure.step("Создание экземпляра API клиента"):
        return StellarBurgersAPI()

@pytest.fixture
def unique_user_data():
    """Фикстура для генерации уникальных данных пользователя"""
    with allure.step("Генерация уникальных данных пользователя"):
        return UserGenerator.generate_unique_user_data()

@pytest.fixture
def registered_user(api_client, unique_user_data):
    """Фикстура для создания зарегистрированного пользователя"""
    with allure.step("Регистрация пользователя"):
        response = api_client.register_user(unique_user_data)
        assert response.status_code == 200, f"Ошибка регистрации: {response.text}"
        
        # Получаем токен из ответа
        response_data = response.json()
        if response_data.get("success") and "accessToken" in response_data:
            with allure.step("Установка токена доступа для зарегистрированного пользователя"):
                api_client.set_access_token(response_data["accessToken"])
        
        return {
            "user_data": unique_user_data,
            "api_client": api_client,
            "access_token": response_data.get("accessToken")
        }

@pytest.fixture
def authorized_user(unique_user_data):
    """Фикстура для создания авторизованного пользователя"""
    api_client = StellarBurgersAPI()
    
    with allure.step("Регистрация пользователя"):
        response = api_client.register_user(unique_user_data)
        assert response.status_code == 200, f"Ошибка регистрации: {response.text}"
    
    with allure.step("Авторизация пользователя"):
        login_data = LOGIN_DATA_STRUCTURE.copy()
        login_data["email"] = unique_user_data["email"]
        login_data["password"] = unique_user_data["password"]
        response = api_client.login_user(login_data)
        assert response.status_code == 200, f"Ошибка авторизации: {response.text}"
        
        response_data = response.json()
        if response_data.get("success") and "accessToken" in response_data:
            with allure.step("Установка токена доступа для авторизованного пользователя"):
                api_client.set_access_token(response_data["accessToken"])
        
        return {
            "user_data": unique_user_data,
            "api_client": api_client,
            "access_token": response_data.get("accessToken")
        }

@pytest.fixture
def authorized_user_with_cleanup(unique_user_data):
    """Фикстура для создания авторизованного пользователя с автоматическим удалением"""
    api_client = StellarBurgersAPI()
    
    with allure.step("Регистрация пользователя"):
        response = api_client.register_user(unique_user_data)
        assert response.status_code == 200, f"Ошибка регистрации: {response.text}"
    
    with allure.step("Авторизация пользователя"):
        login_data = LOGIN_DATA_STRUCTURE.copy()
        login_data["email"] = unique_user_data["email"]
        login_data["password"] = unique_user_data["password"]
        response = api_client.login_user(login_data)
        assert response.status_code == 200, f"Ошибка авторизации: {response.text}"
        
        response_data = response.json()
        if response_data.get("success") and "accessToken" in response_data:
            with allure.step("Установка токена доступа для пользователя"):
                api_client.set_access_token(response_data["accessToken"])
        
        # Возвращаем пользователя и функцию для очистки
        user_info = {
            "user_data": unique_user_data,
            "api_client": api_client,
            "access_token": response_data.get("accessToken")
        }
        
        yield user_info
        
        # Очистка после теста
        with allure.step("Удаление пользователя после теста"):
            try:
                api_client.delete_user()
            except Exception as e:
                # Логируем ошибку, но не прерываем тест
                print(f"Ошибка при удалении пользователя: {e}")

@pytest.fixture
def available_ingredients(api_client):
    """Фикстура для получения доступных ингредиентов"""
    with allure.step("Получение списка ингредиентов"):
        response = api_client.get_ingredients()
        assert response.status_code == 200, f"Ошибка получения ингредиентов: {response.text}"
        
        response_data = response.json()
        if response_data.get("success") and "data" in response_data:
            return response_data["data"]
        return [] 

@pytest.fixture
def valid_ingredient_ids(available_ingredients):
    """Фикстура для получения валидных id ингредиентов (минимум два)"""
    with allure.step("Получение валидных ID ингредиентов"):
        if len(available_ingredients) >= 2:
            ingredient_ids = VALID_INGREDIENT_IDS_STRUCTURE.copy()
            ingredient_ids["ingredients"] = [available_ingredients[0]["_id"], available_ingredients[1]["_id"]]
            return ingredient_ids["ingredients"]
        return VALID_ORDER_DATA["ingredients"]

@pytest.fixture
def empty_ingredient_ids():
    """Фикстура для пустого списка ингредиентов"""
    with allure.step("Создание пустого списка ингредиентов"):
        return []

@pytest.fixture
def invalid_ingredient_ids():
    """Фикстура для невалидных id ингредиентов"""
    with allure.step("Получение невалидных ID ингредиентов"):
        return INVALID_ORDER_DATA_WRONG_HASH["ingredients"]