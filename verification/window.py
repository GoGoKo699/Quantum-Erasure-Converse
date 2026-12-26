"""Finite mask checks, Python 3.10 or newer."""
from itertools import product
from math import atan, atanh, comb, cos, cosh, sqrt
from fractions import Fraction as Q

def check(test, msg):
    if not test:
        raise AssertionError(msg)

# All ordered walks on seven sites through length five and all starting masks.
m = 7
for j in range(6):
    counts = []
    for steps in product(range(m),repeat=j):
        z = (1<<m)-1
        for i in steps:
            z ^= 1<<i
        h = sum(1<<(x & (x^z)).bit_count() for x in range(1<<m))
        check(h == 2**z.bit_count()*3**(m-z.bit_count()),"parity bias")
        counts.append(h)
    check(sum(counts)*2**j <= len(counts)*2**m*3**j,"moment")
    if j == 1:
        check(sum(counts)>len(counts)*2**m,"wrong zero overlap")
print("Antipode and parity moment checks passed.")

# The mixed law on four sites has two singletons and one pair.
def mixed_mask(bits):
    return (bits & 3) | (1 << (2 + (bits >> 2)))

for j in range(7):
    total = 0
    for steps in product(range(3), repeat=j):
        z = 7
        for i in steps:
            z ^= 1 << i
        total += sum(1 << (mixed_mask(x) & mixed_mask(x ^ z)).bit_count()
                     for x in range(8))
    value = Q(total, 8 * 3**j)
    check(value <= Q(5, 3)**j, "mixed moment")
    if j == 1:
        check(value == Q(5, 3) and value > Q(3, 2), "pair cost")
print("Mixed cube moments passed.")

# Direct flip action on every Walsh character, including the constant.
for size in (3, 4, 6, 8):
    a = 1 - 2 / size
    radius, t = 1.6, 1.8
    for support in range(1 << size):
        chi = [(-1)**((support & x).bit_count()) for x in range(1 << size)]
        deg = support.bit_count()
        for x, sign in enumerate(chi):
            check(chi[-1-x] == (-1)**deg * sign, "complement")
            check(sum(chi[x ^ (1 << i)] for i in range(size)) ==
                  (size - 2 * deg) * sign, "flip")
        z = 1 - 2 * deg / size
        w = radius * (a - z) / (radius**2 - a * z)
        if deg:
            check(0 <= w < 1, "nonconstant argument")
            check(abs(cos(t * atanh(sqrt(w)))) <= 1, "spectral range")
        else:
            check(w < 0 and cosh(t * atan(sqrt(-w))) > 1, "constant")
print("Walsh and filter checks passed.")

# [[4,2,2]], maximal mixture on code. H(A)=|A|-rank of supported checks.
n=4
full=2**n-1
def entropy(x):
    return x.bit_count()-2*(x==full)
masks = range(1<<n)
I = [entropy(x)-entropy(full^x) for x in masks]
for x,y in product(masks,repeat=2):
    check(I[x]+I[y]<=2*(x&y).bit_count(),"overlap")
for t in range(1,n+1):
    fam = [x for x in masks if I[x]>=t]
    check(len(fam)<=sum(comb(n,j) for j in range((n+t)//2,n+1)),"diameter")
check(I[1]==-2 and I[3]==0 and I[7]==2,"sign")
print("Four-site entropy checks passed.")
