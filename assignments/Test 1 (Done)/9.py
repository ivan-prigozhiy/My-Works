import random
from random import shuffle
nums = [0, 3, 2, 3, 4, 5, 6, 7, 8, 9]
shuffle(nums)


def function(nums):
    # set(nums) удаляет дубликаты
    # sorted(...) сортирует по возрастанию
    unique_sorted = sorted(set(nums))

    # Возвращаем предпоследний элемент (индекс 1)
    return unique_sorted[1] if len(unique_sorted) >= 2 else None


print(function(nums))