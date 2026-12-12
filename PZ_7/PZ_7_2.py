import random

chars = "abcxyz()[]{}"
stack = []
text = "".join(random.choices(chars, k=10))
result = 0
pairs = {"(": ")", "[": "]", "{": "}"}
for pos, char in enumerate(text, start=1):
    if char in ")]}":
        stack.append(char)
    elif char in pairs:
        if not stack or stack.pop() != pairs[char]:
            result = pos
            break

if result == 0 and stack:
    result = -1

print(f"Исходная строка: {text}")
print(f"Результат: {result}")