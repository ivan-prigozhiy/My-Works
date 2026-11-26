# txt=str(input('Enter some text: '))
text=str('DO You like learnING PYTHON?')
#res = []
#num = ord('A')-ord('a')
#for n in text:
#   if 'A' <= n <= 'Z':
#        res.append(chr(ord(n) - num))
#    elif 'a' <= n <= 'z':
#        res.append(chr(ord(n) + num))
#    else:
#        res.append(n)
#name = ''.join(res)


out = "".join(
    chr(ord(n) ^ 32) if ('A' <= n <= 'Z' or 'a' <= n <= 'z') else n
    for n in text
)

print(out)