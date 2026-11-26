vowels = ['a', 'e', 'i', 'o', 'u']
user_input = input('Enter some text: ')
txt = set()
for i in user_input:
    if i in vowels:
        txt.add(i)

print(txt)