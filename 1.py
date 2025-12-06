def logical_and(a, b):
    return a and b

def logical_or(a, b):
    return a or b

def logical_not(a):
    return not a

def implication(a, b):
    return (not a) or b

def equivalence(a, b):
    return a == b

print("Тест логических операций:")
print(f"И: {logical_and(True, False)}")
print(f"ИЛИ: {logical_or(True, False)}")
print(f"НЕ: {logical_not(True)}")
print(f"Импликация: {implication(True, False)}")
print(f"Эквивалентность: {equivalence(True, True)}")
