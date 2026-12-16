a = 0
for i in open("38588.txt"):
    n = i.split()
    m = list (map(int, n))
    print(m)
    if max(m) < sum(m) - max(m):
        a = a + 1
    print(a)
