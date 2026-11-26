#text = str(input('Enter some text: '))
#words = text.split()
#words.pop([len(x) for x in words].index(max([len(x) for x in words])))
#words.pop([len(x) for x in words].index(min([len(x) for x in words])))
#
#result = ' '.join(words)
#
#print(result)

text = input('Enter some text: ')
words = text.split()

words.remove(max(words, key=len))
words.remove(min(words, key=len))

result = ' '.join(words)
print(result)
