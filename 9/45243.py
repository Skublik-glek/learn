g = 0
for i in open("45243.txt"):
    n = i.split()
    m = list (map(int, n))
    a = max(m)
    b =min(m)
    m.remove(a)
    m.remove(b)
    if (a + b)**2 > m[0]**2 + m[1]**2 + m[2]**2:
        g = g + 1
    print(g)