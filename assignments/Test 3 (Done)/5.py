import random
def show(A):
    for s in A:
        for c in s:
            print(c,end='  ')
        print()

def rands(m, n):
    res = [[random.randint(0, 1) for i in range(n)] for j in range(m)]
    return res

A=rands(5,5)
show(A)

user = int(input('Введите номер строки: '))
A.pop(user-1)
show(A)
user1 = int(input('Введите номер столбца: '))
for i in A:
    i.pop(user1-1)
show(A)