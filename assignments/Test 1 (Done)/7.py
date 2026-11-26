n = int(input('Введите число: '))
if n < 0:
    print('Вы ввели отрицательное число!')
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print(factorial)