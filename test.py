# Переведите числа 12, 13, 15 в двоичную систему 
# исчисления, а потом переведите результаты обратно в десятичную.
def func10to2(chis):
    itog = ""
    while chis >= 1: 
        ost = chis % 2 
        itog += str(ost)
        chis = chis // 2
    return itog[::-1]

def func2to10(chis):
    itog = 0
    chis = str(chis)[::-1]
    for n, i in enumerate(chis):
        itog += int(i) * 2**n
    return itog


a = func10to2(12)
b = func10to2(13)
c = func10to2(15)

print(a)
print(b)
print(c)

print(func2to10(a))
print(func2to10(b))
print(func2to10(c))


