nums = []

nums += [5*k+3 for k in range(1, int(input("Введите длину списка: "))+1)]

print("Исходный список:", nums)
print("В обратном порядке:", nums[::-1])