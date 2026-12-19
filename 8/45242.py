import itertools

comb = itertools.product("АБРТЫ",repeat=5)
a = 0
for i in comb:
    a = a + 1
    i = "".join(i)
    if "АА" not in i and "Ы" not in i:
        print(i,a)
