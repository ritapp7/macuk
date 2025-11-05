from django.shortcuts import render

def calculator(request, operation, a, b):
    if operation == 'sum':
        result = a + b
        symbol = '+'
    elif operation == 'sub':
        result = a - b
        symbol = '-'
    elif operation == 'mul':
        result = a * b
        symbol = '*'
    elif operation == 'div':
        if b == 0:
            result = "Ошибка: деление на ноль"
        else:
            result = a / b
        symbol = '/'
    else:
        result = "Неизвестная операция"
        symbol = '?'
    
    return render(request, 'calculator.html', {
        'a': a,
        'b': b,
        'result': result,
        'symbol': symbol,
        'operation': operation
    })