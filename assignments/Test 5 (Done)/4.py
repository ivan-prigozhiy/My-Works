text = input("Enter some text: ")
chars = list(text)

for i in range(0, len(chars) - 2, 3):
    chars[i], chars[i + 2] = chars[i + 2], chars[i]

res = "".join(chars)
print(res)