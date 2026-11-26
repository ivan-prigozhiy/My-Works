text = input('Enter some text: ')
result = ' '.join(text.split()[::-1])
print(result)