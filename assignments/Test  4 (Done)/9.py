txt = str(input('Enter something: '))
something = {}
for i in txt:
    if i not in something:
        something[i] = txt.replace(i, '')

print(something)