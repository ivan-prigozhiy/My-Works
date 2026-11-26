import random

def funfact(n, m):
    letter = 'A'
    A = [['' for i in range(m)] for j in range(n)]
    for i in range(n):
        for j in range(m):
            A[i][j] = letter
            letter=chr(ord(letter)+1)
    return A

B=funfact(3,4)

def show(A):
    for s in A:
        for c in s:
            print(c,end=' ')
        print()

print(B)
show(B)