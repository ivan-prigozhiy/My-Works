import random

value = [0, 100]
x = int(input('Enter a number from 1 to 100: '))
for attemps in range(999):
    n = (value[1]-value[0])
    b = n//2+value[0]
    if input(f'Is your number bigger than {b}? (y/n)\n').strip().lower() == 'y':
        value[0]=b
    else:
        value[1]=b
    if value[1]-value[0]==1:
        print(value[1])
        break