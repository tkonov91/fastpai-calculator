from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re
import operator

app = FastAPI(title="Calculator API")

# Временное хранилище для текущего выражения (в памяти)
current_expression = []

class OperationRequest(BaseModel):
    a: float
    b: float

class ExpressionRequest(BaseModel):
    expression: str

class ComplexExpressionRequest(BaseModel):
    expression: str
    variables: dict = {}

@app.get("/")
async def root():
    return {"message": "Calculator API is running"}

# Базовые арифметические операции
@app.post("/add")
async def add(request: OperationRequest):
    return {"result": request.a + request.b}

@app.post("/subtract")
async def subtract(request: OperationRequest):
    return {"result": request.a - request.b}

@app.post("/multiply")
async def multiply(request: OperationRequest):
    return {"result": request.a * request.b}

@app.post("/divide")
async def divide(request: OperationRequest):
    if request.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    return {"result": request.a / request.b}

# Метод для добавления операции в текущее выражение
@app.post("/expression/add_operation")
async def add_operation(a: float, op: str, b: float):
    global current_expression
    valid_ops = ['+', '-', '*', '/']
    
    if op not in valid_ops:
        raise HTTPException(status_code=400, detail="Invalid operation")
    
    if op == '/' and b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    
    operation = f"({a} {op} {b})"
    current_expression.append(operation)
    
    return {"message": "Operation added", "current_expression": get_expression_string()}

# Просмотр текущего выражения
@app.get("/expression")
async def get_expression():
    return {"expression": get_expression_string()}

# Выполнение текущего выражения
@app.post("/expression/evaluate")
async def evaluate_expression():
    global current_expression
    if not current_expression:
        raise HTTPException(status_code=400, detail="No expression to evaluate")
    
    try:
        expression_str = get_expression_string()
        result = evaluate_expression_string(expression_str)
        current_expression = []  # Очищаем выражение после вычисления
        return {"expression": expression_str, "result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error evaluating expression: {str(e)}")

# Вычисление сложных выражений из строки
@app.post("/calculate/complex")
async def calculate_complex(request: ComplexExpressionRequest):
    try:
        result = evaluate_expression_string(request.expression, request.variables)
        return {"expression": request.expression, "result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error evaluating expression: {str(e)}")

# Вспомогательные функции
def get_expression_string():
    global current_expression
    if not current_expression:
        return "No expression"
    
    # Объединяем операции с учетом приоритета
    result = current_expression[0]
    for i in range(1, len(current_expression)):
        result = f"({result} + {current_expression[i]})"  # Простое объединение через +
    
    return result

def evaluate_expression_string(expression: str, variables: dict = None):
    if variables is None:
        variables = {}
    
    # Заменяем имена переменных на их значения
    for var_name, var_value in variables.items():
        expression = expression.replace(var_name, str(var_value))
    
    try:
        # Удаляем пробелы для упрощения парсинга
        expression = expression.replace(" ", "")
        
        # Используем eval с ограниченным контекстом для простоты
        allowed_ops = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv
        }
        
        # Простая валидация выражения
        if not re.match(r'^[0-9+\-*/().\s]+$', expression.replace(" ", "")):
            raise ValueError("Invalid characters in expression")
        
        result = eval(expression, {"__builtins__": None}, allowed_ops)
        return result
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="Division by zero")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error in expression evaluation: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
