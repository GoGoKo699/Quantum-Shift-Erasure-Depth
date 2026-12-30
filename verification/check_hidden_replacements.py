"""Exact Pauli comparison, combining the three equiprobable nonidentity labels."""
from fractions import Fraction as F
from itertools import product
a, b = F(1, 4), F(7, 16)
assert a*a/b == F(1, 7)
for m in (1, 2, 3, 4):
    length = 8
    Q = [F(0) for _ in range(1 << length)]
    P = Q.copy()
    for mask in product([0,1], repeat=length):
        w = a**sum(mask) * (1-a)**(length-sum(mask))
        first = next((i+m for i in range(length-m) if mask[i:i+m+1] == (0,)+(1,)*m), None)
        for target, cut in [(P,None),(Q,first)]:
            free = [i for i,s in enumerate(mask) if i==cut or not s]
            for t in product((0,1),repeat=len(free)):
                target[sum(x<<i for i,x in zip(free,t))] += w*3**sum(t)/4**len(free)
    assert sum(Q)==sum(P)==1
    assert all(p==b**(length-i.bit_count())*(1-b)**i.bit_count() for i,p in enumerate(P))
    chi = sum((q-p)**2/p for p,q in zip(P,Q))
    tv = sum(abs(q-p) for p,q in zip(P,Q))/2
    assert 0 < 4*tv**2 <= chi
    print(m, float(tv), float(chi))
