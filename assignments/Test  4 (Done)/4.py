str1 = set(x for x in range(1, 51) if (x % 3 == 0 or x % 4 == 0) and not (x % 3 == 0 and x % 4 == 0))
print(str1)