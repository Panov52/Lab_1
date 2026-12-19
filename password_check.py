password = input("Введите пароль для проверки: ")

score = 0
if len(password) >= 8:
    score += 1
if any(ch.isdigit() for ch in password):
    score += 1
if any(ch.isupper() for ch in password):
    score += 1
if any(ch in "!@#$%^&*()-_=+" for ch in password):
    score += 1

print("Длина пароля:", len(password))
print("Оценка надёжности (0-4):", score)

if score == 4:
    print("Пароль надёжный")
elif score >= 2:
    print("Пароль средний")
else:
    print("Пароль слабый")
