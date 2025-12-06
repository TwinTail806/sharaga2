def check_expression(expression_func, var_count=2):
    results = []
    for a in [True, False]:
        for b in [True, False]:
            results.append(expression_func(a, b))
    
    all_true = all(results)
    all_false = not any(results)
    
    if all_true:
        return "Тавтология"
    elif all_false:
        return "Противоречие"
    else:
        return "Выполнимое"

def expr1(a, b):
    return a or not a

def expr2(a, b):
    return a and not a

def expr3(a, b):
    return a and b

print("\nПроверка выражений:")
print(f"a or not a: {check_expression(expr1)}")
print(f"a and not a: {check_expression(expr2)}")
print(f"a and b: {check_expression(expr3)}")
