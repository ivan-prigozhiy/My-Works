alphabets = ("aeiouy", "AEIOUY", "bcdfghjklmnpqrstvwxz", "BCDFGHJKLMNPQRSTVWXZ")

text = input("Enter some text: ")

def crypto(src, step):
    new_text = []
    for ch in src:
        for alpha in alphabets:
            if ch in alpha:
                new_text.append(alpha[(alpha.index(ch)+step) % len(alpha)])
                break
        else:
            new_text.append(ch)
    return "".join(new_text)

str1 = crypto(text, 1)
print(str1)
str2 = crypto(str1, -1)
print(str2)