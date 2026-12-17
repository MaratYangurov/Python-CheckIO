"""
Необходимо замаскировать номера телефонов внутри строки,
оставив только последние 4 цифры каждого комера.

Все номера состоят из 11 цифр подряд.
Остальной текст изменять нельзя.

text = "Alex: 79161234567, John: 79876543210"

'"Alex: *******4567, John: *******3210'
"""

def log(text: str) -> str:
    result = ""
    digit_count = 0
    for char in text:
        if char.isdigit():
            digit_count += 1
            if digit_count <= 7:
                result = result + '*'
            else:
                result = result + char
        else:
            digit_count = 0
            result = result + char
    return result


text = "Alex: 79161234567, John: 79876543210, Bob: 79876543210"

print(log(text))