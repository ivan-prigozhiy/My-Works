text=str(input('Enter some text: '))
new_text=[]
for i in range(0, len(text)):
    new_text.append(text[i-2])

result= ''.join(new_text)
print(result)