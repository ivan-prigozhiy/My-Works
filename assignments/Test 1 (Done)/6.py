stop = ['стоп', 'stop', 'хватит', 'харэ', 'нет', 'пока']

k = input('Введите число: ')
while k not in stop:
    k = input('Введите число: ')
    if k in stop:          # проверяем сразу
        break
    if int(k) % 3 == 0:
        print('Это число делится на 3 без остатка.')