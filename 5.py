def simple_boyer_moore(text, pattern, case_sensitive=True):
    if not case_sensitive:
        text = text.lower()
        pattern = pattern.lower()
    
    m = len(pattern)
    n = len(text)
    
    if m == 0:
        return 0
    
    shift = {}
    for i in range(m - 1):
        shift[pattern[i]] = m - i - 1
    
    i = m - 1
    while i < n:
        k = 0
        while k < m and pattern[m - 1 - k] == text[i - k]:
            k += 1
        if k == m:
            return i - m + 1
        
        if text[i] in shift:
            i += shift[text[i]]
        else:
            i += m
    
    return -1

print("\nПоиск подстроки (Бойер-Мур):")
text = "Hello world, this is a test"
pattern = "world"
result = simple_boyer_moore(text, pattern)
print(f"Текст: {text}")
print(f"Подстрока '{pattern}' найдена с индекса: {result}")
