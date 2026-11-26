t0, t1 = input('Enter some text: '), input('Enter another text: ')
m = max(len(t0), len(t1))

res = "".join(a + b for a, b in zip(t0.ljust(m, "*"), t1.ljust(m, "*")))
print(res)