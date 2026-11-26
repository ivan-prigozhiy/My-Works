nums = [x+1 for x in range(int(input('Enter an integer: ')))]
nums_back = list(reversed(nums))
print(nums_back)
print(nums)

something = {x:y for x,y in zip(nums, nums_back)}
print(something)