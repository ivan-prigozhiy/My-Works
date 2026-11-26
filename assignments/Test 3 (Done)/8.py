import random

A=[random.randint(0,50) for i in range(10)]
print(A)

E=sorted(A[1::2])
O=sorted(A[::2],reverse=True)

print(E, O, sep='\n')

A=[]
k=0

while k<=4:
    A.append(E.pop(0))
    A.append(O.pop(0))
    k+=1
print(A)