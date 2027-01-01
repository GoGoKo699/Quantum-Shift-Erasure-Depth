from itertools import product
from math import exp
for n,m in [(10,2),(14,3),(16,4)]:
    values=[]
    for x in product([0,1],repeat=n):
        y=x+x
        values.append(sum(y[i:i+m+1]==(0,)+(1,)*m for i in range(n)))
    assert sum(values)/2**n==n/2**(m+1)
    assert sum(k*(k-1) for k in values)/2**n==n*(n-2*m-1)/4**(m+1)
assert abs(1-exp(-.75)-.5276334473)<1e-9
print('Ring start counts and qubit crossover OK')
