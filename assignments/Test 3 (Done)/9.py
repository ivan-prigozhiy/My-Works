import random

A=[random.randint(0,10) for i in range(10)]
print(A)

k=0
n=1
while n<len(A):
    A.insert(n, (A[k]+A[n]))
    k, n = k+2, n+2

print(A)