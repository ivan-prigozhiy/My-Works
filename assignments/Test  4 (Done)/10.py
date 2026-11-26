dict_1 = {'a': 1, 'b': 2, 'c': 3}
dict_2 = {'b': 20, 'c': 3, 'd': 40}

general_dict = {x:{dict_1[x],dict_2[x]} for x in dict_1.keys()&dict_2.keys()}
print(general_dict)