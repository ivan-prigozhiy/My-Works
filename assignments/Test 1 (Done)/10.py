def function(n = int(input('Введите количетсво чисел: '))+1):
    nums = [k+1 for k in range(n)]
    return nums, sum(nums)  # Возвращаем и список, и сумму через запятую

# При вызове распаковываем возвращенные значения в две переменные
numbers_list, total_sum = function()

# Выводим список и результат возврата (сумму)
print(f"Список: {numbers_list}\nРезультат (сумма): {total_sum}")