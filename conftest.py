"""Фикстуры для тестов API Stellar Burgers"""

import pytest
import allure
from helpers.api_client import StellarBurgersAPI
from helpers.user_generator import UserGenerator
from data.test_data import VALID_ORDER_DATA, INVALID_ORDER_DATA_WRONG_HASH

@pytest.fixture
@allure.step("Создание API клиента")
def api_client():
    """Фикстура для создания API клиента"""
    return StellarBurgersAPI()

@pytest.fixture
@allure.step("Генерация уникальных данных пользователя")
def unique_user_data():
    """Фикстура для генерации уникальных данных пользователя"""
    return UserGenerator.generate_unique_user_data()

@pytest.fixture
@allure.step("Регистрация зарегистрированного пользователя")
def registered_user(api_client, unique_user_data):
    """Фикстура для создания зарегистрированного пользователя"""
    with allure.step("Регистрация пользователя"):
        response = api_client.register_user(unique_user_data)
        assert response.status_code == 200, f"Ошибка регистрации: {response.text}"
        
        # Получаем токен из ответа
        response_data = response.json()
        if response_data.get("success") and "accessToken" in response_data:
            api_client.set_access_token(response_data["accessToken"])
        
        return {
            "user_data": unique_user_data,
            "api_client": api_client,
            "access_token": response_data.get("accessToken")
        }

@pytest.fixture
@allure.step("Создание авторизованного пользователя")
def authorized_user(unique_user_data):
    """Фикстура для создания авторизованного пользователя"""
    api_client = StellarBurgersAPI()
    
    with allure.step("Регистрация пользователя"):
        response = api_client.register_user(unique_user_data)
        assert response.status_code == 200, f"Ошибка регистрации: {response.text}"
    
    with allure.step("Авторизация пользователя"):
        login_data = {
            "email": unique_user_data["email"],
            "password": unique_user_data["password"]
        }
        response = api_client.login_user(login_data)
        assert response.status_code == 200, f"Ошибка авторизации: {response.text}"
        
        response_data = response.json()
        if response_data.get("success") and "accessToken" in response_data:
            api_client.set_access_token(response_data["accessToken"])
        
        return {
            "user_data": unique_user_data,
            "api_client": api_client,
            "access_token": response_data.get("accessToken")
        }

@pytest.fixture
@allure.step("Получение доступных ингредиентов")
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
@allure.step("Получение валидных ID ингредиентов")
def valid_ingredient_ids(available_ingredients):
    """Фикстура для получения валидных id ингредиентов (минимум два)"""
    if len(available_ingredients) >= 2:
        return [available_ingredients[0]["_id"], available_ingredients[1]["_id"]]
    # Если ингредиентов меньше двух, возвращаем тестовые данные
    return VALID_ORDER_DATA["ingredients"]

@pytest.fixture
@allure.step("Создание пустого списка ингредиентов")
def empty_ingredient_ids():
    """Фикстура для пустого списка ингредиентов"""
    return []

@pytest.fixture
@allure.step("Создание списка невалидных ID ингредиентов")
def invalid_ingredient_ids():
    """Фикстура для невалидных id ингредиентов"""
    return INVALID_ORDER_DATA_WRONG_HASH["ingredients"]