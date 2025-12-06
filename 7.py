def quine_mccluskey(minterms, variables):
    binary_terms = []
    for m in minterms:
        binary = format(m, f'0{len(variables)}b')
        binary_terms.append(binary)
    
    groups = {}
    for term in binary_terms:
        ones = term.count('1')
        if ones not in groups:
            groups[ones] = []
        groups[ones].append(term)
    
    print("Группировка минтермов:")
    for ones in sorted(groups.keys()):
        print(f"{ones} единиц: {groups[ones]}")
    
    simplified = []
    for term in binary_terms:
        expr = []
        for i, var in enumerate(variables):
            if term[i] == '1':
                expr.append(var)
            elif term[i] == '0':
                expr.append(f"не {var}")
        simplified.append(" и ".join(expr))
    
    result = " или ".join(simplified)
    return result

minterms = [0, 1, 2, 5]
variables = ['A', 'B', 'C']
print(f"\nМинимизация функции (минтермы {minterms}):")
simplified_expr = quine_mccluskey(minterms, variables)
print(f"Упрощённое выражение: {simplified_expr}")
