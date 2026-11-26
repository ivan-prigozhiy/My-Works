A = eval(input("Enter elements of tuple: "))
print(A)

n = int(input('Enter a number: '))
B = ()

for i in range(len(A)):
    B += (A[i],) if i%n==0 else ()

print(B)