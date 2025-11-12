import requests
import json

BASE_URL = "http://localhost:8000"

def test_basic_operations():
    """Тестирование базовых операций"""
    print("Testing basic operations...")
    
    # Сложение
    response = requests.post(f"{BASE_URL}/add", json={"a": 5, "b": 3})
    print(f"5 + 3 = {response.json()['result']}")
    
    # Вычитание
    response = requests.post(f"{BASE_URL}/subtract", json={"a": 10, "b": 4})
    print(f"10 - 4 = {response.json()['result']}")
    
    # Умножение
    response = requests.post(f"{BASE_URL}/multiply", json={"a": 6, "b": 7})
    print(f"6 * 7 = {response.json()['result']}")
    
    # Деление
    response = requests.post(f"{BASE_URL}/divide", json={"a": 15, "b": 3})
    print(f"15 / 3 = {response.json()['result']}")

def test_complex_expression():
    """Тестирование сложных выражений"""
    print("\nTesting complex expressions...")
    
    # Простое сложное выражение
    expression = "(26 + 3) * 4"
    response = requests.post(f"{BASE_URL}/calculate/complex", 
        json={"expression": expression})
    print(f"{expression} = {response.json()['result']}")
    
    # Более сложное выражение с переменными
    expression = "(a + b) * c + (d - e) / (f - g)"
    variables = {"a": 2, "b": 33, "c": 4, "d": 110, "e": 21, "f": 4, "g": 29}
    response = requests.post(f"{BASE_URL}/calculate/complex", 
        json={"expression": expression, "variables": variables})
    print(f"{expression} = {response.json()['result']}")

def test_step_by_step_expression():
    """Тестирование пошагового построения выражения"""
    print("\nTesting step-by-step expression building...")
    
    # Добавляем операции по одной
    requests.post(f"{BASE_URL}/expression/add_operation?a=92&op=+&b=53")
    requests.post(f"{BASE_URL}/expression/add_operation?a=80&op=*&b=15")
    
    # Просматриваем текущее выражение
    response = requests.get(f"{BASE_URL}/expression")
    print(f"Current expression: {response.json()['expression']}")
    
    # Вычисляем выражение
    response = requests.post(f"{BASE_URL}/expression/evaluate")
    print(f"Result: {response.json()['result']}")
    
    # Просматриваем текущее выражение
    response = requests.get(f"{BASE_URL}/expression")
    print(f"Current expression: {response.json()['expression']}")

if __name__ == "__main__":
    test_basic_operations()
    test_complex_expression()
    test_step_by_step_expression()