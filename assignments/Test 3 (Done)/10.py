import random
k=0
A=[]
B = random.sample('abcdefg', 7)
C = random.sample(range(1,len(B)+1), 7)
print(B, C,sep='\n')

while k<=len(B)+len(C):
    A.append(B.pop(0))
    A.append(C.pop(0))
    k+=1
print(A)
print(''.join(map(str, A)))

