import random
A=[random.randint(0,100) for i in range(20)]
B=[]
B.append(max(A))
B.append(A.index(max(A)))

print(B)