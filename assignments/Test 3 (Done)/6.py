import random

A=[random.randint(0,100) for _ in range(10)]
print(A)

for i in range(len(A)-1):
    n=A[i]
    k=A[i+1]
    if n>k:
        A[i],A[i+1]=A[i+1],A[i]
print(A)

if A.index(max(A))==len(A)-1:
    print(True)