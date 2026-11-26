int1, int2 = [abs(int(x)) for x in input('Enter 2 integers: ').split(', ')]
print(int1, int2, sep=', ')
string_HEAD = set(map(int, set(str(int1))&set(str(int2))))

print(string_HEAD)