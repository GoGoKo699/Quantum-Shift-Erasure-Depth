from itertools import product

n = 8
layers = [s for s in range(2**n)
          if not s & ((s << 1) | (s >> (n-1)))]
for d in (1, 2, 3):
    best = 0
    for schedule in product(layers, repeat=d):
        p = list(range(n))
        for layer in schedule:
            for i in range(n):
                j = (i+1) % n
                if (layer >> i) & 1:
                    p[i], p[j] = p[j], p[i]
        run = next((i for i in range(n) if p[(i+1)%n]!=i), n)
        best = max(best, run)
    assert best == d
    print(d, best)

for m in range(1, 7):
    good = 0
    for s in product((0,1), repeat=2*m):
        events = sum(not s[i] and all(s[i+1:i+m+1]) for i in range(m))
        assert events <= 1
        good += events
    assert good == m*2**(m-1)
print("mask count verified")
