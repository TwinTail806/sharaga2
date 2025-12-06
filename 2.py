def truth_table(expression_func, var_count=2):
    print("A\tB\tРезультат")
    print("-" * 20)
    for a in [True, False]:
        for b in [True, False]:
            result = expression_func(a, b)
            print(f"{a}\t{b}\t{result}")

def example_expression(a, b):
    return (a and b) or (not a)

print("\nТаблица истинности для (A и B) или (не A):")
truth_table(example_expression)
