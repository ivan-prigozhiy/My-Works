txt = input('Enter some text: ')
nums = {x: txt.count(x) for x in set(txt)}
print(nums)